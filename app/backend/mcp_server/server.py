"""Event Label Studio — MCP server (stdio).

Exposes COARSE-GRAINED autonomous-annotation tools to Claude Code. Heavy
event-cloud computation stays in the local backend (auto_label package); every
tool returns a COMPACT summary or a local resource handle — never raw event
arrays (design doc §9). State lives in a backend session (auto_label session);
nothing here ever writes the dataset's real labels.npy.

Run (from app/backend):
    python -m mcp_server.server
Registered with Claude Code via .mcp.json (see repo root).
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

# Make sibling backend packages importable when launched as a module.
_BACKEND = Path(__file__).resolve().parents[1]
if str(_BACKEND) not in sys.path:
    sys.path.insert(0, str(_BACKEND))

import numpy as np
from mcp.server.fastmcp import FastMCP

from cache_store import CacheStore
from auto_label.session_state import Session, SESSIONS_DIR
from auto_label.profiler import profile_dataset as _profile_dataset
from auto_label.pipeline import run_auto_label
from auto_label.export import export_session
from auto_label.decision_policy import thresholds_for_strategy
from auto_label.vision_frame import render_marked_window, apply_decisions

mcp = FastMCP("event_label_studio")
_store = CacheStore()
_SESSIONS: dict[str, Session] = {}   # in-memory cache; disk is the source of truth
_ARRAYS_CACHE: dict[str, dict] = {}  # dataset_id -> arrays (avoid reloading 16M events per call)

# Coordination files shared with the Flask app (app/backend/*.json).
_ACTIVE_PROJECT_FILE = _BACKEND / "active_project.json"
_MCP_STATUS_FILE = _BACKEND / "mcp_status.json"
_MCP_CONFIG_FILE = _BACKEND / "mcp_config.json"
_MCP_OPLOG_FILE = _BACKEND / "mcp_oplog.jsonl"
_APP_BASE = "http://127.0.0.1:5050"
_ACTIVE_MAX_AGE_S = 30           # active_project.json must be this fresh to count
_LABEL_CHUNK = 2_000_000         # max event ids per binary label request


# ── Frontend gate + status + undoable label writes ────────────────────────────
def _mcp_enabled() -> bool:
    """Read the ELS Settings MCP enable switch. Missing/corrupt file => enabled."""
    try:
        return bool(json.loads(_MCP_CONFIG_FILE.read_text(encoding="utf-8")).get("enabled", True))
    except (FileNotFoundError, json.JSONDecodeError, ValueError, OSError):
        return True


def _require_active(dataset_id: str) -> None:
    """Refuse to process a dataset unless it is the project currently open (and
    fresh) in the ELS frontend. The frontend POSTs /api/frontend/active on open;
    this reads that file so an agent can only ever touch what the user is looking
    at. Also refuses outright when MCP is disabled in ELS Settings."""
    if not _mcp_enabled():
        raise ValueError("MCP is disabled in ELS Settings (设置 → MCP 管理)")
    try:
        d = json.loads(_ACTIVE_PROJECT_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        d = None
    if (not d or d.get("dataset_id") != dataset_id
            or (time.time() - float(d.get("ts", 0))) > _ACTIVE_MAX_AGE_S):
        raise ValueError("project not open in the ELS frontend — open it first")


def _write_status(state: str, detail: str, dataset_id: str | None = None,
                  session_id: str | None = None) -> None:
    """Publish the MCP server's live status for the frontend status bar
    (read back via /api/datasets/<id>/sync). Best-effort; never fatal. When a
    task completes (state == "idle") also appends one line to mcp_oplog.jsonl for
    the frontend "recent operations" dialog, trimming the log when it grows."""
    try:
        _MCP_STATUS_FILE.write_text(json.dumps({
            "state": state, "detail": detail, "dataset_id": dataset_id,
            "session_id": session_id, "ts": time.time()}), encoding="utf-8")
    except OSError:
        pass
    if state == "idle":
        try:
            with _MCP_OPLOG_FILE.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": time.time(), "detail": detail,
                                    "dataset_id": dataset_id,
                                    "session_id": session_id}) + "\n")
            lines = _MCP_OPLOG_FILE.read_text(encoding="utf-8").splitlines()
            if len(lines) > 400:
                _MCP_OPLOG_FILE.write_text("\n".join(lines[-200:]) + "\n", encoding="utf-8")
        except OSError:
            pass


def _build_label_request(dataset_id: str, event_ids: np.ndarray, label: int):
    """Build the (url, body) for one binary label update — factored out so the
    request construction is testable without a running backend."""
    ids = np.asarray(event_ids, dtype=np.int64)
    ids = ids[ids >= 0]
    url = f"{_APP_BASE}/api/datasets/{dataset_id}/labels/update.bin?label={int(label)}&operation=assign"
    body = ids.astype("<u4").tobytes()
    return url, body


def _apply_labels_via_app(dataset_id: str, event_ids: np.ndarray, label: int) -> int:
    """Write labels through the Flask app's binary label endpoint (never touch
    labels.npy directly) so the write lands on the app's undo/redo stack and is
    undoable per class in the frontend. Chunks very large id arrays. Raises if
    the backend isn't running."""
    ids = np.asarray(event_ids, dtype=np.int64)
    ids = ids[ids >= 0]
    total = 0
    for start in range(0, ids.size, _LABEL_CHUNK):
        url, body = _build_label_request(dataset_id, ids[start:start + _LABEL_CHUNK], label)
        req = urllib.request.Request(
            url, data=body, method="POST",
            headers={"Content-Type": "application/octet-stream", "X-ELS-Actor": "mcp"})
        try:
            with urllib.request.urlopen(req) as resp:
                res = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise ValueError(f"label update rejected by backend: {exc.read().decode('utf-8', 'ignore')}") from exc
        except urllib.error.URLError as exc:
            raise ValueError(
                "ELS backend is not running - start it with the launcher for your "
                "platform in app/ (run-windows.bat, run-macos.command or run-linux.sh)"
            ) from exc
        total += int(res.get("updated", 0))
    return total


def _arrays(dataset_id: str) -> dict:
    a = _ARRAYS_CACHE.get(dataset_id)
    if a is None:
        a = _store.arrays(dataset_id)
        _ARRAYS_CACHE[dataset_id] = a
    return a


def _get_session(session_id: str) -> Session:
    s = _SESSIONS.get(session_id)
    if s is None:
        if not (SESSIONS_DIR / str(session_id)).is_dir():
            raise ValueError(f"unknown session_id: {session_id}")
        s = Session.load(session_id)
        _SESSIONS[session_id] = s
    return s


# ── Session tools ─────────────────────────────────────────────────────────────
@mcp.tool()
def launch_visible_session(dataset_id: str, mode: str = "agent_visible",
                           strategy: str = "high_precision") -> dict:
    """Create a backend annotation session for a dataset and return its handle.

    The Web UI 'Agent Mode' that visually follows the session is a separate
    (not-yet-implemented) frontend phase; `web_url` points at the app and
    `ui_sync` reports that status honestly.
    """
    _require_active(dataset_id)
    _write_status("working", "opening session", dataset_id=dataset_id)
    summary = "launch_visible_session failed"
    try:
        s = Session.create(_store, dataset_id, mode=mode, strategy=strategy)
        s.save()
        _SESSIONS[s.session_id] = s
        summary = f"session {s.session_id} ready"
        return {"session_id": s.session_id, "dataset_id": dataset_id,
                "web_url": "http://127.0.0.1:5173", "ui_sync": "agent_mode_not_implemented",
                "status": s.status}
    finally:
        _write_status("idle", summary, dataset_id=dataset_id)


@mcp.tool()
def get_session_state(session_id: str) -> dict:
    """Return a compact snapshot of the session (status, stage, counts, revision)."""
    return _get_session(session_id).summary()


@mcp.tool()
def pause_session(session_id: str, reason: str = "user_requested_pause") -> dict:
    """Request a pause. (The MVP pipeline runs synchronously, so this is a state flag.)"""
    s = _get_session(session_id)
    _write_status("working", "pausing", dataset_id=s.dataset_id, session_id=session_id)
    try:
        s.status = "paused"
        s.append_op("claude_code", "pause_requested", reason=reason)  # MCP-initiated
        s.bump_revision()
        s.save()
        return s.summary()
    finally:
        _write_status("idle", "session paused", dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def rollback_to_operation(session_id: str, operation_id: str) -> dict:
    """Truncate the session's operation log back to a previous operation id.

    NOTE: this rolls back the operation LOG and revision; it does not currently
    revert already-applied session labels (see `note` in the result). Real
    label-state restoration is planned (snapshot per revision).
    """
    s = _get_session(session_id)
    _write_status("working", "rollback", dataset_id=s.dataset_id, session_id=session_id)
    try:
        res = s.rollback_to(operation_id)
        s.append_op("claude_code", "rollback", operation_id=operation_id)
        s.save()
        return {"session_id": session_id, **(res or {}), "state_revision": s.state_revision,
                "note": "operation log truncated; applied labels are NOT reverted"}
    finally:
        _write_status("idle", f"rolled back to {operation_id}", dataset_id=s.dataset_id, session_id=session_id)


# ── Profiling ─────────────────────────────────────────────────────────────────
@mcp.tool()
def profile_dataset(dataset_id: str, sample: int = 200_000) -> dict:
    """Compact dataset profile (events, density class, recommended strategy)."""
    _write_status("working", "profiling", dataset_id=dataset_id)
    try:
        return _profile_dataset(_store, dataset_id, sample=sample)
    finally:
        _write_status("idle", f"profiled {dataset_id}", dataset_id=dataset_id)


# ── Auto-annotation ───────────────────────────────────────────────────────────
@mcp.tool()
def auto_label_recording(session_id: str, strategy: str | None = None,
                         label_id: int = 1, sample: int = 200_000,
                         min_pts: int = 2, max_candidates: int = 200,
                         auto_accept_threshold: float | None = None,
                         review_threshold: float | None = None) -> dict:
    """Run the full local auto-annotation pipeline on a session; return a compact
    summary (accepted / review / rejected counts, mean confidence, failure modes,
    report URI). No raw events are returned."""
    s = _get_session(session_id)
    _write_status("working", "auto-labeling", dataset_id=s.dataset_id, session_id=session_id)
    result = "auto_label_recording failed"
    try:
        if strategy:
            s.strategy = strategy
            s.thresholds = thresholds_for_strategy(strategy)
        # Clamp caller-supplied overrides to safe ranges (the policy also enforces a
        # hard auto-accept floor of 0.60 regardless of this).
        if auto_accept_threshold is not None:
            s.thresholds["auto_accept_threshold"] = float(min(max(auto_accept_threshold, 0.5), 0.99))
        if review_threshold is not None:
            cap = float(s.thresholds.get("auto_accept_threshold", 0.85))
            s.thresholds["review_threshold"] = float(min(max(review_threshold, 0.3), cap))
        # Bound compute so an agent can't request an unbounded run.
        sample = max(1000, min(int(sample), 1_000_000))
        max_candidates = max(1, min(int(max_candidates), 2000))
        summary = run_auto_label(_store, s, label_id=label_id, sample=sample,
                                 min_pts=min_pts, max_candidates=max_candidates,
                                 actor="claude_code")
        _SESSIONS[session_id] = s
        result = "auto-label complete"
        return summary
    finally:
        _write_status("idle", result, dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def get_review_queue(session_id: str, limit: int = 10) -> dict:
    """Return the compact review queue (uncertain candidates needing a human)."""
    s = _get_session(session_id)
    items = list(s.review)[: max(0, min(int(limit), 100))]
    return {"session_id": session_id, "review_total": len(s.review), "items": items}


@mcp.tool()
def export_labels(session_id: str, fmt: str = "json",
                  include_confidence: bool = True,
                  include_review_status: bool = True) -> dict:
    """Export the session's accepted labels + report; returns a local export URI."""
    s = _get_session(session_id)
    _write_status("working", "exporting", dataset_id=s.dataset_id, session_id=session_id)
    try:
        return export_session(s, fmt=fmt, include_confidence=include_confidence,
                              include_review_status=include_review_status)
    finally:
        _write_status("idle", "export complete", dataset_id=s.dataset_id, session_id=session_id)


# ── Vision-assisted dense labelling (Claude Code is the vision judge) ───────────
@mcp.tool()
def render_marked_frame(session_id: str, t_start_ms: float, t_end_ms: float,
                        vxy: float = 15, vt_ms: float = 100, min_pts: int = 2,
                        min_events: int = 80, max_markers: int = 40) -> dict:
    """Render a SHORT time window's event frame with numbered candidate outlines
    (Set-of-Mark), so the caller can VIEW the image and judge which markers are
    real objects. Returns a compact manifest including `image_path` (Read it to
    see the frame) and `candidates` (marker, bbox, event_count, centroid). The
    heavy per-event data stays local in a sidecar for `apply_vision_decisions`."""
    s = _get_session(session_id)
    _write_status("working", "rendering frame", dataset_id=s.dataset_id, session_id=session_id)
    try:
        frames_dir = SESSIONS_DIR / session_id / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        a, b = int(t_start_ms), int(t_end_ms)
        out = frames_dir / f"f_{a}_{b}.png"
        manifest = render_marked_window(
            _arrays(s.dataset_id), _store.meta(s.dataset_id),
            a * 1000, b * 1000, out,
            vxy=vxy, vt_us=int(vt_ms * 1000), min_pts=min_pts,
            min_events=int(min_events), max_markers=int(max_markers),
        )
        s.append_op("system", "render_marked_frame", frame_id=manifest["frame_id"],
                    window=manifest["t_window_us"], candidates=manifest["candidate_count"])
        s.save()
        return manifest
    finally:
        _write_status("idle", "frame rendered", dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def apply_vision_decisions(session_id: str, frame_id: str, keep_markers: list[int],
                           label_id: int = 1, class_name: str = "object") -> dict:
    """DENSELY label the kept markers from a rendered frame (every event of each
    kept connected component). `keep_markers` is the list of marker numbers the
    vision judge decided are real objects. Writes to the SESSION (call
    `commit_session_labels` to make them visible in the project)."""
    s = _get_session(session_id)
    _write_status("working", "labeling markers", dataset_id=s.dataset_id, session_id=session_id)
    events = 0
    try:
        sidecar = SESSIONS_DIR / session_id / "frames" / f"{frame_id}.npz"
        if not sidecar.exists():
            raise ValueError(f"unknown frame_id: {frame_id}")
        decisions = {int(m): class_name for m in keep_markers}
        applied = apply_decisions(s, sidecar, decisions, {class_name: int(label_id)})
        # Make sure the dataset schema carries this class (so the UI can colour it).
        labels = _store.schema(s.dataset_id).get("labels", [])
        if not any(int(l.get("id", -99)) == int(label_id) for l in labels):
            labels.append({"id": int(label_id), "name": class_name, "color": "#ff6430"})
            _store.save_schema(s.dataset_id, {"labels": labels})
        events = sum(v["events"] for v in applied.values())
        s.append_op("claude_code", "apply_vision_decisions", frame_id=frame_id,
                    kept=len(applied), events=events)
        s.bump_revision()
        s.save()
        return {"session_id": session_id, "frame_id": frame_id, "applied": applied,
                "events_labelled": events}
    finally:
        _write_status("idle", f"labeled {events} events (session)",
                      dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def commit_session_labels(session_id: str) -> dict:
    """EXPLICITLY write the session's labels into the OPEN project, through the
    ELS app's label API so every change lands on the app's undo/redo stack (one
    request per label id → undoable per class in the frontend). Only events the
    session actually labeled (>= 0) and that differ from the project's current
    labels are written; the app's LabelManager owns persistence."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "committing labels", dataset_id=s.dataset_id, session_id=session_id)
    summary = "commit failed"
    try:
        # Diff session labels against the project's current labels: only the
        # events the session set (>= 0) that differ from the project are new.
        proj = _store.labels_ro(s.dataset_id)
        n = min(len(proj), len(s.labels))
        sess = np.asarray(s.labels[:n], dtype=np.int16)
        cur = np.asarray(proj[:n], dtype=np.int16)
        del proj
        idx = np.flatnonzero((sess >= 0) & (sess != cur))
        per_label: dict[str, int] = {}
        for cls in np.unique(sess[idx]):
            gidx = idx[sess[idx] == cls]
            per_label[str(int(cls))] = _apply_labels_via_app(s.dataset_id, gidx, int(cls))
        total = int(sum(per_label.values()))
        s.append_op("claude_code", "commit_to_project", events=total)
        s.save()
        summary = f"committed {total} events"
        return {"session_id": session_id, "dataset_id": s.dataset_id,
                "events_committed": total, "per_label": per_label,
                "note": "labels written via the app — undoable per class in the ELS frontend"}
    finally:
        _write_status("idle", summary, dataset_id=s.dataset_id, session_id=session_id)


# ── autolabel v2: calibration-first, preference-aligned auto-labeling ─────────
# Validated on rain (13M-event human GT, held-out): geometry P=0.995-0.997 /
# R=0.96-0.99 event-level; Claude exemplar class judgment 6/6 blind frames.
from autolabel_v2 import api as v2


@mcp.tool()
def calibrate_project(dataset_id: str) -> dict:
    """Learn acceptance rules, class priors and per-class visual exemplars from
    the project's OWN human labels (preference alignment). Persists calibration
    into the project cache. Must be run once before propose_tracklets. Returns
    rules + exemplar PNG path + per-class object counts."""
    _require_active(dataset_id)
    _write_status("working", "calibrating", dataset_id=dataset_id)
    summary = "calibrate failed"
    try:
        res = v2.calibrate_project(_store, dataset_id)
        summary = f"calibrate: {res.get('status')}"
        return res
    finally:
        _write_status("idle", summary, dataset_id=dataset_id)


@mcp.tool()
def propose_tracklets(session_id: str, t_start_ms: float, t_end_ms: float) -> dict:
    """Run the calibrated pipeline (sliding-window CC + linking) on a time
    range. Returns a compact manifest of candidate tracklets split into
    'accept' (passed the user-derived rules) and 'review' bands, with per-
    tracklet stats and suggested frame times. Dense event indices stay local."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "proposing tracklets", dataset_id=s.dataset_id, session_id=session_id)
    summary = "propose_tracklets failed"
    try:
        calib = v2.load_calibration(_store, s.dataset_id)
        if calib is None or calib.get("status") != "ok":
            raise ValueError("project not calibrated — run calibrate_project first")
        man = v2.propose(_store, s, int(t_start_ms * 1000), int(t_end_ms * 1000), calib)
        s.append_op("system", "v2_propose", t_range=man["t_range_us"],
                    candidates=len(man["tracklets"]))
        s.save()
        summary = f"{len(man['tracklets'])} tracklet candidates"
        return man
    finally:
        _write_status("idle", summary, dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def render_tracklet_film(session_id: str, tracklet_id: str) -> dict:
    """Render a filmstrip PNG (3 frames across the tracklet's life) for ONE
    proposed tracklet, plus the calibration exemplar strip path. READ both
    images, compare the candidate against the labeled exemplars, then decide
    class / reject via apply_tracklet_decisions."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "rendering film", dataset_id=s.dataset_id, session_id=session_id)
    try:
        calib = v2.load_calibration(_store, s.dataset_id)
        return v2.render_film(_store, s, tracklet_id, calib)
    finally:
        _write_status("idle", f"film {tracklet_id} rendered", dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def apply_tracklet_decisions(session_id: str, decisions: list[dict]) -> dict:
    """Apply vision judgments: decisions = [{"id": "a0", "class_id": 2,
    optional "t_start_s"/"t_end_s" to split merged tracklets}]. Labels every
    event of each decided tracklet (dense) in the SESSION labels. Omit a
    tracklet to reject it. Use commit_session_labels to write to the project."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "applying tracklets", dataset_id=s.dataset_id, session_id=session_id)
    events = 0
    try:
        calib = v2.load_calibration(_store, s.dataset_id)
        applied = v2.apply_decisions(_store, s, decisions, calib)
        events = sum(a["events"] for a in applied)
        s.append_op("claude_code", "v2_apply", decisions=len(applied), events=events)
        s.save()
        return {"session_id": session_id, "applied": applied}
    finally:
        _write_status("idle", f"labeled {events} events (session)",
                      dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def evaluate_session_vs_gt(session_id: str, t_start_ms: float,
                           t_end_ms: float) -> dict:
    """Grade SESSION labels against the PROJECT's human labels on a range
    (only meaningful where the project is human-labeled): event-level
    precision / recall / F1 + class accuracy on true positives."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "evaluating", dataset_id=s.dataset_id, session_id=session_id)
    try:
        return v2.evaluate_vs_gt(_store, s, int(t_start_ms * 1000), int(t_end_ms * 1000))
    finally:
        _write_status("idle", "evaluation complete", dataset_id=s.dataset_id, session_id=session_id)


# ── autolabel v2: completion (fill misses in the user's manual annotation) ────
@mcp.tool()
def propose_completions(session_id: str, t_start_ms: float, t_end_ms: float,
                        dilate: int = 2) -> dict:
    """Find MISSES left by the user's two-stage manual annotation: the user's own
    labeled events define the objects; unlabeled events sitting inside each
    object's dilated footprint are completion candidates. Returns a compact
    manifest (one entry per object with a fill; dense indices stay local).
    Requires calibration (run calibrate_project first)."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "proposing completions", dataset_id=s.dataset_id, session_id=session_id)
    summary = "propose_completions failed"
    try:
        calib = v2.load_calibration(_store, s.dataset_id)
        if calib is None or calib.get("status") != "ok":
            raise ValueError("project not calibrated — run calibrate_project first")
        man = v2.propose_completions(_store, s, int(t_start_ms * 1000),
                                     int(t_end_ms * 1000), calib, dilate=int(dilate))
        s.append_op("system", "v2_propose_completions", t_range=man["t_range_us"],
                    candidates=len(man["completions"]))
        s.save()
        summary = f"{len(man['completions'])} completion candidates"
        return man
    finally:
        _write_status("idle", summary, dataset_id=s.dataset_id, session_id=session_id)


@mcp.tool()
def apply_completions(session_id: str, ids: list[str]) -> dict:
    """Apply chosen completion candidates straight to the OPEN project through
    the ELS app (undoable per class in the frontend — no session-label detour).
    `ids` are candidate ids from propose_completions. Returns per-id applied
    counts."""
    s = _get_session(session_id)
    _require_active(s.dataset_id)
    _write_status("working", "applying completions", dataset_id=s.dataset_id, session_id=session_id)
    total = 0
    try:
        d = s.session_dir() / "v2_completions"
        manifest = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
        by_id = {e["id"]: e for e in manifest["completions"]}
        applied = []
        for cid in ids:
            entry = by_id.get(str(cid))
            if entry is None:
                raise ValueError(f"unknown completion id: {cid}")
            gidx = np.load(d / f"{cid}.npz")["gidx"]
            n = _apply_labels_via_app(s.dataset_id, gidx, int(entry["class_id"]))
            applied.append({"id": str(cid), "class_id": int(entry["class_id"]), "applied": n})
            total += n
        s.append_op("claude_code", "v2_apply_completions", ids=len(applied), events=total)
        s.save()
        return {"session_id": session_id, "applied": applied,
                "note": "written via the app — undoable per class in the ELS frontend"}
    finally:
        _write_status("idle", f"applied {total} completion events",
                      dataset_id=s.dataset_id, session_id=session_id)


if __name__ == "__main__":
    mcp.run()   # stdio transport
