"""autolabel_v2.api — deployable calibration-first auto-labeling (MCP backend).

Validated on rain (13M-event human GT, held-out grading):
  geometry (windowed-CC + GT-learned rules + dilation): P=0.995-0.997, R=0.96-0.99
  vision class layer (Claude + exemplar strips):        6/6 blind frames correct

Flow:
  calibrate_project  -> learn acceptance rules + per-class exemplars from the
                        user's OWN labels (preference alignment); persisted.
  propose            -> run pipeline on a segment; tracklets split into
                        accepted / review by the calibrated rules; per-tracklet
                        dense event indices persisted in the session dir.
  render_film        -> filmstrip PNG for one tracklet + exemplar strip
                        (Claude Reads these and judges class / keep).
  apply_decisions    -> label decided tracklets' events (dense, optionally
                        time-ranged for merged tracklets) into SESSION labels.
  evaluate_vs_gt     -> grade session labels against project labels (if any).
  (commit is the existing explicit commit_session_labels tool)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

try:
    from autolabel_v2.core import (window_components, link_tracklets,
                                   featurize, densify_mask)
except ImportError:
    from core import window_components, link_tracklets, featurize, densify_mask

DEFAULT_PARAMS = {"win_us": 100_000, "vxy": 10, "min_pts": 3,
                  "max_gap": 1, "ovl_min": 0.2, "dilate": 1}


# ── calibration ──────────────────────────────────────────────────────────────
def _labeled_bins(t, lab, bin_us=2_000_000, min_frac=0.5):
    """Contiguous t-ranges where the project is densely labeled."""
    t0, t1 = int(t[0]), int(t[-1])
    spans = []
    cur = None
    for a in range(t0, t1, bin_us):
        lo, hi = np.searchsorted(t, a), np.searchsorted(t, a + bin_us)
        if hi <= lo:
            frac = 0.0
        else:
            frac = float((lab[lo:hi] >= 0).sum()) / (hi - lo)
        if frac >= min_frac:
            if cur is None:
                cur = [a, a + bin_us]
            else:
                cur[1] = a + bin_us
        elif cur is not None:
            spans.append(tuple(cur)); cur = None
    if cur is not None:
        spans.append(tuple(cur))
    return spans


def calibrate_project(store, dataset_id, params=None):
    """Learn acceptance rules + class priors + exemplars from the project's
    own labels. Returns a compact dict; persists JSON + exemplar PNG in cache."""
    p = dict(DEFAULT_PARAMS); p.update(params or {})
    meta = store.meta(dataset_id)
    arrays = store.arrays(dataset_id)
    t, lab = arrays["t_us"], arrays["label"]
    spans = _labeled_bins(t, lab)
    if not spans:
        return {"status": "no_labeled_region",
                "note": "project has no densely-labeled region to calibrate on"}
    # GT tracklets per class over the FULL labeled extent in one pass — building
    # per 2s-span would chop objects at span edges into fragments that poison
    # the percentile rules. Gaps inside the extent are harmless: no GT events
    # there, and 100ms linking cannot bridge a multi-second gap.
    extent = (spans[0][0], spans[-1][1])
    x, y = arrays["x"], arrays["y"]
    schema = store.schema(dataset_id).get("labels", [])
    class_ids = [int(l["id"]) for l in schema]
    per_class: dict[int, list] = {c: [] for c in class_ids}
    for cls in class_ids:
        sel = lab == cls
        if sel.sum() < 500:
            continue
        cx, cy, ct = x[sel], y[sel], t[sel]
        comps, _, _, _, _, _ = window_components(
            cx, cy, ct, extent[0], extent[1], p["win_us"], p["vxy"],
            p["min_pts"], meta["width"], meta["height"])
        trs = featurize(link_tracklets(comps, p["max_gap"], p["ovl_min"]),
                        p["win_us"])
        per_class[cls].extend(tr for tr in trs if tr.core_events >= 200)
    all_trs = [tr for trs in per_class.values() for tr in trs]
    # Drop boundary/crumb fragments relative to the project's real objects, so
    # percentile-based rules reflect whole objects, not slivers.
    if all_trs:
        max_core = max(tr.core_events for tr in all_trs)
        keep_min = max(200, int(0.01 * max_core))
        per_class = {c: [tr for tr in trs if tr.core_events >= keep_min]
                     for c, trs in per_class.items()}
        all_trs = [tr for trs in per_class.values() for tr in trs]
    if len(all_trs) < 2:
        return {"status": "not_enough_objects",
                "note": f"only {len(all_trs)} labeled objects found"}
    dur = np.array([tr.duration_s for tr in all_trs])
    ev = np.array([tr.core_events for tr in all_trs])
    area = np.array([tr.mean_area_cells for tr in all_trs])
    rules = {
        "min_duration_s": float(max(0.3, np.percentile(dur, 5) * 0.5)),
        "min_core_events": float(max(300, np.percentile(ev, 5) * 0.5)),
        "min_mean_area": float(max(3.0, np.percentile(area, 5) * 0.5)),
        # review band: candidates above this floor but below accept go to review
        "review_core_events": float(max(1000, np.percentile(ev, 5) * 0.05)),
    }
    calib = {
        "status": "ok", "params": p, "rules": rules,
        "labeled_spans_us": [list(s) for s in spans],
        "gt_tracklets_per_class": {str(c): len(v) for c, v in per_class.items()},
        "class_names": {str(int(l["id"])): l["name"] for l in schema},
    }
    exemplar_png = _render_exemplars(store, dataset_id, per_class, extent, p)
    calib["exemplars_png"] = str(exemplar_png) if exemplar_png else None
    path = store.dataset_dir(dataset_id) / "autolabel_v2_calib.json"
    path.write_text(json.dumps(calib, indent=1), encoding="utf-8")
    calib["calibration_path"] = str(path)
    return calib


def load_calibration(store, dataset_id):
    path = store.dataset_dir(dataset_id) / "autolabel_v2_calib.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


# ── rendering (filmstrips + exemplars) ───────────────────────────────────────
def _crop_frame(x, y, t, t0, t1, bbox, margin=25, scale=2):
    from PIL import Image
    lo, hi = np.searchsorted(t, t0), np.searchsorted(t, t1)
    xs, ys = x[lo:hi].astype(np.int64), y[lo:hi].astype(np.int64)
    x0, y0, x1, y1 = bbox
    x0 -= margin; y0 -= margin; x1 += margin; y1 += margin
    sel = (xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)
    xs, ys = xs[sel] - x0, ys[sel] - y0
    w, h = x1 - x0 + 1, y1 - y0 + 1
    img = np.zeros((h, w), dtype=np.float32)
    if xs.size:
        np.add.at(img, (ys, xs), 1.0)
        img = np.log1p(img); img /= max(img.max(), 1e-6)
    im = Image.fromarray((img * 255).astype(np.uint8), "L").convert("RGB")
    return im.resize((max(1, w * scale), max(1, h * scale)), Image.NEAREST)


def _strip(images, labels, pad=8):
    from PIL import Image, ImageDraw
    H = max(im.height for im in images) + 26
    W = sum(im.width for im in images) + pad * (len(images) + 1)
    canvas = Image.new("RGB", (W, H), (14, 14, 14))
    d = ImageDraw.Draw(canvas)
    xoff = pad
    for im, lb in zip(images, labels):
        canvas.paste(im, (xoff, 24))
        d.text((xoff, 4), lb, fill=(255, 220, 0))
        xoff += im.width + pad
    return canvas


def _tracklet_frames(tr, win_us, seg_start, n=3):
    cs = sorted(tr.comps, key=lambda c: c.win)
    wins = sorted({c.win for c in cs})
    qs = (0.25, 0.5, 0.75) if n == 3 else tuple((i + 1) / (n + 1) for i in range(n))
    picks = [wins[int(q * (len(wins) - 1))] for q in qs]
    frames = []
    for w in dict.fromkeys(picks):
        wcs = [c for c in cs if c.win == w]
        bbox = (min(c.bbox[0] for c in wcs), min(c.bbox[1] for c in wcs),
                max(c.bbox[2] for c in wcs), max(c.bbox[3] for c in wcs))
        t0 = seg_start + w * win_us
        frames.append((t0, t0 + win_us, bbox))
    return frames


def _render_exemplars(store, dataset_id, per_class, extent, p, max_per_class=2):
    meta = store.meta(dataset_id)
    arrays = store.arrays(dataset_id)
    x, y, t, lab = arrays["x"], arrays["y"], arrays["t_us"], arrays["label"]
    schema = {int(l["id"]): l["name"] for l in store.schema(dataset_id).get("labels", [])}
    imgs, labels = [], []
    for cls, trs in sorted(per_class.items()):
        for k, tr in enumerate(sorted(trs, key=lambda tr: -tr.core_events)[:max_per_class]):
            sel = lab == cls
            cx, cy, ct = x[sel], y[sel], t[sel]
            (t0, t1, bbox) = _tracklet_frames(tr, p["win_us"], extent[0], n=1)[0]
            lo, hi = np.searchsorted(ct, t0), np.searchsorted(ct, t1)
            if hi - lo < 100:
                continue
            imgs.append(_crop_frame(cx, cy, ct, t0, t1, bbox))
            labels.append(f"{schema.get(cls, cls)} #{k+1}")
    if not imgs:
        return None
    out = store.dataset_dir(dataset_id) / "autolabel_v2_exemplars.png"
    _strip(imgs, labels).save(out)
    return out


# ── propose ──────────────────────────────────────────────────────────────────
def propose(store, session, t_start_us, t_end_us, calib):
    """Run the calibrated pipeline on [t_start_us, t_end_us); persist tracklet
    artifacts under the session dir; return a compact manifest."""
    p = calib["params"]; rules = calib["rules"]
    meta = store.meta(session.dataset_id)
    arrays = store.arrays(session.dataset_id)
    x, y, t = arrays["x"], arrays["y"], arrays["t_us"]
    comps, ev_win, ev_cell, edges, lo, hi = window_components(
        x, y, t, t_start_us, t_end_us, p["win_us"], p["vxy"], p["min_pts"],
        meta["width"], meta["height"])
    tracklets = featurize(
        link_tracklets(comps, p["max_gap"], p["ovl_min"]), p["win_us"])
    nx = meta["width"] // p["vxy"] + 1
    ny = meta["height"] // p["vxy"] + 1

    accepted, review = [], []
    for tr in tracklets:
        ok = (tr.duration_s >= rules["min_duration_s"]
              and tr.core_events >= rules["min_core_events"]
              and tr.mean_area_cells >= rules["min_mean_area"])
        if ok:
            accepted.append(tr)
        elif tr.core_events >= rules["review_core_events"]:
            review.append(tr)
    accepted.sort(key=lambda tr: tr.comps[0].win)
    review.sort(key=lambda tr: -tr.core_events)
    review = review[:40]   # bound the review burden

    d = session.session_dir(); d.mkdir(parents=True, exist_ok=True)
    art = d / "v2_tracklets"
    art.mkdir(exist_ok=True)
    manifest = {"t_range_us": [int(t_start_us), int(t_end_us)],
                "params": p, "tracklets": []}
    for kind, trs in (("accept", accepted), ("review", review)):
        for i, tr in enumerate(trs):
            tid = f"{kind[0]}{i}"
            mask = densify_mask([tr], ev_win, ev_cell, nx * ny,
                                p["dilate"], nx, ny)
            gidx = np.flatnonzero(mask).astype(np.int64) + lo
            np.savez_compressed(art / f"{tid}.npz", gidx=gidx)
            # per-window t/bbox for later per-frame decisions
            frames = _tracklet_frames(tr, p["win_us"], t_start_us, n=3)
            manifest["tracklets"].append({
                "id": tid, "band": kind,
                "events": int(gidx.size),
                "duration_s": round(tr.duration_s, 2),
                "core_events": int(tr.core_events),
                "bbox": list(tr.bbox),
                "speed_px_s": round(tr.speed_px_s, 1),
                "t_start_s": round((t_start_us + tr.comps[0].win * p["win_us"]) / 1e6, 2),
                "frame_times_s": [round(f[0] / 1e6, 2) for f in frames],
            })
    (art / "manifest.json").write_text(json.dumps(manifest, indent=1))
    return manifest


# ── completion (fill the misses left by the user's manual annotation) ────────
def propose_completions(store, session, t_start_us, t_end_us, calib, dilate=2):
    """Fill misses left by the user's two-stage manual annotation. The user's
    OWN labeled events define the objects (per class: windowed-CC + linking on
    the labeled subset -> labeled tracklets). For each labeled tracklet, any
    UNLABELED event whose cell falls inside that tracklet's per-window footprint
    dilated by `dilate` is a completion candidate (a missed boundary point).

    Persists each candidate's global event indices under the session dir exactly
    like propose() does for tracklets; returns a compact manifest (no arrays)."""
    p = dict(calib["params"])
    meta = store.meta(session.dataset_id)
    arrays = store.arrays(session.dataset_id)
    x, y, t, lab = arrays["x"], arrays["y"], arrays["t_us"], arrays["label"]
    schema = store.schema(session.dataset_id).get("labels", [])
    class_ids = [int(l["id"]) for l in schema]
    nx = meta["width"] // p["vxy"] + 1
    ny = meta["height"] // p["vxy"] + 1

    # Unlabeled events in the range are the fill pool; precompute their window +
    # cell index on the SAME grid window_components uses so densify_mask aligns.
    lo = np.searchsorted(t, t_start_us, "left")
    hi = np.searchsorted(t, t_end_us, "left")
    u = lab[lo:hi] == -1
    gu = np.flatnonzero(u).astype(np.int64) + lo   # global indices of unlabeled events
    ux = x[gu].astype(np.int64); uy = y[gu].astype(np.int64); ut = t[gu].astype(np.int64)
    ev_cell_u = (ux // p["vxy"]) * ny + (uy // p["vxy"])
    ev_win_u = ((ut - t_start_us) // p["win_us"]).astype(np.int32)

    d = session.session_dir(); d.mkdir(parents=True, exist_ok=True)
    art = d / "v2_completions"
    art.mkdir(exist_ok=True)
    manifest = {"t_range_us": [int(t_start_us), int(t_end_us)],
                "params": {**p, "dilate": int(dilate)}, "completions": []}

    ci = 0
    for cls in class_ids:
        sel = lab == cls
        if sel.sum() < 200:
            continue
        cx_all, cy_all, ct_all = x[sel], y[sel], t[sel]
        rmask = (ct_all >= t_start_us) & (ct_all < t_end_us)
        if rmask.sum() < 200:
            continue
        cx, cy, ct = cx_all[rmask], cy_all[rmask], ct_all[rmask]
        comps, _, _, _, _, _ = window_components(
            cx, cy, ct, t_start_us, t_end_us, p["win_us"], p["vxy"], p["min_pts"],
            meta["width"], meta["height"])
        trs = [tr for tr in featurize(link_tracklets(comps, p["max_gap"], p["ovl_min"]),
                                      p["win_us"]) if tr.core_events >= 200]
        for tr in trs:
            # Unlabeled events inside this labeled tracklet's dilated footprint.
            fill = densify_mask([tr], ev_win_u, ev_cell_u, nx * ny, int(dilate), nx, ny)
            cand = gu[fill]
            if cand.size < 200:
                continue
            tid = f"c{ci}"; ci += 1
            np.savez_compressed(art / f"{tid}.npz", gidx=cand.astype(np.int64))
            w0 = min(c.win for c in tr.comps)
            manifest["completions"].append({
                "id": tid, "class_id": int(cls),
                "events": int(cand.size),
                "object_events": int(tr.core_events),
                "bbox": list(tr.bbox),
                "t_start_s": round((t_start_us + w0 * p["win_us"]) / 1e6, 2),
                "duration_s": round(tr.duration_s, 2),
            })
    (art / "manifest.json").write_text(json.dumps(manifest, indent=1))
    return manifest


def render_film(store, session, tracklet_id, calib, n_frames=3):
    """Filmstrip PNG for one proposed tracklet. Returns paths dict."""
    d = session.session_dir() / "v2_tracklets"
    manifest = json.loads((d / "manifest.json").read_text())
    entry = next((e for e in manifest["tracklets"] if e["id"] == tracklet_id), None)
    if entry is None:
        raise ValueError(f"unknown tracklet: {tracklet_id}")
    gidx = np.load(d / f"{tracklet_id}.npz")["gidx"]
    arrays = store.arrays(session.dataset_id)
    x, y, t = arrays["x"], arrays["y"], arrays["t_us"]
    tx, ty, tt = x[gidx], y[gidx], t[gidx]
    # n_frames windows across the tracklet's own time extent
    t0, t1 = int(tt.min()), int(tt.max())
    win = calib["params"]["win_us"]
    qs = [(i + 1) / (n_frames + 1) for i in range(n_frames)]
    imgs, labels = [], []
    for q in qs:
        fa = t0 + int(q * (t1 - t0)) - win // 2
        fb = fa + win
        sel = (tt >= fa) & (tt < fb)
        if sel.sum() < 30:
            continue
        bbox = (int(tx[sel].min()), int(ty[sel].min()),
                int(tx[sel].max()), int(ty[sel].max()))
        imgs.append(_crop_frame(x, y, t, fa, fb, bbox))
        labels.append(f"{tracklet_id} t={fa/1e6:.1f}s")
    if not imgs:
        raise ValueError("tracklet has no dense frame")
    out = d / f"{tracklet_id}_film.png"
    _strip(imgs, labels).save(out)
    return {"tracklet_id": tracklet_id, "film_png": str(out),
            "exemplars_png": calib.get("exemplars_png"),
            "info": entry}


def apply_decisions(store, session, decisions, calib):
    """decisions: [{"id","class_id", optional "t_start_s","t_end_s"}].
    Labels each decided tracklet's events (time-ranged if given) in the
    SESSION label array. Returns per-decision applied counts."""
    d = session.session_dir() / "v2_tracklets"
    arrays = store.arrays(session.dataset_id)
    t = arrays["t_us"]
    applied = []
    for dec in decisions:
        tid = str(dec["id"])
        cls = int(dec["class_id"])
        gidx = np.load(d / f"{tid}.npz")["gidx"]
        if "t_start_s" in dec or "t_end_s" in dec:
            tt = t[gidx]
            a = int(float(dec.get("t_start_s", tt.min() / 1e6)) * 1e6)
            b = int(float(dec.get("t_end_s", tt.max() / 1e6 + 1)) * 1e6)
            gidx = gidx[(tt >= a) & (tt < b)]
        session.apply_label(gidx, cls)
        applied.append({"id": tid, "class_id": cls, "events": int(gidx.size)})
    session.bump_revision()
    session.save()
    return applied


def evaluate_vs_gt(store, session, t_start_us, t_end_us):
    """Grade the SESSION labels against the PROJECT labels on a range
    (only meaningful where the project has human labels)."""
    arrays = store.arrays(session.dataset_id)
    t = arrays["t_us"]; gt = arrays["label"]
    lo, hi = np.searchsorted(t, t_start_us), np.searchsorted(t, t_end_us)
    g = gt[lo:hi]; s = session.labels[lo:hi]
    gt_fg = g >= 0; pr_fg = s >= 0
    tp = int((pr_fg & gt_fg).sum()); fp = int((pr_fg & ~gt_fg).sum())
    fn = int((~pr_fg & gt_fg).sum())
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    both = pr_fg & gt_fg
    cls_acc = float((s[both] == g[both]).mean()) if both.any() else None
    return {"t_range_s": [t_start_us / 1e6, t_end_us / 1e6],
            "precision": round(prec, 4), "recall": round(rec, 4),
            "f1": round(2 * prec * rec / (prec + rec), 4) if prec + rec else 0.0,
            "class_accuracy_on_tp": None if cls_acc is None else round(cls_acc, 4),
            "gt_labeled_events": int(gt_fg.sum()),
            "session_labeled_events": int(pr_fg.sum())}
