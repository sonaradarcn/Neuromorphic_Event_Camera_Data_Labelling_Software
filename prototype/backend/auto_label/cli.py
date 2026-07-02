"""Phase-0 CLI: prove the backend auto-labels WITHOUT Claude Code.

Run from prototype/backend:

    python -m auto_label.cli profile    --dataset stars_0 [--sample N]
    python -m auto_label.cli auto-label --dataset stars_0 [--strategy S] \\
        [--label-id I] [--sample N] [--min-pts M] [--auto-accept F] [--review F]

Both subcommands print COMPACT JSON to stdout. ``auto-label`` prints the run
summary and the export result as two JSON objects (one per line).

Sibling modules are imported lazily inside the handlers so that ``--help`` and
plain import always work even while siblings are still being written.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys


def _jsonable(obj):
    """Best-effort conversion of profiler/return objects into JSON-safe data."""
    import numpy as np

    if obj is None or isinstance(obj, (bool, int, float, str)):
        return obj
    if isinstance(obj, np.generic):
        return obj.item()
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set)):
        return [_jsonable(v) for v in obj]
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return _jsonable(dataclasses.asdict(obj))
    for attr in ("to_dict", "asdict", "as_dict"):
        fn = getattr(obj, attr, None)
        if callable(fn):
            try:
                return _jsonable(fn())
            except Exception:
                pass
    if hasattr(obj, "__dict__"):
        return _jsonable({k: v for k, v in vars(obj).items() if not k.startswith("_")})
    return str(obj)


def _cmd_profile(args) -> int:
    from cache_store import CacheStore
    from auto_label.profiler import profile_dataset

    store = CacheStore()
    prof = profile_dataset(store, args.dataset, args.sample)
    print(json.dumps(_jsonable(prof)))
    return 0


def _cmd_auto_label(args) -> int:
    from cache_store import CacheStore
    from auto_label.pipeline import run_auto_label
    from auto_label.export import export_session
    from auto_label.session_state import Session

    store = CacheStore()

    # Tolerant session creation (strategy may or may not be a create kwarg).
    try:
        session = Session.create(store, args.dataset, strategy=args.strategy)
    except TypeError:
        session = Session.create(store, args.dataset)
        if args.strategy is not None:
            try:
                session.strategy = args.strategy
            except Exception:
                pass

    # CLI threshold overrides land on the session's thresholds dict.
    th = getattr(session, "thresholds", None)
    if not isinstance(th, dict):
        th = {}
        try:
            session.thresholds = th
        except Exception:
            pass
    if args.auto_accept is not None:
        th["auto_accept_threshold"] = args.auto_accept
    if args.review is not None:
        th["review_threshold"] = args.review

    kwargs = {"label_id": args.label_id, "sample": args.sample}
    if args.min_pts is not None:
        kwargs["min_pts"] = args.min_pts
    summary = run_auto_label(store, session, **kwargs)
    export_result = export_session(session)

    print(json.dumps(summary))
    print(json.dumps(export_result))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="auto_label.cli",
        description="Local autonomous auto-annotation backend (Phase-0 CLI).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_prof = sub.add_parser("profile", help="Profile a dataset and print recommendations.")
    p_prof.add_argument("--dataset", required=True, help="Dataset id (e.g. stars_0).")
    p_prof.add_argument("--sample", type=int, default=200_000, help="Sample size for profiling.")
    p_prof.set_defaults(func=_cmd_profile)

    p_auto = sub.add_parser("auto-label", help="Run the full auto-label pipeline + export.")
    p_auto.add_argument("--dataset", required=True, help="Dataset id (e.g. stars_0).")
    p_auto.add_argument("--strategy", default=None, help="Session strategy hint.")
    p_auto.add_argument("--label-id", type=int, default=1, help="Label id to assign on accept.")
    p_auto.add_argument("--sample", type=int, default=200_000, help="Event subsample size.")
    p_auto.add_argument("--min-pts", type=int, default=None, help="Min points per candidate.")
    p_auto.add_argument("--auto-accept", type=float, default=None, help="Auto-accept threshold.")
    p_auto.add_argument("--review", type=float, default=None, help="Review threshold.")
    p_auto.set_defaults(func=_cmd_auto_label)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ImportError as exc:
        # Sibling module not present yet — fail loudly but in compact JSON.
        print(json.dumps({"status": "error", "error": "missing_module", "detail": str(exc)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
