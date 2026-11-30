"""
Structured investigation schema returned by the LLM.
Validated using Pydantic before downstream use.
"""
from typing import Annotated
from pydantic import BaseModel, Field

ShortString = Annotated[str, Field(min_length=1, max_length=100)]
BoundedStringList = Annotated[list[ShortString], Field(max_length=3)]


class AlertAnalysis(BaseModel):
    summary: Annotated[str, Field(min_length=1, max_length=500)]
    evidence: BoundedStringList
    conclusions: BoundedStringList
    first_triage_action: Annotated[str, Field(min_length=1, max_length=300)]
    unknowns: BoundedStringList
    missing_information: BoundedStringList