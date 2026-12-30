"""KPI helpers - small decision functions with runtime rules.

Use rules judiciously: only on functions where a wrong answer is expensive.
"""

from __future__ import annotations

from icontract import ensure, require


@require(lambda conversions, trials: trials >= 0)
@require(lambda conversions, trials: conversions >= 0)
@require(lambda conversions, trials: conversions <= trials)
@ensure(lambda result, conversions, trials: 0.0 <= result <= 1.0)
def conversion_rate(conversions: int, trials: int) -> float:
    """Return conversions / trials.

    Grain: one rate for a fixed cohort and time window (caller owns definitions).
    Empty cohort (trials == 0) returns 0.0 rather than raising - callers that
    need “undefined” should check trials first.
    """
    if trials == 0:
        return 0.0
    return conversions / trials
