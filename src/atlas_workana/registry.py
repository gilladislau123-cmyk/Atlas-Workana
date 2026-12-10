"""Histórico local de oportunidades e propostas, com transições de estado controladas.

A transição para "aprovada" exige confirmação explícita; "enviada" só é possível
depois de "aprovada" e apenas regista um envio que o utilizador fez manualmente.
"""
import json
import os
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

MAX_REGISTRY_BYTES = 5 * 1024 * 1024

TRANSITIONS = {
    "analisada": {"rascunho", "descartada"},
    "rascunho": {"aprovada", "descartada"},
    "aprovada": {"enviada", "rascunho", "descartada"},
    "enviada": {"ganha", "perdida"},
    "ganha": {"concluida"},
    "perdida": set(),
    "descartada": {"analisada"},
    "concluida": set(),
}
NEEDS_CONFIRMATION = {"aprovada"}


@dataclass
class Record:
    id: int
    title: str
    score: int
    fit: str
    status: str = "analisada"
    budget: float | None = None
    currency: str = "BRL"
    source_url: str | None = None
    proposal_file: str | None = None
    value_won: float | None = None
    history: list[dict] = field(default_factory=list)


class Registry:
    def __init__(self, path: Path):
        self.path = path
        self.records: list[Record] = []
        if path.is_file():
            raw = path.read_bytes()[: MAX_REGISTRY_BYTES + 1]
            if len(raw) > MAX_REGISTRY_BYTES:
                raise ValueError("Registro excede 5 MB.")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, list):
                raise ValueError("Registro corrompido: esperado uma lista.")
            self.records = [Record(**item) for item in data]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=self.path.parent, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump([asdict(r) for r in self.records], handle, ensure_ascii=False, indent=2)
            os.replace(tmp, self.path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise

    def get(self, record_id: int) -> Record:
        for record in self.records:
            if record.id == record_id:
                return record
        raise ValueError(f"Oportunidade #{record_id} não encontrada.")

    def add(self, **kwargs) -> Record:
        new_id = max((r.id for r in self.records), default=0) + 1
        record = Record(id=new_id, **kwargs)
        record.history.append({"data": date.today().isoformat(), "status": record.status})
        self.records.append(record)
        return record

    def move(self, record_id: int, status: str, *, confirmed: bool = False,
             value_won: float | None = None) -> Record:
        record = self.get(record_id)
        if status not in TRANSITIONS:
            raise ValueError(f"Estado desconhecido: {status}. Válidos: {', '.join(TRANSITIONS)}.")
        if status not in TRANSITIONS[record.status]:
            allowed = ", ".join(sorted(TRANSITIONS[record.status])) or "nenhum"
            raise ValueError(f"Não é possível passar de '{record.status}' para '{status}'. Permitidos: {allowed}.")
        if status in NEEDS_CONFIRMATION and not confirmed:
            raise PermissionError("Aprovação exige confirmação explícita do utilizador.")
        if status == "ganha":
            if value_won is None or isinstance(value_won, bool) or not 0 < value_won <= 1e12:
                raise ValueError("Informe o valor fechado (--valor) ao marcar como ganha.")
            record.value_won = float(value_won)
        record.status = status
        record.history.append({"data": date.today().isoformat(), "status": status})
        return record

    def report(self, monthly_goal: float) -> dict:
        counts: dict[str, int] = {}
        for r in self.records:
            counts[r.status] = counts.get(r.status, 0) + 1
        sent = sum(1 for r in self.records if r.status in {"enviada", "ganha", "perdida", "concluida"})
        won = [r for r in self.records if r.status in {"ganha", "concluida"}]
        month = date.today().isoformat()[:7]
        won_this_month = sum(
            r.value_won or 0 for r in won
            if any(h["status"] == "ganha" and h["data"].startswith(month) for h in r.history)
        )
        return {
            "total": len(self.records),
            "por_estado": counts,
            "propostas_enviadas": sent,
            "contratos_ganhos": len(won),
            "taxa_conversao": round(len(won) / sent, 2) if sent else None,
            f"fechado_em_{month}": round(won_this_month, 2),
            "meta_mensal": monthly_goal,
            "falta_para_meta": round(max(0.0, monthly_goal - won_this_month), 2),
        }
