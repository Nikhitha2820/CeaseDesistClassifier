"""Structured output schema for Cease & Desist document classification."""

from typing import Literal

from pydantic import BaseModel, Field


class ClassificationResult(BaseModel):
    """Result of classifying a document as Cease, Uncertain, or Irrelevant."""

    label: Literal["Cease", "Uncertain", "Irrelevant"] = Field(
        description="Classification: Cease = valid cease & desist request; "
        "Uncertain = needs manual review; Irrelevant = not a cease request."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1.",
    )
    explanation: str = Field(
        description="Brief explanation for the classification decision.",
    )
