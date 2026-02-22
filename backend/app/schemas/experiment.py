from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class EvaluationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    response_id: UUID
    metric_name: str
    score: float
    notes: str | None = None
    created_at: datetime


class ResponseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    prompt_id: UUID
    model_name: str
    content: str
    created_at: datetime
    evaluations: list[EvaluationRead] = Field(default_factory=list)


class PromptCreate(BaseModel):
    experiment_id: UUID
    content: str = Field(min_length=1)


class PromptRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    experiment_id: UUID
    content: str
    created_at: datetime
    responses: list[ResponseRead] = Field(default_factory=list)


class ExperimentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = None


class ExperimentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None = None
    created_at: datetime
    prompts: list[PromptRead] = Field(default_factory=list)
