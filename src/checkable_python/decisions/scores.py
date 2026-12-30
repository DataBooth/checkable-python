"""Score combination and thresholds."""

from __future__ import annotations

from icontract import ensure, require


def _all_unit_interval(scores: list[float]) -> bool:
    return all(0.0 <= s <= 1.0 for s in scores)


def _mean_within_input_range(result: float, scores: list[float]) -> bool:
    # Allow tiny float error: mean of identical floats can sit just outside min/max.
    lo, hi = min(scores), max(scores)
    eps = 1e-12 * max(1.0, abs(lo), abs(hi))
    return (lo - eps) <= result <= (hi + eps)


@require(lambda scores: len(scores) > 0)
@require(lambda scores: _all_unit_interval(scores))
@ensure(lambda result, scores: _mean_within_input_range(result, scores))
@ensure(lambda result, scores: -1e-12 <= result <= 1.0 + 1e-12)
def mean_score(scores: list[float]) -> float:
    """Arithmetic mean of scores in [0, 1]."""
    return sum(scores) / len(scores)


@require(lambda score, cutoff: 0.0 <= score <= 1.0)
@require(lambda score, cutoff: 0.0 <= cutoff <= 1.0)
def threshold_pass(score: float, cutoff: float) -> bool:
    """True when score meets or exceeds cutoff."""
    return score >= cutoff
