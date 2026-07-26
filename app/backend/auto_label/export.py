"""Session export.

``export_session`` serialises a completed auto-label session into a compact,
shareable bundle under ``SESSIONS_DIR/<id>/export/``:

  - labels.json : dataset id + per-object compact records + unresolved review
  - report.json : machine-readable counts / confidence / failure modes / thresholds
  - report.md   : human-readable summary

NO per-event arrays are ever written here — only counts, scores, bbox and time
windows. The contract keeps outputs COMPACT.
"""
from __future__ import annotations

import json
from pathlib import Path

# Guarded sibling import (parallel dev). SESSIONS_DIR is the only thing we need
# from session_state; fall back to a sibling-relative path otherwise.
try:  # pragma: no cover
    from auto_label.session_state import SESSIONS_DIR
except Exception:
    SESSIONS_DIR = Path(__file__).resolve().parents[1] / "sessions"

# Reuse the default thresholds + helpers from the pipeline module.
try:
    from auto_label.pipeline import (
        _FALLBACK_THRESHOLDS,
        _session_dir,
        _sid,
        _thresholds,
    )
except Exception:  # pragma: no cover - keep export importable in isolation
    _FALLBACK_THRESHOLDS = {
        "auto_accept_threshold": 0.85,
        "review_threshold": 0.55,
        "max_neighbor_risk": 0.40,
        "max_fragmentation_score": 0.35,
    }

    def _sid(session) -> str:
        for attr in ("session_id", "id", "sid"):
            val = getattr(session, attr, None)
            if val:
                return str(val)
        return "session"

    def _session_dir(session) -> Path:
        for attr in ("session_dir", "dir", "path", "root"):
            val = getattr(session, attr, None)
            if val:
                return Path(val)
        return Path(SESSIONS_DIR) / _sid(session)

    def _thresholds(session) -> dict:
        th = getattr(session, "thresholds", None)
        if isinstance(th, dict) and th:
            return dict(th)
        return dict(_FALLBACK_THRESHOLDS)


_OBJECT_FIELDS = ("candidate_id", "label_id", "confidence", "event_count", "bbox_xy", "time_window_us")
_REVIEW_FIELDS = (
    "review_id", "candidate_id", "reason", "confidence", "time_window_us", "roi", "suggested_action",
)


def _compact_object(rec: dict) -> dict:
    return {k: rec.get(k) for k in _OBJECT_FIELDS}


def _compact_review(rec: dict) -> dict:
    return {k: rec.get(k) for k in _REVIEW_FIELDS}


def export_session(
    session,
    fmt: str = "json",
    include_confidence: bool = True,
    include_review_status: bool = True,
) -> dict:
    """Write the export bundle for ``session`` and return a compact result dict."""
    sid = _sid(session)
    out_dir = _session_dir(session) / "export"
    out_dir.mkdir(parents=True, exist_ok=True)

    accepted = list(getattr(session, "accepted", []) or [])
    review = list(getattr(session, "review", []) or [])
    rejected = list(getattr(session, "rejected", []) or [])

    objects = []
    for rec in accepted:
        obj = _compact_object(rec)
        if not include_confidence:
            obj.pop("confidence", None)
        objects.append(obj)

    review_unresolved = [_compact_review(rec) for rec in review]
    if not include_review_status:
        for item in review_unresolved:
            item.pop("suggested_action", None)

    labels_payload = {
        "dataset_id": getattr(session, "dataset_id", None),
        "objects": objects,
        "review_unresolved": review_unresolved,
    }
    (out_dir / "labels.json").write_text(
        json.dumps(labels_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # ── Report (counts / mean confidence / failure modes / thresholds) ──────
    confs = [float(r.get("confidence", 0.0)) for r in accepted if r.get("confidence") is not None]
    mean_conf = round(sum(confs) / len(confs), 3) if confs else 0.0
    failure_modes = sorted(
        {r.get("reason", "") for r in review} | {r.get("reason", "") for r in rejected}
    )
    failure_modes = [fm for fm in failure_modes if fm]
    thresholds = _thresholds(session)

    report = {
        "session_id": sid,
        "dataset_id": getattr(session, "dataset_id", None),
        "objects_exported": len(objects),
        "review_items_unresolved": len(review_unresolved),
        "rejected_candidates": len(rejected),
        "mean_confidence": mean_conf,
        "failure_modes": failure_modes,
        "thresholds": thresholds,
    }
    (out_dir / "report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    md_lines = [
        f"# Export report — {sid}",
        "",
        f"- Dataset: `{report['dataset_id']}`",
        f"- Objects exported: **{report['objects_exported']}**",
        f"- Unresolved review items: {report['review_items_unresolved']}",
        f"- Rejected candidates: {report['rejected_candidates']}",
        f"- Mean confidence: {report['mean_confidence']}",
        "",
        "## Failure modes",
        "",
    ]
    md_lines += [f"- {fm}" for fm in failure_modes] if failure_modes else ["- none"]
    md_lines += ["", "## Thresholds", ""]
    md_lines += [f"- {k}: {v}" for k, v in thresholds.items()]
    md_lines.append("")
    (out_dir / "report.md").write_text("\n".join(md_lines), encoding="utf-8")

    result = {
        "status": "exported",
        "export_uri": f"els://sessions/{sid}/export/labels.json",
        "objects_exported": len(objects),
        "review_items_unresolved": len(review_unresolved),
    }
    if review_unresolved:
        result["warning"] = f"{len(review_unresolved)} review item(s) unresolved at export"
    return result


# ── Smoke test ──────────────────────────────────────────────────────────────
def _smoke() -> None:
    import tempfile

    class FakeSession:
        def __init__(self, d):
            self.session_id = "exp_smoke"
            self.dataset_id = "synthetic"
            self.session_dir = Path(d)
            self.thresholds = dict(_FALLBACK_THRESHOLDS)
            self.accepted = [
                {
                    "candidate_id": "cand_0000",
                    "label_id": 1,
                    "confidence": 0.91,
                    "event_count": 1200,
                    "bbox_xy": [1, 2, 30, 40],
                    "time_window_us": [0, 100000],
                }
            ]
            self.review = [
                {
                    "review_id": "rev_0001",
                    "candidate_id": "cand_0001",
                    "reason": "ambiguous_confidence",
                    "confidence": 0.6,
                    "time_window_us": [100000, 200000],
                    "roi": [5, 5, 25, 25],
                    "suggested_action": "manual_review",
                }
            ]
            self.rejected = [
                {"candidate_id": "cand_0002", "confidence": 0.2, "reason": "low_confidence"}
            ]

    with tempfile.TemporaryDirectory() as d:
        sess = FakeSession(d)
        result = export_session(sess)
        export_dir = Path(d) / "export"
        labels = json.loads((export_dir / "labels.json").read_text(encoding="utf-8"))
        assert (export_dir / "report.json").exists()
        assert (export_dir / "report.md").exists()
        assert labels["dataset_id"] == "synthetic"
        assert len(labels["objects"]) == 1
        assert "event_idx" not in (export_dir / "labels.json").read_text(encoding="utf-8")
        assert result["objects_exported"] == 1
        assert result["review_items_unresolved"] == 1
        assert "warning" in result, result
        assert result["export_uri"] == "els://sessions/exp_smoke/export/labels.json"
        print("export smoke OK:", json.dumps(result))


if __name__ == "__main__":
    _smoke()
