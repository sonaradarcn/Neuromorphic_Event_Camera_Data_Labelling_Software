"""Vision-assisted labelling — render a marked event frame for a short time
window so a vision model (Claude Code) can JUDGE which connected-component
candidates are real objects, then DENSELY label the kept ones at full resolution.

Research-grounded design ("vision judges, geometry localizes"):
  * VLMs are weak at precise localization, so we never ask for coordinates.
  * We render the FULL events of a short window (not a global subsample) and run
    the voxel wand to get precise, dense components.
  * We overlay numbered outlines (Set-of-Mark prompting) and ask the model only
    to keep / classify each marker.
  * Kept markers are labelled by selecting ALL their events -> dense, not sparse.

A sidecar .npz (component ids + global indices for the window) is written next to
the rendered PNG so the apply step never has to recompute or move big arrays
across the MCP boundary.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

try:
    from auto_label.voxel import voxel_components
except ImportError:  # when imported from inside auto_label/
    from voxel import voxel_components

_MARK_RGB = (255, 140, 0)   # orange outline
_NUM_BG = (20, 20, 20)
_NUM_FG = (255, 220, 0)


def _font(size: int):
    for name in ("arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _gray_event_image(x: np.ndarray, y: np.ndarray, w: int, h: int, dilate: int = 1) -> np.ndarray:
    """Log-normalised per-pixel event-count image (so dense blobs read brighter
    than scattered rain), lightly dilated for visibility."""
    img = np.zeros((h, w), dtype=np.float32)
    if x.size:
        np.add.at(img, (y, x), 1.0)
        img = np.log1p(img)
        if img.max() > 0:
            img /= img.max()
    g = (img * 255.0).astype(np.uint8)
    if dilate > 0 and x.size:
        from scipy.ndimage import grey_dilation
        g = grey_dilation(g, size=(dilate * 2 + 1, dilate * 2 + 1))
    return g


def render_marked_window(
    arrays: dict[str, np.ndarray],
    meta: dict,
    t_start_us: int,
    t_end_us: int,
    out_png: Path,
    *,
    vxy: float = 15,
    vt_us: float = 100_000,
    min_pts: int = 2,
    min_events: int = 80,
    max_markers: int = 40,
    downscale_to: int = 1100,
) -> dict:
    """Render the window's event frame with numbered candidate outlines.

    Returns a compact manifest dict; writes ``out_png`` and a sibling
    ``out_png.npz`` sidecar (comp ids + global indices + marker->comp map).
    """
    w, h = int(meta["width"]), int(meta["height"])
    t = arrays["t_us"]
    lo = int(np.searchsorted(t, t_start_us, "left"))
    hi = int(np.searchsorted(t, t_end_us, "right"))
    gidx = np.arange(lo, hi, dtype=np.int64)
    x = arrays["x"][lo:hi].astype(np.int64)
    y = arrays["y"][lo:hi].astype(np.int64)
    tt = t[lo:hi]
    n = int(gidx.size)

    comp = voxel_components(x, y, tt, vxy, vt_us, min_pts) if n else np.empty(0, np.int32)

    # Rank components by size, gate by min_events, cap to max_markers.
    candidates: list[dict] = []
    marker_cids: list[int] = []
    if n:
        ids, counts = np.unique(comp[comp >= 0], return_counts=True)
        for cid, cnt in sorted(zip(ids.tolist(), counts.tolist()), key=lambda kv: -kv[1]):
            if cnt < min_events or len(marker_cids) >= max_markers:
                continue
            sel = comp == cid
            xs, ys = x[sel], y[sel]
            marker = len(marker_cids) + 1
            marker_cids.append(int(cid))
            candidates.append({
                "marker": marker,
                "bbox_xy": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                "event_count": int(cnt),
                "centroid_xy": [int(xs.mean()), int(ys.mean())],
            })

    # Render grayscale frame + numbered Set-of-Mark overlay.
    g = _gray_event_image(x, y, w, h)
    img = Image.fromarray(np.stack([g, g, g], axis=-1), "RGB")
    draw = ImageDraw.Draw(img)
    font = _font(22)
    for c in candidates:
        x0, y0, x1, y1 = c["bbox_xy"]
        draw.rectangle([x0, y0, x1, y1], outline=_MARK_RGB, width=3)
        tag = str(c["marker"])
        tb = draw.textbbox((0, 0), tag, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        ty = max(0, y0 - th - 6)
        draw.rectangle([x0, ty, x0 + tw + 8, ty + th + 6], fill=_NUM_BG)
        draw.text((x0 + 4, ty + 2), tag, fill=_NUM_FG, font=font)

    if downscale_to and max(w, h) > downscale_to:
        s = downscale_to / max(w, h)
        img = img.resize((max(1, int(w * s)), max(1, int(h * s))))
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png)

    # Sidecar for the apply step (stays local, never crosses MCP).
    np.savez_compressed(out_png.with_suffix(".npz"),
                        comp=comp.astype(np.int32),
                        gidx=gidx,
                        marker_cids=np.asarray(marker_cids, dtype=np.int64))

    return {
        "frame_id": out_png.stem,
        "image_path": str(out_png),
        "t_window_us": [int(t_start_us), int(t_end_us)],
        "window_events": n,
        "candidate_count": len(candidates),
        "candidates": candidates,
    }


def apply_decisions(session, sidecar_npz: Path, decisions: dict, schema_map: dict[str, int]) -> dict:
    """Densely label the kept markers.

    ``decisions``: {marker:int -> class_name:str|None} (falsy class = drop).
    ``schema_map``: {class_name -> label_id}.
    Returns per-marker applied counts.
    """
    data = np.load(Path(sidecar_npz))
    comp, gidx, marker_cids = data["comp"], data["gidx"], data["marker_cids"]
    applied: dict[str, dict] = {}
    for marker, cls in decisions.items():
        marker = int(marker)
        if not cls or marker < 1 or marker > len(marker_cids):
            continue
        label_id = int(schema_map[cls])
        idx = gidx[comp == int(marker_cids[marker - 1])]
        session.apply_label(idx, label_id)
        applied[str(marker)] = {"class": cls, "label_id": label_id, "events": int(idx.size)}
    return applied
