"""Perfil do freelancer: referência de preço, capacidade e experiência confirmada.

Os valores padrão vêm do plano comercial do utilizador. Podem ser substituídos
por um arquivo ``perfil.json`` (fora do controle de versão) com os mesmos campos.
"""
import json
from dataclasses import dataclass, field
from pathlib import Path

MAX_PROFILE_BYTES = 64 * 1024


@dataclass(frozen=True)
class Profile:
    name: str = "Gil"
    hourly_rate: float = 85.0          # referência em BRL por hora
    weekly_hours: float = 6.0          # disponibilidade normal
    max_weekly_hours: float = 12.0     # dobrando o horário nos fins de semana
    monthly_goal: float = 2000.0       # meta de faturamento mensal em BRL
    currency: str = "BRL"
    experience: list[str] = field(default_factory=lambda: [
        "experiência prática em logística e expedição numa fábrica têxtil",
        "controle de estoque e inventário cíclico no dia a dia da operação",
    ])

    def __post_init__(self):
        for name in ("hourly_rate", "weekly_hours", "max_weekly_hours", "monthly_goal"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 < value <= 1e7:
                raise ValueError(f"Perfil: '{name}' deve ser número positivo.")
        if self.max_weekly_hours < self.weekly_hours:
            raise ValueError("Perfil: 'max_weekly_hours' não pode ser menor que 'weekly_hours'.")
        if not isinstance(self.name, str) or not 0 < len(self.name.strip()) <= 100:
            raise ValueError("Perfil: 'name' inválido.")
        if not isinstance(self.experience, list) or len(self.experience) > 30 or any(
            not isinstance(item, str) or not item.strip() or len(item) > 300 for item in self.experience
        ):
            raise ValueError("Perfil: 'experience' deve ser lista de textos curtos.")

    @classmethod
    def load(cls, path: Path | None = None) -> "Profile":
        path = path or Path("perfil.json")
        if not path.is_file():
            return cls()
        raw = path.read_bytes()[: MAX_PROFILE_BYTES + 1]
        if len(raw) > MAX_PROFILE_BYTES:
            raise ValueError("perfil.json excede 64 KB.")
        data = json.loads(raw.decode("utf-8-sig"))
        if not isinstance(data, dict):
            raise ValueError("perfil.json deve conter um objeto.")
        unknown = set(data) - set(cls.__dataclass_fields__)
        if unknown:
            raise ValueError("Campos desconhecidos em perfil.json: " + ", ".join(sorted(unknown)))
        return cls(**data)
