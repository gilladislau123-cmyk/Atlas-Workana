"""Estruturas de dados da triagem."""
import math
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

    def __post_init__(self):
        if not isinstance(self.title, str) or len(self.title) > 500:
            raise ValueError("Titulo deve ser texto com ate 500 caracteres.")
        if not isinstance(self.description, str) or len(self.description) > 20000:
            raise ValueError("Descricao deve ser texto com ate 20000 caracteres.")
        if self.budget is not None:
            if isinstance(self.budget, bool) or not isinstance(self.budget, (int, float)):
                raise ValueError("Orcamento deve ser numerico.")
            if not math.isfinite(self.budget):
                raise ValueError("Orcamento deve ser um numero finito.")
        if not isinstance(self.currency, str) or len(self.currency) != 3 or not self.currency.isalpha():
            raise ValueError("Moeda deve ser um codigo de tres letras.")
        if self.deadline_days is not None and (
            isinstance(self.deadline_days, bool) or not isinstance(self.deadline_days, int)
        ):
            raise ValueError("Prazo deve ser um numero inteiro de dias.")
        if not isinstance(self.required_skills, list) or len(self.required_skills) > 100:
            raise ValueError("Competencias deve ser uma lista com ate 100 itens.")
        if any(not isinstance(skill, str) or len(skill) > 100 for skill in self.required_skills):
            raise ValueError("Cada competencia deve ser texto com ate 100 caracteres.")
        if self.source_url is not None and (
            not isinstance(self.source_url, str) or len(self.source_url) > 2048
        ):
            raise ValueError("URL de origem deve ser texto com ate 2048 caracteres.")


@dataclass
class Assessment:
    score: int
    fit: str
    reasons: list[str]
    cautions: list[str]
    recommendation: str
