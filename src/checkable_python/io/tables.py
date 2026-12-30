"""Plumbing: load raw tables, validate at the boundary, hand off to decisions."""

from __future__ import annotations

import csv
from pathlib import Path

from checkable_python.boundaries.schemas import EventRow, MetricResult
from checkable_python.decisions.metrics import conversion_rate


def load_event_rows(path: Path | str) -> list[EventRow]:
    """Load a CSV of events and validate each row as EventRow."""
    file_path = Path(path)
    rows: list[EventRow] = []
    with file_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            # Normalise common CSV bool encodings before Pydantic
            converted_raw = raw.get("converted", "").strip().lower()
            raw = {
                **raw,
                "converted": converted_raw in {"1", "true", "yes", "y"},
                "score": raw.get("score") or None,
            }
            if raw["score"] == "":
                raw["score"] = None
            rows.append(EventRow.model_validate(raw))
    return rows


def metric_result_from_counts(
    *,
    name: str,
    conversions: int,
    trials: int,
    grain: str,
) -> MetricResult:
    """Compute a rate via decision logic and wrap as a validated egress model."""
    value = conversion_rate(conversions, trials)
    return MetricResult(
        name=name,
        value=value,
        numerator=conversions,
        denominator=trials,
        grain=grain,
    )
