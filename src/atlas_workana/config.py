"""Configuração via ambiente; segredos não ficam no repositório."""
import os
import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    api_key: str | None = field(default=None, repr=False)
    model: str = "gpt-4o-mini"

    def __post_init__(self):
        if self.api_key is not None:
            if not isinstance(self.api_key, str) or not self.api_key.strip():
                raise ValueError("OPENAI_API_KEY deve ser uma chave não vazia.")
            key = self.api_key.strip()
            if len(key) > 512 or not re.fullmatch(r"[!-~]+", key):
                raise ValueError("OPENAI_API_KEY possui formato inválido.")
            object.__setattr__(self, "api_key", key)
        if not isinstance(self.model, str) or not re.fullmatch(r"[A-Za-z0-9._:-]{1,100}", self.model):
            raise ValueError("OPENAI_MODEL possui formato inválido.")

    @classmethod
    def from_env(cls):
        # Variável vazia (como no .env.example) equivale a não configurada.
        api_key = os.getenv("OPENAI_API_KEY", "").strip() or None
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        return cls(api_key, model.strip() if isinstance(model, str) else model)
