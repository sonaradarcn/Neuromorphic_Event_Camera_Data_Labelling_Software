"""Session state: the single source of truth for one auto-annotation run.

A :class:`Session` owns the per-run label array, the operation log, and the
accepted/review/rejected buckets. It is the ONLY place labels are written, and
it writes them to a SESSION-SCOPED array under ``prototype/backend/sessions/``
-- never to ``cache/<dataset>/labels.npy`` (that is the user's own data).

Persistence (``save``/``load``) lets a separate process (e.g. the MCP server
wrapper) reattach to a run started elsewhere.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import numpy as np

# prototype/backend/sessions  (this file lives in prototype/backend/auto_label/)
SESSIONS_DIR = Path(__file__).resolve().parents[1] / "sessions"

# In-memory registry so a single process can look up live sessions cheaply.
# Persistence is still required (and authoritative) for cross-process reattach.
_REGISTRY: dict[str, "Session"] = {}


def _now_iso() -> str:
    return datetime.now().isoformat()


class Session:
    """One auto-annotation run."""

    def __init__(
        self,
        session_id: str,
        dataset_id: str,
        mode: str,
        strategy: str,
        thresholds: dict,
        n_events: int,
        labels: np.ndarray | None = None,
    ) -> None:
        self.session_id = session_id
        self.dataset_id = dataset_id
        self.mode = mode
        self.status = "ready"  # ready|running|paused|completed|error
        self.stage = "init"
        self.state_revision = 0
        self.strategy = strategy
        self.thresholds = dict(thresholds)
        self.n_events = int(n_events)
        # SESSION-SCOPED label array; -1 = unlabelled. Never the user's data.
        if labels is None:
            self.labels = np.full(self.n_events, -1, dtype=np.int16)
        else:
            self.labels = np.asarray(labels, dtype=np.int16)
        self.accepted: list[dict] = []
        self.review: list[dict] = []
        self.rejected: list[dict] = []
        self.op_log: list[dict] = []
        self.progress = 0.0

    # ── construction ──────────────────────────────────────────────────────
    @classmethod
    def create(
        cls,
        store,
        dataset_id: str,
        mode: str = "agent_visible",
        strategy: str = "high_precision",
        thresholds: dict | None = None,
    ) -> "Session":
        """Create a fresh session for ``dataset_id``.

        ``n_events`` comes from the dataset meta (falling back to the array
        length). ``session_id`` is ``els_auto_<YYYYMMDD>_<NNN>`` where NNN is a
        zero-padded counter unique against both the registry and any already
        persisted sessions on disk.
        """
        # Determine dataset length.
        try:
            n_events = int(store.meta(dataset_id)["event_count"])
        except (KeyError, FileNotFoundError, TypeError):
            n_events = int(len(store.arrays(dataset_id)["t_us"]))

        # When no explicit thresholds are given, derive them from the strategy
        # preset (high_precision / balanced / high_recall) so the orchestrator's
        # strategy choice actually changes precision/recall.
        if thresholds is None:
            try:
                from auto_label.decision_policy import thresholds_for_strategy
            except ImportError:
                from decision_policy import thresholds_for_strategy
            thresholds = thresholds_for_strategy(strategy)
        thresholds = _resolve_thresholds(thresholds)

        # Atomic id allocation: reserve the session directory with an exclusive
        # mkdir so two concurrent creators (e.g. CLI + MCP server) can never pick
        # the same id and silently overwrite each other (TOCTOU-safe).
        SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
        date = datetime.now().strftime("%Y%m%d")
        prefix = f"els_auto_{date}_"
        n = 0
        while True:
            session_id = f"{prefix}{n:03d}"
            if session_id not in _REGISTRY:
                try:
                    (SESSIONS_DIR / session_id).mkdir(exist_ok=False)
                    break
                except FileExistsError:
                    pass
            n += 1

        session = cls(
            session_id=session_id,
            dataset_id=dataset_id,
            mode=mode,
            strategy=strategy,
            thresholds=thresholds,
            n_events=n_events,
        )
        _REGISTRY[session_id] = session
        return session

    # ── mutation helpers ──────────────────────────────────────────────────
    def bump_revision(self) -> int:
        self.state_revision += 1
        return self.state_revision

    def append_op(self, actor: str, type: str, **fields) -> dict:
        """Append an operation-log record and return it.

        ``actor`` is one of {"claude_code","user","system"}. Each record gets an
        auto op_id ("op_%04d"), and snapshots the current stage / state_revision
        / timestamp alongside any extra ``fields``.
        """
        if actor not in ("claude_code", "user", "system"):
            raise ValueError(f"invalid actor: {actor!r}")
        record = {
            "op_id": f"op_{len(self.op_log):04d}",
            "actor": actor,
            "type": type,
            "stage": self.stage,
            "state_revision": self.state_revision,
            "timestamp": _now_iso(),
        }
        record.update(fields)
        self.op_log.append(record)
        return record

    def apply_label(self, event_idx: np.ndarray, label_id: int) -> None:
        """Write ``label_id`` into the SESSION label array at ``event_idx``.

        This is the ONLY label write in the whole pipeline, and it touches only
        the session-scoped array (never the user's cache labels).
        """
        idx = np.asarray(event_idx, dtype=np.int64)
        if idx.size:
            self.labels[idx] = np.int16(label_id)

    # ── views ─────────────────────────────────────────────────────────────
    def summary(self) -> dict:
        """COMPACT status snapshot -- counts only, never arrays."""
        return {
            "session_id": self.session_id,
            "dataset_id": self.dataset_id,
            "status": self.status,
            "stage": self.stage,
            "progress": self.progress,
            "state_revision": self.state_revision,
            "accepted_labels": len(self.accepted),
            "review_items": len(self.review),
            "rejected": len(self.rejected),
        }

    def _state_dict(self) -> dict:
        """Everything EXCEPT the labels array (which persists as labels.npy)."""
        return {
            "session_id": self.session_id,
            "dataset_id": self.dataset_id,
            "mode": self.mode,
            "status": self.status,
            "stage": self.stage,
            "state_revision": self.state_revision,
            "strategy": self.strategy,
            "thresholds": self.thresholds,
            "n_events": self.n_events,
            "accepted": self.accepted,
            "review": self.review,
            "rejected": self.rejected,
            "op_log": self.op_log,
            "progress": self.progress,
        }

    # ── persistence ───────────────────────────────────────────────────────
    def session_dir(self) -> Path:
        return SESSIONS_DIR / self.session_id

    def save(self) -> None:
        """Persist state.json (no labels array) + labels.npy under the session dir."""
        d = self.session_dir()
        d.mkdir(parents=True, exist_ok=True)
        (d / "state.json").write_text(
            json.dumps(self._state_dict(), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        np.save(d / "labels.npy", self.labels.astype(np.int16, copy=False), allow_pickle=False)
        _REGISTRY[self.session_id] = self

    @classmethod
    def load(cls, session_id: str) -> "Session":
        d = SESSIONS_DIR / session_id
        state = json.loads((d / "state.json").read_text(encoding="utf-8"))
        labels_path = d / "labels.npy"
        labels = (
            np.load(labels_path).astype(np.int16, copy=False)
            if labels_path.exists()
            else None
        )
        session = cls(
            session_id=state["session_id"],
            dataset_id=state["dataset_id"],
            mode=state["mode"],
            strategy=state["strategy"],
            thresholds=state["thresholds"],
            n_events=state["n_events"],
            labels=labels,
        )
        session.status = state.get("status", "ready")
        session.stage = state.get("stage", "init")
        session.state_revision = state.get("state_revision", 0)
        session.accepted = state.get("accepted", [])
        session.review = state.get("review", [])
        session.rejected = state.get("rejected", [])
        session.op_log = state.get("op_log", [])
        session.progress = state.get("progress", 0.0)
        _REGISTRY[session_id] = session
        return session

    # ── rollback ──────────────────────────────────────────────────────────
    def rollback_to(self, op_id: str) -> dict:
        """Truncate the op_log so ``op_id`` is the last surviving entry.

        LIMITATION: this rolls back the operation LOG and bumps the revision,
        but the session label array is NOT replayed/inverted here, so full
        label-state rollback is only approximate. Callers that need exact label
        state should re-run the pipeline from a saved checkpoint. Buckets
        (accepted/review/rejected) are likewise not reverted.
        """
        keep = []
        found = False
        for rec in self.op_log:
            keep.append(rec)
            if rec.get("op_id") == op_id:
                found = True
                break
        if not found:
            raise KeyError(f"op_id not found: {op_id!r}")
        truncated = len(self.op_log) - len(keep)
        self.op_log = keep
        self.bump_revision()
        return {
            "rolled_back_to": op_id,
            "ops_removed": truncated,
            "state_revision": self.state_revision,
            "note": "label-array rollback is approximate; op_log truncated only",
        }


def _resolve_thresholds(thresholds: dict | None) -> dict:
    """Merge a (possibly partial) thresholds dict onto the policy defaults."""
    try:
        from auto_label.decision_policy import DEFAULT_THRESHOLDS
    except ImportError:  # when run as a script from inside auto_label/
        from decision_policy import DEFAULT_THRESHOLDS
    merged = dict(DEFAULT_THRESHOLDS)
    if thresholds:
        merged.update(thresholds)
    return merged


if __name__ == "__main__":
    import sys

    # Make 'cache_store' importable when run from prototype/backend.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from cache_store import CacheStore

    store = CacheStore()
    session = Session.create(store, "stars_0")
    print("created:", session.session_id, "n_events:", session.n_events)

    session.stage = "candidate_scan"
    session.status = "running"
    op1 = session.append_op("system", "scan_started", note="synthetic smoke")
    session.bump_revision()
    op2 = session.append_op("claude_code", "apply_labels", count=3)

    session.apply_label(np.array([0, 1, 2], dtype=np.int64), label_id=7)
    session.accepted.append({"candidate_id": "cand_0000", "event_count": 3})
    session.review.append({"review_id": "rev_0000", "candidate_id": "cand_0001"})
    session.progress = 0.5
    session.save()

    loaded = Session.load(session.session_id)
    assert loaded.summary() == session.summary(), "summary did not round-trip"
    assert int((loaded.labels == 7).sum()) == 3, "labels did not persist"
    assert loaded.op_log == session.op_log, "op_log did not round-trip"
    assert loaded.thresholds == session.thresholds, "thresholds did not round-trip"

    rb = loaded.rollback_to(op1["op_id"])
    assert len(loaded.op_log) == 1, "rollback did not truncate op_log"
    assert rb["ops_removed"] == 1, rb

    print("session_state smoke OK")
    print(json.dumps(loaded.summary(), indent=2))
