"""Join key checks and schema-validated IO."""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from checkable_python.boundaries.schemas import EventRow, ScoreBatch
from checkable_python.decisions.joins import assert_unique_keys
from checkable_python.io.tables import load_event_rows, metric_result_from_counts

FIXTURES = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def test_unique_keys_ok() -> None:
    assert assert_unique_keys(["a", "b", "c"]) is True


def test_unique_keys_detects_dupes() -> None:
    with pytest.raises(ValueError, match="duplicate join keys"):
        assert_unique_keys(["a", "b", "a"])


def test_load_event_rows_fixture() -> None:
    rows = load_event_rows(FIXTURES / "events.csv")
    assert len(rows) == 3
    assert all(isinstance(r, EventRow) for r in rows)
    assert rows[0].converted is True


def test_score_batch_rejects_bad_score() -> None:
    with pytest.raises(ValidationError):
        ScoreBatch(label="model-a", scores=[0.1, 2.0])


def test_metric_result_from_counts() -> None:
    result = metric_result_from_counts(
        name="conversion_rate",
        conversions=1,
        trials=4,
        grain="daily cohort by entity_id",
    )
    assert result.value == 0.25
    assert result.numerator == 1
