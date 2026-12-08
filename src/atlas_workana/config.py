"""Configuracao via ambiente; segredos nao ficam no repositorio."""
import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    api_key: str | None = field(default=None, repr=False)
    model: str = "gpt-4o-mini"

    @classmethod
    def from_env(cls):
        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        return cls(api_key.strip() if api_key else None, model.strip() or "gpt-4o-mini")
