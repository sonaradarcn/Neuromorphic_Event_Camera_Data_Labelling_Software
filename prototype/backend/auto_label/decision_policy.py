"""Decision policy for the auto-annotation backend.

Maps a candidate's confidence + score dict to a discrete decision
({"auto_accept","review","reject"}) plus a short snake_case reason.

This module is pure (no I/O, no heavy compute) so it can be reused by both the
scoring pipeline and the MCP wrapper without side effects.
"""

from __future__ import annotations

# Authoritative default thresholds. Callers may override per-run by passing a
# (possibly partial) thresholds dict to ``decide`` — missing keys fall back to
# these defaults.
DEFAULT_THRESHOLDS = {
    "auto_accept_threshold": 0.85,
    "review_threshold": 0.55,
    "max_neighbor_risk": 0.40,
    "max_fragmentation_score": 0.35,
}

# Hard safety floor (rule 3): a candidate can NEVER auto-accept below this
# confidence, regardless of a caller-supplied auto_accept_threshold. This makes
# the confidence gate enforced in code, not merely trusted to the caller.
AUTO_ACCEPT_FLOOR = 0.60

# Strategy presets (doc §18): the orchestrator picks one to trade precision for
# recall. high_precision is conservative (busy scenes -> review); high_recall
# accepts more, tolerating more neighbour overlap.
STRATEGY_THRESHOLDS = {
    "high_precision": {"auto_accept_threshold": 0.85, "review_threshold": 0.55,
                       "max_neighbor_risk": 0.40, "max_fragmentation_score": 0.35},
    "balanced":       {"auto_accept_threshold": 0.75, "review_threshold": 0.50,
                       "max_neighbor_risk": 0.55, "max_fragmentation_score": 0.45},
    "high_recall":    {"auto_accept_threshold": 0.65, "review_threshold": 0.42,
                       "max_neighbor_risk": 0.70, "max_fragmentation_score": 0.55},
}


def thresholds_for_strategy(strategy: str | None) -> dict:
    """Return the threshold preset for a strategy name (defaults if unknown)."""
    return dict(STRATEGY_THRESHOLDS.get(strategy or "", DEFAULT_THRESHOLDS))


def decide(
    confidence: float,
    scores: dict,
    thresholds: dict | None = None,
) -> tuple[str, str]:
    """Return ``(decision, reason)`` for a scored candidate.

    Parameters
    ----------
    confidence : float
        Overall confidence in ``[0, 1]``.
    scores : dict
        Score dict; may contain ``"neighbor_risk"`` and
        ``"fragmentation_score"`` (both in ``[0, 1]``, higher = worse).
        Missing factors are treated as 0.0 (no risk).
    thresholds : dict | None
        Optional override of :data:`DEFAULT_THRESHOLDS`. Partial dicts are
        merged onto the defaults.

    Logic
    -----
    1. If a risk factor exceeds its cap (neighbor_risk or fragmentation_score)
       the candidate normally needs human ``review`` (reason names the failing
       factor) -- UNLESS confidence is very low (< review_threshold), in which
       case it is a ``reject`` ("low_confidence").
    2. Otherwise, ``confidence >= auto_accept_threshold`` -> ``auto_accept``.
    3. Otherwise, ``confidence >= review_threshold`` -> ``review``
       ("medium_confidence").
    4. Otherwise -> ``reject`` ("low_confidence").
    """
    t = dict(DEFAULT_THRESHOLDS)
    if thresholds:
        t.update(thresholds)

    scores = scores or {}
    neighbor_risk = float(scores.get("neighbor_risk", 0.0))
    fragmentation = float(scores.get("fragmentation_score", 0.0))

    auto_accept_threshold = float(t["auto_accept_threshold"])
    review_threshold = float(t["review_threshold"])
    max_neighbor_risk = float(t["max_neighbor_risk"])
    max_fragmentation = float(t["max_fragmentation_score"])

    # Enforce the hard floor + sane ordering so callers can't bypass the gate.
    auto_accept_threshold = max(auto_accept_threshold, AUTO_ACCEPT_FLOOR)
    review_threshold = min(review_threshold, auto_accept_threshold)

    confidence = float(confidence)

    # 1. Risk factors trip a review (or reject if confidence is hopeless).
    risk_reason = None
    if neighbor_risk > max_neighbor_risk:
        risk_reason = "neighbor_risk"
    elif fragmentation > max_fragmentation:
        risk_reason = "fragmentation_score"

    if risk_reason is not None:
        if confidence < review_threshold:
            return "reject", "low_confidence"
        return "review", risk_reason

    # 2-4. Pure confidence banding.
    if confidence >= auto_accept_threshold:
        return "auto_accept", "high_confidence"
    if confidence >= review_threshold:
        return "review", "medium_confidence"
    return "reject", "low_confidence"


if __name__ == "__main__":
    # Synthetic smoke test exercising every branch.
    cases = [
        # (confidence, scores, expected_decision, expected_reason)
        (0.95, {}, "auto_accept", "high_confidence"),
        (0.70, {}, "review", "medium_confidence"),
        (0.30, {}, "reject", "low_confidence"),
        (0.95, {"neighbor_risk": 0.50}, "review", "neighbor_risk"),
        (0.95, {"fragmentation_score": 0.50}, "review", "fragmentation_score"),
        (0.40, {"neighbor_risk": 0.50}, "reject", "low_confidence"),
        (0.60, {"neighbor_risk": 0.50, "fragmentation_score": 0.10}, "review", "neighbor_risk"),
        (0.85, {}, "auto_accept", "high_confidence"),   # boundary inclusive
        (0.55, {}, "review", "medium_confidence"),      # boundary inclusive
    ]
    for conf, sc, exp_dec, exp_reason in cases:
        dec, reason = decide(conf, sc)
        assert dec == exp_dec, f"conf={conf} scores={sc}: decision {dec!r} != {exp_dec!r}"
        assert reason == exp_reason, f"conf={conf} scores={sc}: reason {reason!r} != {exp_reason!r}"

    # Custom thresholds (partial merge).
    dec, reason = decide(0.60, {}, {"auto_accept_threshold": 0.5})
    assert dec == "auto_accept", dec

    print("decision_policy smoke OK")
    print("DEFAULT_THRESHOLDS:", DEFAULT_THRESHOLDS)
