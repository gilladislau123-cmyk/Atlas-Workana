"""Configuração via ambiente; segredos não ficam no repositório."""
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    api_key: str | None = None
    model: str = "gpt-4o-mini"

    @classmethod
    def from_env(cls):
        return cls(os.getenv("OPENAI_API_KEY"), os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
