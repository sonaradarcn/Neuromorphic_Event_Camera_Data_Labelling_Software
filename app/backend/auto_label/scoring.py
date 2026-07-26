"""Deterministic, explainable scoring for auto-annotation candidates.

Each score is a float in [0, 1] computed purely from the candidate's own
events (looked up by GLOBAL ``event_idx``) plus, for neighbor risk, the other
candidates' bbox / time-window. No randomness, no learned weights -- every
number is a closed-form geometric/statistical measure so a reviewer can read
off *why* a candidate scored the way it did.

Public API::

    score_candidate(arrays, cand, others=None) -> {"scores": {...},
                                                   "confidence": float}

The returned dict is fresh; the input candidate is NOT mutated (the caller
merges "scores"/"confidence" plus decision/reason onto the candidate).
"""
from __future__ import annotations

import numpy as np

_EPS = 1e-9

# ── Grid resolution for occupancy / density measures ────────────────────────
# A coarse, scale-invariant grid is laid over each candidate's bbox+time so the
# measures behave the same for a 10 px blob and a 200 px blob. ~8 cells/axis.
_GRID = 8          # occupancy / density / fragmentation / bridge grid cells per axis

# ── Confidence model: start-high, penalise-risks ────────────────────────────
# A voxel connected-component is ALREADY a coherent object, so confidence starts
# high and is reduced only by evidence of trouble. Fragmentation and neighbour
# contamination are the real risk signals (strong multiplicative penalties);
# thin-bridge mass, density non-uniformity, polarity impurity and tiny size are
# minor nudges. (An earlier additive blend used a sparse-fill "compactness" term
# that capped even clean event blobs near 0.6 — event clouds are inherently
# sparse, so absolute fill density must NOT drive confidence. `compactness` is
# kept below as a diagnostic only.)
_P_FRAG = 0.50        # fragmentation penalty weight
_P_NEIGHBOR = 0.40    # neighbour-contamination penalty weight (bbox/time overlap
                      # over-flags in busy scenes, so kept moderate)
_P_BRIDGE = 0.15      # thin-bridge penalty weight
_SIZE_FULL = 400      # >= this many events -> full size trust; smaller -> floor 0.4


def _cell_ids(vals: np.ndarray, lo: float, hi: float, nbins: int) -> np.ndarray:
    """Map values into [0, nbins) integer cell indices over [lo, hi]."""
    span = hi - lo
    if span <= 0:
        return np.zeros(vals.size, dtype=np.int64)
    scaled = (vals.astype(np.float64) - lo) / span * nbins
    return np.clip(scaled.astype(np.int64), 0, nbins - 1)


def _occupied_grid(x, y, t, nb: int):
    """Bin events onto an nb^3 grid over the bbox/time volume.

    Returns (cells, counts, n_cells_total) where ``cells`` is an (M, 3) int
    array of occupied cell coordinates and ``counts`` the matching per-cell
    event counts. Axes with zero span collapse to a single cell so the grid
    never has empty (un-fillable) dims.
    """
    bx = nb if x.max() > x.min() else 1
    by = nb if y.max() > y.min() else 1
    bt = nb if t.max() > t.min() else 1
    cx = _cell_ids(x, x.min(), x.max(), bx)
    cy = _cell_ids(y, y.min(), y.max(), by)
    ct = _cell_ids(t, t.min(), t.max(), bt)
    flat = (cx * by + cy) * bt + ct
    uniq, counts = np.unique(flat, return_counts=True)
    cz = uniq % bt
    cyy = (uniq // bt) % by
    cxx = uniq // (bt * by)
    cells = np.stack([cxx, cyy, cz], axis=1)
    return cells, counts, bx * by * bt


def _cc_count(cells: np.ndarray) -> int:
    """Number of 26-connectivity connected components of a set of integer
    cell coordinates -- a proxy for the number of distinct sub-blobs."""
    if cells.shape[0] == 0:
        return 0
    occ = set(map(tuple, cells.tolist()))
    offs = [
        (dx, dy, dt)
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
        for dt in (-1, 0, 1)
        if not (dx == 0 and dy == 0 and dt == 0)
    ]
    seen: set = set()
    n_comp = 0
    for cell in occ:
        if cell in seen:
            continue
        n_comp += 1
        stack = [cell]
        seen.add(cell)
        while stack:
            a, b, c = stack.pop()
            for dx, dy, dt in offs:
                nb_cell = (a + dx, b + dy, c + dt)
                if nb_cell in occ and nb_cell not in seen:
                    seen.add(nb_cell)
                    stack.append(nb_cell)
    return n_comp


def _bbox_overlap_term(b1, b2) -> float:
    """Spatial risk between two bboxes: intersection/min-area when they
    overlap, else a soft proximity term that decays with the gap."""
    x0 = max(b1[0], b2[0])
    y0 = max(b1[1], b2[1])
    x1 = min(b1[2], b2[2])
    y1 = min(b1[3], b2[3])
    a1 = (b1[2] - b1[0] + 1) * (b1[3] - b1[1] + 1)
    a2 = (b2[2] - b2[0] + 1) * (b2[3] - b2[1] + 1)
    min_area = max(1.0, float(min(a1, a2)))
    if x1 >= x0 and y1 >= y0:
        inter = float((x1 - x0 + 1) * (y1 - y0 + 1))
        return float(np.clip(inter / min_area, 0.0, 1.0))
    # No overlap: proximity by centre distance, scaled by typical bbox size.
    c1 = (0.5 * (b1[0] + b1[2]), 0.5 * (b1[1] + b1[3]))
    c2 = (0.5 * (b2[0] + b2[2]), 0.5 * (b2[1] + b2[3]))
    dist = float(np.hypot(c1[0] - c2[0], c1[1] - c2[1]))
    scale = 0.5 * (np.sqrt(a1) + np.sqrt(a2)) + _EPS
    return float(0.5 * np.exp(-dist / scale))


def _interval_overlap_term(w1, w2) -> float:
    """Temporal risk: overlap/min-duration when they overlap, else a soft
    proximity term decaying with the temporal gap."""
    lo = max(w1[0], w2[0])
    hi = min(w1[1], w2[1])
    d1 = max(1.0, float(w1[1] - w1[0]))
    d2 = max(1.0, float(w2[1] - w2[0]))
    min_dur = min(d1, d2)
    if hi >= lo:
        return float(np.clip((hi - lo) / min_dur, 0.0, 1.0))
    gap = float(lo - hi)
    scale = 0.5 * (d1 + d2) + _EPS
    return float(0.5 * np.exp(-gap / scale))


def score_candidate(arrays: dict, cand: dict, others: list[dict] | None = None) -> dict:
    """Score one candidate; return {"scores": {...}, "confidence": float}.

    Does not mutate ``cand``. ``others`` (if given) is used only for
    neighbor_risk; the scored candidate is skipped within it by candidate_id.
    """
    idx = np.asarray(cand["event_idx"], dtype=np.int64).reshape(-1)
    n = int(idx.size)

    scores = {
        "compactness": 0.0,
        "density_consistency": 0.0,
        "fragmentation_score": 1.0,
        "polarity_consistency": 0.0,
        "neighbor_risk": 0.0,
        "bridge_risk": 1.0,
    }
    if n == 0:
        return {"scores": scores, "confidence": 0.0}

    x = np.asarray(arrays["x"])[idx].astype(np.float64)
    y = np.asarray(arrays["y"])[idx].astype(np.float64)
    t = np.asarray(arrays["t_us"])[idx].astype(np.float64)

    cells, counts, total_cells = _occupied_grid(x, y, t, _GRID)
    occ = counts  # counts already only over occupied cells
    n_occ = int(occ.size)

    # ── compactness ─────────────────────────────────────────────────────────
    # Fraction of the bbox/time grid volume that the candidate actually fills.
    # This is the contract's event_count / (bbox_area * n_time_bins) ratio
    # expressed as a bounded occupancy fraction (denser fill -> higher),
    # naturally in [0, 1].
    scores["compactness"] = float(np.clip(n_occ / max(1, total_cells), 0.0, 1.0))

    # ── density_consistency ──────────────────────────────────────────────────
    # 1 - normalised variance of per-(occupied-)voxel counts. Using the squared
    # coefficient of variation cv2 = var/mean^2, consistency = 1/(1 + cv2):
    # uniform fill -> 1, spiky fill -> ->0.
    if n_occ >= 2:
        mean = float(occ.mean())
        var = float(occ.var())
        cv2 = var / (mean * mean + _EPS)
        scores["density_consistency"] = float(np.clip(1.0 / (1.0 + cv2), 0.0, 1.0))
    else:
        scores["density_consistency"] = 1.0  # single occupied cell is trivially uniform

    # ── density floor (shared by fragmentation + bridge) ─────────────────────
    # "Dense" cells hold >= 20% of the mean occupied-cell count; everything else
    # is treated as low-density speckle / thin bridge.
    mean_cnt = float(occ.mean())
    floor = max(1.0, 0.2 * mean_cnt)
    dense_mask = counts >= floor

    # ── fragmentation_score ──────────────────────────────────────────────────
    # Distinct sub-blobs = connected components among the DENSE cells only
    # (sparse speckle is ignored so a single coherent blob does not get split by
    # its own thin tails). Normalised by sub-blob count: (n_sub - 1) / n_sub.
    # One coherent blob -> 0; several disconnected cores -> ->1.
    n_sub = max(1, _cc_count(cells[dense_mask]))
    scores["fragmentation_score"] = float(np.clip((n_sub - 1) / n_sub, 0.0, 1.0))

    # ── polarity_consistency ─────────────────────────────────────────────────
    # Purity of the ON/OFF mix: max(on, 1-on) in [0.5, 1] remapped to [0, 1].
    if "polarity" in arrays:
        pol = np.asarray(arrays["polarity"])[idx].astype(np.float64)
        on_frac = float(pol.mean()) if pol.size else 0.5
    else:
        on_frac = 0.5
    purity = max(on_frac, 1.0 - on_frac)
    scores["polarity_consistency"] = float(np.clip((purity - 0.5) * 2.0, 0.0, 1.0))

    # ── neighbor_risk ────────────────────────────────────────────────────────
    # Worst-case spatial * temporal overlap/proximity with any other candidate.
    # 0 = isolated, 1 = heavy bbox+time overlap.
    risk = 0.0
    if others:
        b1 = cand["bbox_xy"]
        w1 = cand["time_window_us"]
        my_id = cand.get("candidate_id")
        for o in others:
            if my_id is not None and o.get("candidate_id") == my_id:
                continue
            s_term = _bbox_overlap_term(b1, o["bbox_xy"])
            t_term = _interval_overlap_term(w1, o["time_window_us"])
            risk = max(risk, s_term * t_term)
    scores["neighbor_risk"] = float(np.clip(risk, 0.0, 1.0))

    # ── bridge_risk ──────────────────────────────────────────────────────────
    # Fraction of events sitting in low-density voxels (thin bridges connecting
    # denser cores). Low cells = occupied cells below the shared density floor.
    low_mass = float(counts[~dense_mask].sum())
    scores["bridge_risk"] = float(np.clip(low_mass / max(1, n), 0.0, 1.0))

    # ── confidence: start-high, penalise-risks (see module-level model) ──────
    # Clean, isolated, sizable component -> ~0.9 (auto-accept); fragmentation or
    # neighbour contamination pull it down to review/reject.
    size_factor = float(np.clip(n / float(_SIZE_FULL), 0.4, 1.0))
    confidence = (
        (1.0 - _P_FRAG * scores["fragmentation_score"])
        * (1.0 - _P_NEIGHBOR * scores["neighbor_risk"])
        * (1.0 - _P_BRIDGE * scores["bridge_risk"])
        * (0.90 + 0.10 * scores["density_consistency"])
        * (0.97 + 0.03 * scores["polarity_consistency"])
        * size_factor
    )
    return {"scores": scores, "confidence": float(np.clip(confidence, 0.0, 1.0))}


if __name__ == "__main__":
    from auto_label.candidate_discovery import discover_candidates

    rng = np.random.default_rng(1)

    def _blob(cx, cy, ct, n, sxy=4.0, st=4000.0, on_p=0.5):
        return (
            rng.normal(cx, sxy, n),
            rng.normal(cy, sxy, n),
            rng.normal(ct, st, n),
            (rng.random(n) < on_p).astype(np.uint8),
        )

    # Three well-separated gaussian blobs (two polarity-pure, one mixed).
    parts = [
        _blob(40, 40, 30_000, 4000, on_p=0.95),     # isolated, pure ON
        _blob(200, 200, 230_000, 3500, on_p=0.05),  # isolated, pure OFF
        _blob(120, 120, 130_000, 2500, on_p=0.5),   # isolated, mixed polarity
    ]
    xs = np.concatenate([p[0] for p in parts])
    ys = np.concatenate([p[1] for p in parts])
    ts = np.concatenate([p[2] for p in parts])
    ps = np.concatenate([p[3] for p in parts])
    order = np.argsort(ts)
    arrays = {
        "x": np.clip(xs[order], 0, 255).astype(np.int32),
        "y": np.clip(ys[order], 0, 255).astype(np.int32),
        "t_us": ts[order].astype(np.int64),
        "polarity": ps[order].astype(np.uint8),
    }
    idx = np.arange(arrays["x"].size, dtype=np.int64)

    cands = discover_candidates(
        arrays, idx, vxy=8, vt_us=10_000, min_pts=2, min_events=50
    )
    print(f"scoring {len(cands)} well-separated candidates")
    results = []
    for c in cands:
        r = score_candidate(arrays, c, others=cands)
        results.append((c, r))
        assert "scores" not in c and "confidence" not in c  # input not mutated
        s = r["scores"]
        print(
            f"  {c['candidate_id']} centroid=({c['centroid_xy'][0]:6.1f},"
            f"{c['centroid_xy'][1]:6.1f}) conf={r['confidence']:.3f} | "
            f"compact={s['compactness']:.2f} dens={s['density_consistency']:.2f} "
            f"frag={s['fragmentation_score']:.2f} pol={s['polarity_consistency']:.2f} "
            f"nbr={s['neighbor_risk']:.2f} bridge={s['bridge_risk']:.2f}"
        )

    # Well-separated blobs must be isolated (~zero neighbor risk) and the
    # pure-polarity ones should score high overall.
    assert all(r["scores"]["neighbor_risk"] < 0.1 for _, r in results), \
        "well-separated blobs should have near-zero neighbor_risk"
    assert max(r["confidence"] for _, r in results) > 0.8, \
        "a clean, isolated, sizable blob should score > 0.8 (auto-accept range)"

    # Overlapping case: the wand MERGES truly overlapping blobs into one
    # component, so to exercise neighbor_risk we split the densest blob's
    # events into two candidates that share (almost) the same bbox + window.
    print("neighbor_risk: two overlapping candidates carved from one blob")
    base = max(cands, key=lambda c: c["event_count"])
    ev = base["event_idx"]
    # Interleave (even/odd) so both halves span the SAME bbox and time window.
    twins = []
    for k, sub in enumerate((ev[::2], ev[1::2])):
        sx = arrays["x"][sub]
        sy = arrays["y"][sub]
        st = arrays["t_us"][sub]
        twins.append(
            {
                "candidate_id": f"twin_{k}",
                "event_idx": sub,
                "event_count": int(sub.size),
                "bbox_xy": [int(sx.min()), int(sy.min()), int(sx.max()), int(sy.max())],
                "time_window_us": [int(st.min()), int(st.max())],
                "centroid_xy": [float(sx.mean()), float(sy.mean())],
            }
        )
    for tw in twins:
        r = score_candidate(arrays, tw, others=twins)
        print(f"  {tw['candidate_id']} neighbor_risk={r['scores']['neighbor_risk']:.2f}")
        assert r["scores"]["neighbor_risk"] > 0.5, \
            "co-located candidates should raise neighbor_risk"
    print("OK")
