"""Unit tests for conversion_rate."""

from __future__ import annotations

import pytest
from icontract.errors import ViolationError

from checkable_python.decisions.metrics import conversion_rate


def test_conversion_rate_basic() -> None:
    assert conversion_rate(1, 4) == 0.25


def test_conversion_rate_empty_cohort() -> None:
    assert conversion_rate(0, 0) == 0.0


def test_conversion_rate_rejects_negative_trials() -> None:
    with pytest.raises(ViolationError):
        conversion_rate(0, -1)


def test_conversion_rate_rejects_conversions_gt_trials() -> None:
    with pytest.raises(ViolationError):
        conversion_rate(5, 3)
