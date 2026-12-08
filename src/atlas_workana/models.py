"""Estruturas de dados da triagem."""
from dataclasses import dataclass, field

@dataclass
class Opportunity:
    title: str
    description: str
    budget: float | None = None
    currency: str = "BRL"
    deadline_days: int | None = None
    required_skills: list[str] = field(default_factory=list)
    source_url: str | None = None

@dataclass
class Assessment:
    score: int
    fit: str
    reasons: list[str]
    cautions: list[str]
    recommendation: str
