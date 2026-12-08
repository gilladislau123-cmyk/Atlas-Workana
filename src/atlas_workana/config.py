"""Configuracao via ambiente; segredos nao ficam no repositorio."""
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
                raise ValueError("OPENAI_API_KEY deve ser uma chave nao vazia.")
            if len(self.api_key) > 512 or any(ord(char) < 32 for char in self.api_key):
                raise ValueError("OPENAI_API_KEY possui formato invalido.")
            object.__setattr__(self, "api_key", self.api_key.strip())
        if not isinstance(self.model, str) or not re.fullmatch(r"[A-Za-z0-9._:-]{1,100}", self.model):
            raise ValueError("OPENAI_MODEL possui formato invalido.")

    @classmethod
    def from_env(cls):
        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        return cls(api_key, model.strip() if isinstance(model, str) else model)
