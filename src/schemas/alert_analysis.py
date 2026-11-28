"""
Structured investigation schema returned by the LLM.
Validated using Pydantic before downstream use.
"""

from pydantic import BaseModel

class AlertAnalysis(BaseModel):
    summary: str
    evidence: list[str]
    conclusions: list[str]
    first_triage_action: str
    unknowns: list[str]
    missing_information: list[str]