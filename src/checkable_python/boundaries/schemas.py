"""Schemas at the edge - refuse plausible-but-wrong field names from agents."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class EventRow(BaseModel):
    """One ingress event row (e.g. from a CSV extract)."""

    event_id: str = Field(min_length=1)
    entity_id: str = Field(min_length=1)
    occurred_at: datetime
    converted: bool
    score: float | None = None

    @field_validator("score")
    @classmethod
    def score_in_unit_interval(cls, value: float | None) -> float | None:
        if value is None:
            return value
        if not 0.0 <= value <= 1.0:
            raise ValueError("score must be between 0 and 1 inclusive")
        return value


class ScoreBatch(BaseModel):
    """Ingress batch of model scores for combination."""

    label: str = Field(min_length=1)
    scores: list[float] = Field(min_length=1)

    @field_validator("scores")
    @classmethod
    def scores_in_unit_interval(cls, values: list[float]) -> list[float]:
        for value in values:
            if not 0.0 <= value <= 1.0:
                raise ValueError("each score must be between 0 and 1 inclusive")
        return values


class MetricResult(BaseModel):
    """Egress shape for a published metric."""

    name: str
    value: float = Field(ge=0.0, le=1.0)
    numerator: int = Field(ge=0)
    denominator: int = Field(ge=0)
    grain: str = Field(description="e.g. daily cohort by entity_id")
