"""Dataset profiler — choose an annotation strategy before labelling.

Loads a dataset's event arrays, takes a small time-stratified subsample,
and computes compact density statistics (occupancy, largest-component
fraction, polarity balance). From those it classifies the cloud's density
regime and recommends a segmentation strategy + min_pts gate. Output is a
COMPACT dict (counts/fractions/strings) — never raw event arrays.
"""

from __future__ import annotations

import numpy as np

from auto_label.voxel import voxel_components, voxel_occupancy

# Profiling voxel resolution (fixed reference grid, matches design spec).
_PROFILE_VXY = 15.0
_PROFILE_VT_US = 100_000.0

# Density-class thresholds (occupancy + largest-component fraction).
_OCC_HIGH = 0.85
_OCC_LOW = 0.30
_LARGEST_HIGH = 0.90
_LARGEST_MID = 0.50

# density_class -> (recommended_strategy, recommended_min_pts).
_STRATEGY = {
    "sparse_separable": ("voxel_cc_single_event", 1),
    "dense_but_separable": ("voxel_cc_min_pts_gate", 2),
    "uniform_dense": ("voxel_cc_aggressive_gate", 3),
    "continuous_single": ("temporal_slicing_then_gate", 4),
}


def _subsample_indices(n: int, sample: int) -> np.ndarray:
    """Even strides over a time-sorted array of length ``n`` (~``sample`` items)."""
    if sample <= 0 or n <= sample:
        return np.arange(n, dtype=np.int64)
    step = n / float(sample)
    idx = (np.arange(sample, dtype=np.float64) * step).astype(np.int64)
    return np.unique(np.clip(idx, 0, n - 1))


def _classify(occ: float, largest: float) -> str:
    """Heuristic density class from voxel occupancy + largest-component fraction."""
    if occ > _OCC_HIGH and largest >= _LARGEST_HIGH:
        return "continuous_single"
    if occ > _OCC_HIGH:
        return "uniform_dense"
    if occ < _OCC_LOW and largest < _LARGEST_MID:
        return "sparse_separable"
    return "dense_but_separable"


def profile_dataset(store, dataset_id: str, sample: int = 200_000) -> dict:
    """Profile ``dataset_id`` and recommend an annotation strategy.

    Returns a COMPACT dict (no arrays):
      dataset_id, events_total, duration_ms, polarity_on_fraction,
      sample_size, voxel_vxy, voxel_vt_us, voxel_occupancy,
      largest_component_fraction, density_class, recommended_strategy,
      recommended_min_pts.
    """
    arrays = store.arrays(dataset_id)
    x = arrays["x"]
    y = arrays["y"]
    t = arrays["t_us"]
    pol = arrays["polarity"]
    n = int(x.shape[0])

    meta = store.meta(dataset_id)
    t_min = int(meta.get("t_min_us", int(t.min()) if n else 0))
    t_max = int(meta.get("t_max_us", int(t.max()) if n else 0))
    duration_ms = (t_max - t_min) / 1000.0

    if n == 0:
        return {
            "dataset_id": dataset_id,
            "events_total": 0,
            "duration_ms": 0.0,
            "polarity_on_fraction": 0.0,
            "sample_size": 0,
            "voxel_vxy": _PROFILE_VXY,
            "voxel_vt_us": _PROFILE_VT_US,
            "voxel_occupancy": 0.0,
            "largest_component_fraction": 0.0,
            "density_class": "sparse_separable",
            "recommended_strategy": _STRATEGY["sparse_separable"][0],
            "recommended_min_pts": _STRATEGY["sparse_separable"][1],
        }

    idx = _subsample_indices(n, sample)
    sx = np.asarray(x[idx])
    sy = np.asarray(y[idx])
    st = np.asarray(t[idx])
    sample_size = int(idx.shape[0])

    polarity_on_fraction = float(np.count_nonzero(pol)) / float(n)

    occ = voxel_occupancy(sx, sy, st, _PROFILE_VXY, _PROFILE_VT_US)

    comp = voxel_components(sx, sy, st, _PROFILE_VXY, _PROFILE_VT_US, min_pts=1)
    if comp.size and comp.max() >= 0:
        counts = np.bincount(comp[comp >= 0])
        largest = int(counts.max())
    else:
        largest = 0
    largest_component_fraction = largest / float(sample_size)

    density_class = _classify(occ, largest_component_fraction)
    strategy, min_pts = _STRATEGY[density_class]

    return {
        "dataset_id": dataset_id,
        "events_total": n,
        "duration_ms": round(duration_ms, 3),
        "polarity_on_fraction": round(polarity_on_fraction, 4),
        "sample_size": sample_size,
        "voxel_vxy": _PROFILE_VXY,
        "voxel_vt_us": _PROFILE_VT_US,
        "voxel_occupancy": round(occ, 4),
        "largest_component_fraction": round(largest_component_fraction, 4),
        "density_class": density_class,
        "recommended_strategy": strategy,
        "recommended_min_pts": min_pts,
    }


if __name__ == "__main__":
    from cache_store import CacheStore

    store = CacheStore()
    result = profile_dataset(store, "stars_0")
    for k, v in result.items():
        print(f"  {k}: {v}")
    assert result["events_total"] > 0
    assert "recommended_strategy" in result
    assert 0.0 <= result["voxel_occupancy"] <= 1.0
    print("OK")
