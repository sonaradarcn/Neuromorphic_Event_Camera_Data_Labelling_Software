"""autolabel_v2 — calibration-first auto-labeling pipeline (experiment core).

Design: "vision judges, geometry localizes", rebuilt around calibration:
  1. sliding time windows over the FULL segment (dense coverage, no subsample)
  2. per-window 2D occupancy-grid connected components (vectorized scipy.ndimage)
     with a min_pts occupancy gate (kills rain streaks)
  3. footprint-overlap linking across windows (gap-tolerant) -> tracklets
     (temporal object identity)
  4. acceptance thresholds LEARNED from the user's own GT tracklets
     (preference alignment: duration / size / density priors)
  5. dilation-densified labeling of accepted tracklets (halo preference knob)

Everything is numpy/scipy vectorized; a full 11M-event segment runs in seconds.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import ndimage

_STRUCT8 = np.ones((3, 3), dtype=bool)


@dataclass
class WindowComp:
    """One connected component in one time window."""
    win: int
    comp: int
    cells: np.ndarray          # flattened occupied-cell indices (sorted)
    n_core: int                # events in occupied cells
    cx: float
    cy: float
    bbox: tuple                # x0, y0, x1, y1 (px)


@dataclass
class Tracklet:
    comps: list = field(default_factory=list)   # list[WindowComp]
    # features (filled by featurize)
    n_windows: int = 0
    duration_s: float = 0.0
    core_events: int = 0
    mean_area_cells: float = 0.0
    speed_px_s: float = 0.0
    bbox: tuple = (0, 0, 0, 0)


def window_components(x, y, t, t_start, t_end, win_us, vxy, min_pts, width, height):
    """Slice [t_start,t_end) into win_us windows; per-window occupancy-grid CC.

    Returns (comps, ev_win, ev_cell, edges):
      comps  : list[WindowComp]
      ev_win : per-event window index (int32)
      ev_cell: per-event flattened cell index (int64)
      edges  : window start times (np.ndarray)
    """
    nx = width // vxy + 1
    ny = height // vxy + 1
    edges = np.arange(t_start, t_end, win_us, dtype=np.int64)
    lo = np.searchsorted(t, t_start, "left")
    hi = np.searchsorted(t, t_end, "left")
    xs = x[lo:hi].astype(np.int64)
    ys = y[lo:hi].astype(np.int64)
    ts = t[lo:hi]
    ev_cell = (xs // vxy) * ny + (ys // vxy)
    ev_win = ((ts - t_start) // win_us).astype(np.int32)
    comps: list[WindowComp] = []
    win_bounds = np.searchsorted(ts, edges)
    win_bounds = np.append(win_bounds, hi - lo)
    for w in range(len(edges)):
        a, b = win_bounds[w], win_bounds[w + 1]
        if b - a < min_pts:
            continue
        cells = ev_cell[a:b]
        counts = np.bincount(cells, minlength=nx * ny)
        occ = (counts >= min_pts).reshape(nx, ny)
        if not occ.any():
            continue
        lbl, ncomp = ndimage.label(occ, structure=_STRUCT8)
        if ncomp == 0:
            continue
        lbl_flat = lbl.ravel()
        ev_comp = lbl_flat[cells]           # 0 = sparse cell
        wx, wy = xs[a:b], ys[a:b]
        for cid in range(1, ncomp + 1):
            sel = ev_comp == cid
            n = int(sel.sum())
            if n == 0:
                continue
            ccells = np.flatnonzero(lbl_flat == cid)
            comps.append(WindowComp(
                win=w, comp=cid, cells=ccells, n_core=n,
                cx=float(wx[sel].mean()), cy=float(wy[sel].mean()),
                bbox=(int(wx[sel].min()), int(wy[sel].min()),
                      int(wx[sel].max()), int(wy[sel].max())),
            ))
    return comps, ev_win, ev_cell, edges, lo, hi


def link_tracklets(comps, max_gap=1, ovl_min=0.2):
    """Union-find linking of window components by footprint-cell overlap.

    Components in windows w and w+g (g<=max_gap) are linked when
    |A∩B| / min(|A|,|B|) >= ovl_min.
    """
    parent = list(range(len(comps)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    by_win: dict[int, list[int]] = {}
    for i, c in enumerate(comps):
        by_win.setdefault(c.win, []).append(i)
    wins = sorted(by_win)
    for w in wins:
        for g in range(1, max_gap + 2):
            if w + g not in by_win:
                continue
            for i in by_win[w]:
                a = comps[i].cells
                for j in by_win[w + g]:
                    b = comps[j].cells
                    inter = np.intersect1d(a, b, assume_unique=True).size
                    if inter and inter / min(a.size, b.size) >= ovl_min:
                        union(i, j)
    groups: dict[int, Tracklet] = {}
    for i in range(len(comps)):
        r = find(i)
        groups.setdefault(r, Tracklet()).comps.append(comps[i])
    return list(groups.values())


def featurize(tracklets, win_us):
    for tr in tracklets:
        cs = sorted(tr.comps, key=lambda c: c.win)
        wins = sorted({c.win for c in cs})
        tr.n_windows = len(wins)
        tr.duration_s = (wins[-1] - wins[0] + 1) * win_us / 1e6
        tr.core_events = int(sum(c.n_core for c in cs))
        tr.mean_area_cells = float(np.mean([c.cells.size for c in cs]))
        x0 = min(c.bbox[0] for c in cs); y0 = min(c.bbox[1] for c in cs)
        x1 = max(c.bbox[2] for c in cs); y1 = max(c.bbox[3] for c in cs)
        tr.bbox = (x0, y0, x1, y1)
        # mean centroid speed between consecutive covered windows
        if len(cs) >= 2:
            # average per-window centroid first (a window may hold 1 comp only here)
            per_w = {}
            for c in cs:
                per_w.setdefault(c.win, []).append((c.cx, c.cy, c.n_core))
            ws = sorted(per_w)
            pts = []
            for w in ws:
                arr = np.array(per_w[w])
                wsum = arr[:, 2].sum()
                pts.append((w, (arr[:, 0] * arr[:, 2]).sum() / wsum,
                            (arr[:, 1] * arr[:, 2]).sum() / wsum))
            d = 0.0; steps = 0
            for k in range(1, len(pts)):
                dw = pts[k][0] - pts[k - 1][0]
                if dw <= 0:
                    continue
                dist = np.hypot(pts[k][1] - pts[k - 1][1], pts[k][2] - pts[k - 1][2])
                d += dist / (dw * win_us / 1e6)
                steps += 1
            tr.speed_px_s = d / steps if steps else 0.0
    return tracklets


def densify_mask(tracklets, ev_win, ev_cell, nxny, dilate, nx, ny):
    """Boolean mask (over the segment's events) of events belonging to the
    given tracklets: any event whose cell falls in a tracklet component's
    footprint dilated by `dilate` cells, in that component's window."""
    # collect per-window union of (possibly dilated) footprints
    per_win: dict[int, np.ndarray] = {}
    for tr in tracklets:
        for c in tr.comps:
            per_win.setdefault(c.win, []).append(c.cells)
    mask = np.zeros(ev_win.shape[0], dtype=bool)
    for w, cell_lists in per_win.items():
        cells = np.unique(np.concatenate(cell_lists))
        if dilate > 0:
            grid = np.zeros(nx * ny, dtype=bool)
            grid[cells] = True
            grid = ndimage.binary_dilation(
                grid.reshape(nx, ny), structure=_STRUCT8, iterations=dilate).ravel()
            cells = np.flatnonzero(grid)
        sel = ev_win == w
        mask[sel] = np.isin(ev_cell[sel], cells)
    return mask
