"""Candidate discovery for the autonomous auto-annotation backend.

Groups SUBSAMPLE events into spatio-temporal blobs ("candidates") via the
voxel connected-components "wand" and packages each blob as a compact
candidate dict (see project contract). Heavy event arrays stay internal:
only the GLOBAL ``event_idx`` (indices into ``store.arrays(dataset)``) plus
counts / bbox / time-window / centroid leave this module.

Contract candidate dict::

    {
      "candidate_id":    str,                 # "cand_0007"
      "event_idx":       np.ndarray[int64],   # GLOBAL indices (INTERNAL)
      "event_count":     int,
      "bbox_xy":         [xmin, ymin, xmax, ymax],   # ints
      "time_window_us":  [t0, t1],            # ints
      "centroid_xy":     [cx, cy],            # floats
    }

``voxel_components`` is imported from ``auto_label.voxel`` per the contract
(returns int32 component id per event, -1 = sparse). If that module is not
present yet, a faithful reference implementation (the same 26-connectivity
voxel CC the app's wand uses) is used so this module is runnable standalone.
"""
from __future__ import annotations

import numpy as np

# Bit packing for (vx, vy, vt) -> int64 voxel key (matches cluster_eval wand).
_SX, _SY = 40, 20
_MASK = (1 << 20) - 1


def _reference_voxel_components(
    x: np.ndarray,
    y: np.ndarray,
    t_us: np.ndarray,
    vxy: float,
    vt_us: float,
    min_pts: int,
) -> np.ndarray:
    """Fallback voxel connected-components (26-connectivity) over events.

    Returns an int32 component id per event. Voxels holding fewer than
    ``min_pts`` events are treated as sparse and labelled -1 (and do not
    participate in connectivity). This mirrors the contract for
    ``auto_label.voxel.voxel_components`` and the app's locked wand.
    """
    n = int(len(x))
    if n == 0:
        return np.empty(0, dtype=np.int32)

    vxy = max(1, int(vxy))
    vt_us = max(1, int(vt_us))
    vx = x.astype(np.int64) // vxy
    vy = y.astype(np.int64) // vxy
    vt = (t_us.astype(np.int64) - int(t_us.min())) // vt_us
    keys = (vx << _SX) | (vy << _SY) | vt

    uniq, inv = np.unique(keys, return_inverse=True)
    inv = inv.reshape(-1)
    counts = np.bincount(inv, minlength=uniq.size)
    dense = counts >= int(min_pts)

    m = int(uniq.size)
    uniq_list = uniq.tolist()
    key_to_idx = {int(k): i for i, k in enumerate(uniq_list)}
    offs = [
        (dx, dy, dt)
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
        for dt in (-1, 0, 1)
        if not (dx == 0 and dy == 0 and dt == 0)
    ]

    comp_vox = np.full(m, -1, dtype=np.int64)
    cid = 0
    for s in range(m):
        if not dense[s] or comp_vox[s] != -1:
            continue
        comp_vox[s] = cid
        stack = [s]
        while stack:
            k = uniq_list[stack.pop()]
            cvx, cvy, cvt = k >> _SX, (k >> _SY) & _MASK, k & _MASK
            for dx, dy, dt in offs:
                nk = ((cvx + dx) << _SX) | ((cvy + dy) << _SY) | (cvt + dt)
                j = key_to_idx.get(nk)
                if j is not None and dense[j] and comp_vox[j] == -1:
                    comp_vox[j] = cid
                    stack.append(j)
        cid += 1

    return comp_vox[inv].astype(np.int32)


# Prefer the real module (per contract); fall back to the reference impl.
try:  # pragma: no cover - exercised once auto_label.voxel exists
    from auto_label.voxel import voxel_components  # type: ignore
except Exception:  # noqa: BLE001
    voxel_components = _reference_voxel_components


def discover_candidates(
    arrays: dict,
    idx: np.ndarray,
    vxy: float,
    vt_us: float,
    min_pts: int,
    max_candidates: int = 200,
    min_events: int = 50,
) -> list[dict]:
    """Discover candidate blobs from a subsample of an event cloud.

    Runs voxel connected-components on the events at ``idx`` (the subsample),
    groups them by component id (ignoring sparse -1), and builds a compact
    candidate dict per component with >= ``min_events`` events. Candidates are
    sorted by event_count (desc) and the top ``max_candidates`` are returned,
    re-numbered cand_0000, cand_0001, ...

    Parameters
    ----------
    arrays : dict
        Full dataset arrays (1-D numpy): "x", "y", "t_us", at least.
    idx : np.ndarray
        GLOBAL indices into ``arrays`` selecting the subsample to cluster.
    vxy, vt_us, min_pts :
        Voxel size (px), voxel duration (us), and min events/voxel for the
        wand (passed straight to voxel_components).
    max_candidates : int
        Keep at most this many candidates (largest first).
    min_events : int
        Drop components with fewer than this many subsample events.
    """
    idx = np.asarray(idx, dtype=np.int64).reshape(-1)
    if idx.size == 0:
        return []

    sub_x = np.asarray(arrays["x"])[idx]
    sub_y = np.asarray(arrays["y"])[idx]
    sub_t = np.asarray(arrays["t_us"])[idx]

    comp = voxel_components(sub_x, sub_y, sub_t, vxy, vt_us, min_pts)
    comp = np.asarray(comp).reshape(-1)
    if comp.size != idx.size:
        raise ValueError(
            f"voxel_components returned {comp.size} ids for {idx.size} events"
        )

    # Group local positions by component id, ignoring sparse (-1).
    valid = comp >= 0
    if not np.any(valid):
        return []
    local_pos = np.nonzero(valid)[0]
    comp_valid = comp[local_pos]
    order = np.argsort(comp_valid, kind="stable")
    local_pos = local_pos[order]
    comp_sorted = comp_valid[order]
    # Split points where the component id changes.
    boundaries = np.nonzero(np.diff(comp_sorted))[0] + 1
    groups = np.split(local_pos, boundaries)

    candidates: list[dict] = []
    for members in groups:
        if members.size < min_events:
            continue
        gx = sub_x[members]
        gy = sub_y[members]
        gt = sub_t[members]
        candidates.append(
            {
                "candidate_id": "",  # assigned after sorting
                "event_idx": idx[members].astype(np.int64),
                "event_count": int(members.size),
                "bbox_xy": [
                    int(gx.min()),
                    int(gy.min()),
                    int(gx.max()),
                    int(gy.max()),
                ],
                "time_window_us": [int(gt.min()), int(gt.max())],
                "centroid_xy": [float(gx.mean()), float(gy.mean())],
            }
        )

    # Largest first, then keep the top-k and (re-)assign stable ids.
    candidates.sort(key=lambda c: c["event_count"], reverse=True)
    candidates = candidates[: int(max_candidates)]
    for i, cand in enumerate(candidates):
        cand["candidate_id"] = f"cand_{i:04d}"
    return candidates


if __name__ == "__main__":
    rng = np.random.default_rng(0)

    def _blob(cx, cy, ct, n, sxy=4.0, st=4000.0):
        x = rng.normal(cx, sxy, n)
        y = rng.normal(cy, sxy, n)
        t = rng.normal(ct, st, n)
        return x, y, t

    blobs = [
        _blob(40, 40, 30_000, 4000),
        _blob(160, 120, 120_000, 3000),
        _blob(90, 200, 240_000, 2000),
    ]
    xs = np.concatenate([b[0] for b in blobs])
    ys = np.concatenate([b[1] for b in blobs])
    ts = np.concatenate([b[2] for b in blobs])
    sort = np.argsort(ts)
    arrays = {
        "x": np.clip(xs[sort], 0, 255).astype(np.int32),
        "y": np.clip(ys[sort], 0, 255).astype(np.int32),
        "t_us": ts[sort].astype(np.int64),
        "polarity": (rng.random(xs.size) < 0.5).astype(np.uint8),
    }
    idx = np.arange(arrays["x"].size, dtype=np.int64)

    cands = discover_candidates(
        arrays, idx, vxy=8, vt_us=10_000, min_pts=2, min_events=50
    )
    print(f"discovered {len(cands)} candidates from {idx.size} events")
    for c in cands:
        assert c["event_idx"].dtype == np.int64
        assert c["event_count"] == c["event_idx"].size
        print(
            f"  {c['candidate_id']}: n={c['event_count']:5d} "
            f"bbox={c['bbox_xy']} t={c['time_window_us']} "
            f"centroid=({c['centroid_xy'][0]:.1f},{c['centroid_xy'][1]:.1f})"
        )
    assert len(cands) == 3, f"expected 3 well-separated blobs, got {len(cands)}"
    print("OK")
