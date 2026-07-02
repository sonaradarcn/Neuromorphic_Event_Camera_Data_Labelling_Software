"""Voxel connected-components — the algorithm core for auto-labelling.

Self-contained replica of the app's "magic wand" voxel segmentation
(see app.py::_wand_voxel_struct). Events are binned into spatiotemporal
voxels; a voxel is "occupied" only if it holds >= min_pts events, and
26-connectivity connected components are computed over occupied voxels.

Packing follows the app exactly: voxel coords are packed into a single
int64 key with bit shifts 40 / 20 and 20-bit fields, so this stays
consistent with the user's interactive wand.
"""

from __future__ import annotations

import numpy as np

# Bit layout for the packed int64 voxel key (matches app.py exactly):
#   key = (vx << 40) | (vy << 20) | vt   with 20-bit fields for vy / vt.
_SHIFT_X, _SHIFT_Y, _MASK20 = 40, 20, (1 << 20) - 1

# 26-connectivity offsets in (dx, dy, dt) — the 3^3 - 1 neighbours.
_OFFSETS = [
    (dx, dy, dt)
    for dx in (-1, 0, 1)
    for dy in (-1, 0, 1)
    for dt in (-1, 0, 1)
    if not (dx == 0 and dy == 0 and dt == 0)
]


def voxel_components(
    x: np.ndarray,
    y: np.ndarray,
    t: np.ndarray,
    vxy: float,
    vt_us: float,
    min_pts: int,
) -> np.ndarray:
    """Per-event connected-component ids over occupied voxels.

    Bin events into voxels (x//vxy, y//vxy, (t-t.min())//vt_us). A voxel is
    "occupied" only if it holds >= ``min_pts`` events. Run 26-connectivity
    BFS over the occupied voxels and assign each event the component id of
    its voxel.

    Returns an int32 array of length N: component id (>= 0) for events in
    occupied voxels, ``-1`` for events in too-sparse (non-occupied) voxels.
    ``min_pts == 1`` makes every non-empty voxel occupied (legacy wand).

    Implementation: ``np.unique`` on packed int64 voxel keys (with
    return_counts for the min_pts gate) + dict-based BFS over the unique
    occupied voxels. Work is O(#unique_voxels), which scales to ~150k
    unique voxels for N up to a few hundred thousand.
    """
    x = np.asarray(x)
    y = np.asarray(y)
    t = np.asarray(t)
    n = x.shape[0]
    if n == 0:
        return np.empty(0, dtype=np.int32)

    vxy = max(1, int(vxy))
    vt_us = max(1, int(vt_us))
    min_pts = int(min_pts)

    vx = x.astype(np.int64) // vxy
    vy = y.astype(np.int64) // vxy
    vt = (t.astype(np.int64) - int(t.min())) // vt_us
    keys = (vx << _SHIFT_X) | (vy << _SHIFT_Y) | vt

    uniq, inv, counts = np.unique(keys, return_inverse=True, return_counts=True)
    inv = inv.reshape(-1)
    occ = counts >= min_pts
    m = int(uniq.size)

    uniq_list = uniq.tolist()
    k2i = {int(k): i for i, k in enumerate(uniq_list)}
    comp = np.full(m, -1, dtype=np.int64)

    cid = 0
    for s in range(m):
        if not occ[s] or comp[s] != -1:
            continue
        comp[s] = cid
        stack = [s]
        while stack:
            kk = uniq_list[stack.pop()]
            cvx = kk >> _SHIFT_X
            cvy = (kk >> _SHIFT_Y) & _MASK20
            cvt = kk & _MASK20
            for dx, dy, dt in _OFFSETS:
                nk = (
                    ((cvx + dx) << _SHIFT_X)
                    | ((cvy + dy) << _SHIFT_Y)
                    | (cvt + dt)
                )
                j = k2i.get(nk)
                if j is not None and occ[j] and comp[j] == -1:
                    comp[j] = cid
                    stack.append(j)
        cid += 1

    return comp[inv].astype(np.int32)


def voxel_occupancy(
    x: np.ndarray,
    y: np.ndarray,
    t: np.ndarray,
    vxy: float,
    vt_us: float,
) -> float:
    """Density proxy in [0, 1]: occupied voxels / total grid voxels.

    "Occupied" here means non-empty (>= 1 event). The total grid is the
    bounding box of voxel coordinates spanned by the events. Returns 0.0
    for empty input.
    """
    x = np.asarray(x)
    y = np.asarray(y)
    t = np.asarray(t)
    n = x.shape[0]
    if n == 0:
        return 0.0

    vxy = max(1, int(vxy))
    vt_us = max(1, int(vt_us))

    vx = x.astype(np.int64) // vxy
    vy = y.astype(np.int64) // vxy
    vt = (t.astype(np.int64) - int(t.min())) // vt_us

    keys = (vx << _SHIFT_X) | (vy << _SHIFT_Y) | vt
    occupied = int(np.unique(keys).size)

    nx = int(vx.max() - vx.min()) + 1
    ny = int(vy.max() - vy.min()) + 1
    nt = int(vt.max() - vt.min()) + 1
    total = nx * ny * nt
    if total <= 0:
        return 0.0
    return float(occupied) / float(total)


if __name__ == "__main__":
    rng = np.random.default_rng(0)

    # Two well-separated dense blobs + scattered sparse noise.
    bx0 = rng.integers(10, 30, size=2000)
    by0 = rng.integers(10, 30, size=2000)
    bt0 = rng.integers(0, 5000, size=2000)
    bx1 = rng.integers(200, 220, size=2000)
    by1 = rng.integers(200, 220, size=2000)
    bt1 = rng.integers(50000, 55000, size=2000)
    nx = rng.integers(0, 640, size=500)
    ny = rng.integers(0, 480, size=500)
    nt = rng.integers(0, 100000, size=500)

    x = np.concatenate([bx0, bx1, nx]).astype(np.int32)
    y = np.concatenate([by0, by1, ny]).astype(np.int32)
    t = np.sort(np.concatenate([bt0, bt1, nt]).astype(np.int64))
    # (sort t independently just for a realistic time-sorted-ish vector)

    comp = voxel_components(x, y, t, vxy=15, vt_us=100000, min_pts=2)
    assert comp.shape == x.shape
    assert comp.dtype == np.int32
    n_comps = len(set(comp.tolist()) - {-1})
    n_sparse = int((comp < 0).sum())

    occ = voxel_occupancy(x, y, t, vxy=15, vt_us=100000)
    assert 0.0 <= occ <= 1.0

    # min_pts == 1 => no event is marked sparse.
    comp1 = voxel_components(x, y, t, vxy=15, vt_us=100000, min_pts=1)
    assert int((comp1 < 0).sum()) == 0

    # Empty input edge cases.
    assert voxel_components(
        np.array([], dtype=np.int32),
        np.array([], dtype=np.int32),
        np.array([], dtype=np.int64),
        15, 100000, 2,
    ).shape == (0,)
    assert voxel_occupancy(
        np.array([], dtype=np.int32),
        np.array([], dtype=np.int32),
        np.array([], dtype=np.int64),
        15, 100000,
    ) == 0.0

    print(
        f"components={n_comps} sparse_events={n_sparse} "
        f"occupancy={occ:.4f} min_pts1_sparse=0"
    )
    print("OK")
