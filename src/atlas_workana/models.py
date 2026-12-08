"""Estruturas de dados e validacao de entradas da triagem."""
import math
import re
from dataclasses import dataclass, field
from urllib.parse import urlsplit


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
        if not isinstance(self.title, str) or not self.title.strip() or len(self.title) > 500:
            raise ValueError("Titulo deve ser texto nao vazio com ate 500 caracteres.")
        if not isinstance(self.description, str) or len(self.description) > 20000:
            raise ValueError("Descricao deve ser texto com ate 20000 caracteres.")
        if self.budget is not None:
            if isinstance(self.budget, bool) or not isinstance(self.budget, (int, float)):
                raise ValueError("Orcamento deve ser numerico.")
            if not math.isfinite(self.budget) or self.budget < 0:
                raise ValueError("Orcamento deve ser finito e nao negativo.")
        if not isinstance(self.currency, str) or not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise ValueError("Moeda deve ser um codigo ISO de tres letras maiusculas.")
        if self.deadline_days is not None and (
            isinstance(self.deadline_days, bool)
            or not isinstance(self.deadline_days, int)
            or self.deadline_days <= 0
        ):
            raise ValueError("Prazo deve ser um numero inteiro positivo de dias.")
        if not isinstance(self.required_skills, list) or len(self.required_skills) > 100:
            raise ValueError("Competencias deve ser uma lista com ate 100 itens.")
        if any(not isinstance(skill, str) or not skill.strip() or len(skill) > 100 for skill in self.required_skills):
            raise ValueError("Cada competencia deve ser texto nao vazio com ate 100 caracteres.")
        if self.source_url is not None:
            if not isinstance(self.source_url, str) or len(self.source_url) > 2048:
                raise ValueError("URL de origem deve ser texto com ate 2048 caracteres.")
            parsed = urlsplit(self.source_url)
            if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                raise ValueError("URL de origem deve utilizar HTTP ou HTTPS e conter um host.")


@dataclass
class Assessment:
    score: int
    fit: str
    reasons: list[str]
    cautions: list[str]
    recommendation: str
