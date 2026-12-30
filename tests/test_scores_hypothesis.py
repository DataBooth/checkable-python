"""Property tests that attack the same rules as mean_score runtime checks."""

from __future__ import annotations

import pytest
from hypothesis import given
from hypothesis import strategies as st
from icontract.errors import ViolationError

from checkable_python.decisions.scores import mean_score, threshold_pass

unit = st.floats(min_value=0.0, max_value=1.0, allow_nan=False, allow_infinity=False)


@given(scores=st.lists(unit, min_size=1, max_size=50))
def test_mean_score_stays_in_bounds(scores: list[float]) -> None:
    result = mean_score(scores)
    lo, hi = min(scores), max(scores)
    eps = 1e-12 * max(1.0, abs(lo), abs(hi))
    assert (lo - eps) <= result <= (hi + eps)
    assert -1e-12 <= result <= 1.0 + 1e-12


@given(score=unit, cutoff=unit)
def test_threshold_pass_matches_comparison(score: float, cutoff: float) -> None:
    assert threshold_pass(score, cutoff) is (score >= cutoff)


def test_mean_score_rejects_empty() -> None:
    with pytest.raises(ViolationError):
        mean_score([])


def test_mean_score_rejects_out_of_range() -> None:
    with pytest.raises(ViolationError):
        mean_score([0.1, 1.5])
