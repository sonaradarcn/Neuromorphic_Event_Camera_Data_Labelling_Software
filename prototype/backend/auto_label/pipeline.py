"""Auto-label orchestration pipeline.

``run_auto_label`` drives the whole local auto-annotation flow end-to-end:
profiling -> candidate discovery -> scoring -> decision -> apply -> finalise.
Heavy event-cloud computation lives in the sibling modules; this module only
glues them together and returns a COMPACT summary (counts / scores / uris) —
NEVER raw event arrays.

Sibling imports are guarded: during parallel development a sibling may not
exist yet. The module still imports so its smoke test (which injects fakes)
can run; real runs require the siblings to be present.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

# Time-stratified subsampler lives in the backend root (already a dependency of
# cache_store); importable when running from prototype/backend.
try:
    from sampling import time_stratified_indices
except Exception:  # pragma: no cover - fallback for odd path setups
    def time_stratified_indices(t_us, max_count, bins: int = 256):
        total = len(t_us)
        if total <= max_count:
            return np.arange(total, dtype=np.uint64)
        step = max(1, total // max_count)
        return np.arange(0, total, step, dtype=np.uint64)[:max_count]

# Contract default thresholds (mirrors decision_policy.DEFAULT_THRESHOLDS).
_FALLBACK_THRESHOLDS = {
    "auto_accept_threshold": 0.85,
    "review_threshold": 0.55,
    "max_neighbor_risk": 0.40,
    "max_fragmentation_score": 0.35,
}

# ── Guarded sibling imports ────────────────────────────────────────────────
try:  # pragma: no cover - exercised in integration, not in standalone smoke
    from auto_label.voxel import voxel_components, voxel_occupancy  # noqa: F401
except Exception:
    voxel_components = voxel_occupancy = None
try:  # pragma: no cover
    from auto_label.profiler import profile_dataset
except Exception:
    profile_dataset = None
try:  # pragma: no cover
    from auto_label.candidate_discovery import discover_candidates
except Exception:
    discover_candidates = None
try:  # pragma: no cover
    from auto_label.scoring import score_candidate
except Exception:
    score_candidate = None
try:  # pragma: no cover
    from auto_label.decision_policy import decide, DEFAULT_THRESHOLDS
except Exception:
    decide = None
    DEFAULT_THRESHOLDS = dict(_FALLBACK_THRESHOLDS)
try:  # pragma: no cover
    from auto_label.session_state import Session, SESSIONS_DIR
except Exception:
    Session = None
    SESSIONS_DIR = Path(__file__).resolve().parents[1] / "sessions"


# ── Tolerant session adapters (parallel dev: exact signatures may vary) ─────
def _sid(session) -> str:
    for attr in ("session_id", "id", "sid"):
        val = getattr(session, attr, None)
        if val:
            return str(val)
    return "session"


def _session_dir(session) -> Path:
    # Real Session exposes session_dir() as a method; fakes may use an attr.
    val = getattr(session, "session_dir", None)
    if callable(val):
        try:
            return Path(val())
        except Exception:
            pass
    elif val:
        return Path(val)
    for attr in ("dir", "path", "root"):
        v = getattr(session, attr, None)
        if v and not callable(v):
            return Path(v)
    return Path(SESSIONS_DIR) / _sid(session)


def _set_stage(session, stage: str) -> None:
    setter = getattr(session, "set_stage", None)
    if callable(setter):
        try:
            setter(stage)
            return
        except TypeError:
            pass
    try:
        session.stage = stage
    except Exception:
        pass


def _set_progress(session, fraction: float, message: str = "") -> None:
    fraction = float(max(0.0, min(1.0, fraction)))
    setter = getattr(session, "set_progress", None)
    if callable(setter):
        try:
            setter(fraction, message)
            return
        except TypeError:
            try:
                setter(fraction)
                return
            except TypeError:
                pass
    try:
        session.progress = fraction
    except Exception:
        pass


def _append_op(session, actor: str, op: str, detail: str = "") -> None:
    fn = getattr(session, "append_op", None)
    if not callable(fn):
        return
    for attempt in (
        lambda: fn(actor=actor, type=op, detail=detail),  # real Session
        lambda: fn(actor=actor, type=op),
        lambda: fn(actor, op, detail=detail),             # positional fallback
        lambda: fn(actor, op),
        lambda: fn(actor=actor, op=op, detail=detail),
        lambda: fn(op, actor=actor),
        lambda: fn(actor=actor),
        lambda: fn(op),
    ):
        try:
            attempt()
            return
        except TypeError:
            continue


def _bump_revision(session) -> None:
    fn = getattr(session, "bump_revision", None)
    if callable(fn):
        try:
            fn()
        except TypeError:
            pass


def _ensure_list(session, attr: str) -> list:
    val = getattr(session, attr, None)
    if isinstance(val, list):
        return val
    val = []
    try:
        setattr(session, attr, val)
    except Exception:
        pass
    return val


def _thresholds(session) -> dict:
    th = getattr(session, "thresholds", None)
    if isinstance(th, dict) and th:
        merged = dict(DEFAULT_THRESHOLDS)
        merged.update(th)
        return merged
    return dict(DEFAULT_THRESHOLDS)


def _strategy(session) -> str:
    return str(getattr(session, "strategy", "") or "")


# ── Sibling-call adapters ───────────────────────────────────────────────────
def _recommended_min_pts(prof, default: int) -> int:
    """Pull a recommended min_pts out of whatever profile_dataset returned."""
    rec = getattr(prof, "recommended", None)
    if rec is None and isinstance(prof, dict):
        rec = prof.get("recommended")
    if isinstance(rec, dict) and "min_pts" in rec:
        return int(rec["min_pts"])
    for attr in ("recommended_min_pts", "min_pts"):
        val = getattr(prof, attr, None)
        if val is None and isinstance(prof, dict):
            val = prof.get(attr)
        if val is not None:
            try:
                return int(val)
            except (TypeError, ValueError):
                pass
    return int(default)


def _call_score(arrays, cand, cands):
    """Call score_candidate tolerating a few plausible signatures."""
    for attempt in (
        lambda: score_candidate(arrays, cand, cands),
        lambda: score_candidate(arrays, cand),
        lambda: score_candidate(cand, arrays),
        lambda: score_candidate(cand),
    ):
        try:
            return attempt()
        except TypeError:
            continue
    raise TypeError("score_candidate signature not recognised")


def _merge_score(cand: dict, result) -> dict:
    if isinstance(result, dict) and ("scores" in result or "confidence" in result):
        scores = result.get("scores", {})
        conf = float(result.get("confidence", 0.0))
    elif isinstance(result, dict):
        scores = result
        conf = float(scores.get("overall", scores.get("confidence", 0.0)))
    elif isinstance(result, (tuple, list)) and len(result) >= 2:
        scores = result[0] if isinstance(result[0], dict) else {"value": result[0]}
        conf = float(result[1])
    else:
        scores, conf = {}, 0.0
    cand["scores"] = scores
    cand["confidence"] = float(max(0.0, min(1.0, conf)))
    return cand


def _call_decide(confidence: float, scores: dict, thresholds: dict):
    result = decide(confidence, scores, thresholds)
    if isinstance(result, (tuple, list)) and len(result) >= 2:
        return str(result[0]), str(result[1])
    if isinstance(result, dict):
        return str(result.get("decision", "review")), str(result.get("reason", ""))
    return str(result), ""


# ── Report ──────────────────────────────────────────────────────────────────
def _write_report(session, summary: dict) -> str:
    """Write report.md + report.json at the session root; return report_uri."""
    sid = _sid(session)
    out_dir = _session_dir(session)
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except Exception:
        pass
    report = {
        "session_id": sid,
        "dataset_id": getattr(session, "dataset_id", None),
        "status": summary.get("status"),
        "stage": summary.get("stage"),
        "objects_auto_accepted": summary.get("objects_auto_accepted"),
        "review_items": summary.get("review_items"),
        "rejected_candidates": summary.get("rejected_candidates"),
        "mean_confidence": summary.get("mean_confidence"),
        "failure_modes": summary.get("failure_modes"),
        "runtime_s": summary.get("runtime_s"),
        "thresholds": _thresholds(session),
    }
    try:
        (out_dir / "report.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        lines = [
            f"# Auto-label report — {sid}",
            "",
            f"- Dataset: `{report['dataset_id']}`",
            f"- Status: **{report['status']}** (stage: {report['stage']})",
            f"- Objects auto-accepted: **{report['objects_auto_accepted']}**",
            f"- Review items: {report['review_items']}",
            f"- Rejected candidates: {report['rejected_candidates']}",
            f"- Mean confidence: {report['mean_confidence']}",
            f"- Runtime: {report['runtime_s']} s",
            "",
            "## Failure modes",
            "",
        ]
        if report["failure_modes"]:
            lines += [f"- {fm}" for fm in report["failure_modes"]]
        else:
            lines.append("- none")
        lines += ["", "## Thresholds", ""]
        for key, val in report["thresholds"].items():
            lines.append(f"- {key}: {val}")
        lines.append("")
        (out_dir / "report.md").write_text("\n".join(lines), encoding="utf-8")
    except Exception:
        pass
    return f"els://sessions/{sid}/report.md"


# ── Public entry point ──────────────────────────────────────────────────────
def run_auto_label(
    store,
    session,
    *,
    label_id: int = 1,
    sample: int = 200_000,
    vxy: float = 15,
    vt_us: float = 100_000,
    min_pts: int = 2,
    max_candidates: int = 200,
    actor: str = "system",
    dense_coverage_max: float = 0.5,
) -> dict:
    """Run the full auto-label pipeline against ``store`` for ``session``.

    ``actor`` is who initiated the run ("system" for the CLI, "claude_code" for
    the MCP server); the backend compute steps are always attributed to "system".
    A density/dominance guard (rule 6) prevents dense/ill-defined scenes from
    being force-labelled: candidates from a uniform-dense / continuous-single
    scene, or any single candidate covering > ``dense_coverage_max`` of the
    subsample, are routed to review instead of auto-accept.

    Returns a COMPACT summary dict; never embeds event arrays.
    """
    t_start = time.perf_counter()
    dataset_id = session.dataset_id

    # 1) Profiling ----------------------------------------------------------
    _set_stage(session, "profiling")
    _set_progress(session, 0.05, "profiling dataset")
    prof = profile_dataset(store, dataset_id, sample)
    density_class = (prof.get("density_class") if isinstance(prof, dict)
                     else getattr(prof, "density_class", None))
    dense_scene = density_class in ("uniform_dense", "continuous_single")
    _append_op(session, actor, "run_started",
               f"strategy={_strategy(session)} min_pts={min_pts} density={density_class}")
    _append_op(session, "system", "profiling", f"density_class={density_class}")
    _bump_revision(session)

    # 2) Candidate discovery ------------------------------------------------
    _set_stage(session, "candidate_discovery")
    _set_progress(session, 0.25, "discovering candidates")
    arrays = store.arrays(dataset_id)
    idx = time_stratified_indices(arrays["t_us"], sample).astype(np.int64)
    sample_n = int(len(idx))
    cands = discover_candidates(arrays, idx, vxy, vt_us, min_pts, max_candidates)
    cands = list(cands)
    _append_op(session, "system", "candidate_discovery", f"candidates={len(cands)}")
    _bump_revision(session)

    # 3) Scoring ------------------------------------------------------------
    _set_stage(session, "scoring")
    _set_progress(session, 0.55, "scoring candidates")
    for cand in cands:
        _merge_score(cand, _call_score(arrays, cand, cands))
    _append_op(session, "system", "scoring", f"scored={len(cands)}")
    _bump_revision(session)

    # 4) Decision -----------------------------------------------------------
    _set_stage(session, "decision")
    _set_progress(session, 0.75, "applying decision policy")
    thresholds = _thresholds(session)
    for cand in cands:
        cand["decision"], cand["reason"] = _call_decide(
            cand.get("confidence", 0.0), cand.get("scores", {}), thresholds
        )
    _append_op(session, "system", "decision", "policy applied")
    _bump_revision(session)

    # 5) Apply --------------------------------------------------------------
    _set_stage(session, "applying")
    _set_progress(session, 0.9, "applying labels")
    accepted = _ensure_list(session, "accepted")
    review = _ensure_list(session, "review")
    rejected = _ensure_list(session, "rejected")
    n_review = 0
    n_guarded = 0
    for cand in cands:
        decision = cand.get("decision", "review")
        # Density/dominance guard (safety rule 6): never auto-accept in a
        # dense/ill-defined scene, or when a single candidate dominates the frame
        # (the classic dense-collapse where one component IS the whole cloud).
        # Such cases are routed to review instead, regardless of confidence.
        if decision == "auto_accept":
            coverage = cand.get("event_count", 0) / max(1, sample_n)
            if dense_scene:
                decision, cand["reason"] = "review", "scene_too_dense"
                n_guarded += 1
            elif coverage > dense_coverage_max:
                decision, cand["reason"] = "review", "dominant_component"
                n_guarded += 1
            cand["decision"] = decision
        compact = {
            "candidate_id": cand["candidate_id"],
            "confidence": round(float(cand.get("confidence", 0.0)), 4),
            "event_count": int(cand.get("event_count", 0)),
            "bbox_xy": cand.get("bbox_xy"),
            "time_window_us": cand.get("time_window_us"),
        }
        if decision == "auto_accept":
            apply_fn = getattr(session, "apply_label", None)
            if callable(apply_fn):
                apply_fn(cand["event_idx"], label_id)
            accepted.append({**compact, "label_id": int(label_id)})
        elif decision == "review":
            n_review += 1
            review.append(
                {
                    "review_id": f"rev_{n_review:04d}",
                    "candidate_id": cand["candidate_id"],
                    "reason": cand.get("reason", ""),
                    "confidence": round(float(cand.get("confidence", 0.0)), 4),
                    "time_window_us": cand.get("time_window_us"),
                    "roi": cand.get("bbox_xy"),
                    "suggested_action": "manual_review",
                }
            )
        else:  # reject
            rejected.append({**compact, "reason": cand.get("reason", "")})
    _append_op(
        session,
        "system",
        "applying",
        f"accepted={len(accepted)} review={len(review)} rejected={len(rejected)}",
    )
    _bump_revision(session)

    # 6) Finalise -----------------------------------------------------------
    _set_stage(session, "completed")
    _set_progress(session, 1.0, "completed")
    try:
        session.status = "completed"
    except Exception:
        pass

    confidences = [float(c.get("confidence", 0.0)) for c in cands]
    mean_conf = round(sum(confidences) / len(confidences), 3) if confidences else 0.0
    failure_modes = sorted(
        {item.get("reason", "") for item in review}
        | {item.get("reason", "") for item in rejected}
    )
    failure_modes = [fm for fm in failure_modes if fm]

    summary = {
        "session_id": _sid(session),
        "status": getattr(session, "status", "completed"),
        "stage": getattr(session, "stage", "completed"),
        "objects_auto_accepted": len(accepted),
        "review_items": len(review),
        "rejected_candidates": len(rejected),
        "mean_confidence": mean_conf,
        "failure_modes": failure_modes,
        "runtime_s": round(time.perf_counter() - t_start, 3),
        # Transparency: scene density + the dense/dominance guard + the fact that
        # discovery/labelling ran on a subsample (so event_count is a subsample
        # count, not the object's true size).
        "density_class": density_class,
        "scene_flagged_dense": bool(dense_scene),
        "guarded_to_review": int(n_guarded),
        "sample_size": sample_n,
        "labels_are_subsampled": True,
    }
    summary["report_uri"] = _write_report(session, summary)

    save_fn = getattr(session, "save", None)
    if callable(save_fn):
        save_fn()

    return summary


# ── Smoke test ──────────────────────────────────────────────────────────────
def _smoke() -> None:
    """Standalone smoke: inject fake siblings + a fake session, run the flow."""
    import tempfile

    rng = np.random.default_rng(0)
    n = 5_000
    t = np.sort(rng.integers(0, 1_000_000, n)).astype(np.int64)
    arrays = {
        "x": rng.integers(0, 128, n).astype(np.int32),
        "y": rng.integers(0, 128, n).astype(np.int32),
        "t_us": t,
        "polarity": rng.integers(0, 2, n).astype(np.uint8),
        "label": np.full(n, -1, dtype=np.int16),
        "event_id": np.arange(n, dtype=np.uint64),
    }

    class FakeStore:
        def arrays(self, _ds):
            return arrays

        def meta(self, _ds):
            return {"width": 128, "height": 128, "event_count": n}

    class FakeProfile:
        recommended = {"min_pts": 3}

    class FakeSession:
        def __init__(self, d):
            self.session_id = "smoke_sess"
            self.dataset_id = "synthetic"
            self.stage = "created"
            self.progress = 0.0
            self.status = "running"
            self.strategy = "profile_adaptive"
            self.thresholds = dict(_FALLBACK_THRESHOLDS)
            self.accepted = []
            self.review = []
            self.rejected = []
            self.revision = 0
            self.ops = []
            self.session_dir = Path(d)
            self.applied = 0

        def apply_label(self, event_idx, label_id):
            self.applied += int(len(event_idx))

        def append_op(self, actor, op, detail=""):
            self.ops.append((actor, op, detail))

        def bump_revision(self):
            self.revision += 1

        def save(self):
            pass

    # Fake siblings (3 clear clusters -> accept / review / reject by confidence).
    def fake_profile(_store, _ds, _sample):
        return FakeProfile()

    def fake_discover(_arrays, idx, _vxy, _vt, _min_pts, _max):
        out = []
        chunk = max(1, len(idx) // 3)
        for k in range(3):
            sub = idx[k * chunk : (k + 1) * chunk]
            if not len(sub):
                continue
            xs = _arrays["x"][sub]
            ys = _arrays["y"][sub]
            ts = _arrays["t_us"][sub]
            out.append(
                {
                    "candidate_id": f"cand_{k:04d}",
                    "event_idx": np.asarray(sub, dtype=np.int64),
                    "event_count": int(len(sub)),
                    "bbox_xy": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                    "time_window_us": [int(ts.min()), int(ts.max())],
                    "centroid_xy": [float(xs.mean()), float(ys.mean())],
                }
            )
        return out

    confs = iter([0.95, 0.65, 0.20])

    def fake_score(_arrays, _cand, _cands):
        c = next(confs)
        return {"scores": {"density": c, "fragmentation": 0.1, "neighbor_risk": 0.1}, "confidence": c}

    def fake_decide(confidence, _scores, th):
        if confidence >= th["auto_accept_threshold"]:
            return "auto_accept", "high_confidence"
        if confidence >= th["review_threshold"]:
            return "review", "ambiguous_confidence"
        return "reject", "low_confidence"

    g = globals()
    saved = {k: g.get(k) for k in ("profile_dataset", "discover_candidates", "score_candidate", "decide")}
    g["profile_dataset"] = fake_profile
    g["discover_candidates"] = fake_discover
    g["score_candidate"] = fake_score
    g["decide"] = fake_decide
    try:
        with tempfile.TemporaryDirectory() as d:
            sess = FakeSession(d)
            summary = run_auto_label(FakeStore(), sess, label_id=1, sample=3_000)
    finally:
        g.update(saved)

    required = {
        "session_id", "status", "stage", "objects_auto_accepted", "review_items",
        "rejected_candidates", "mean_confidence", "failure_modes", "runtime_s", "report_uri",
    }
    assert required <= set(summary), f"missing keys: {required - set(summary)}"
    assert summary["objects_auto_accepted"] == 1, summary
    assert summary["review_items"] == 1, summary
    assert summary["rejected_candidates"] == 1, summary
    assert sess.applied > 0, "labels were not applied"
    assert summary["report_uri"].startswith("els://sessions/"), summary
    assert "event_idx" not in json.dumps(summary), "summary leaked event arrays"
    print("pipeline smoke OK:", json.dumps(summary))


if __name__ == "__main__":
    _smoke()
