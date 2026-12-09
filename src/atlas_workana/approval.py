"""Trava de aprovação humana: nenhuma ação externa roda sem confirmação específica.

Só protege ações que passam por ``run_with_approval``. Toda função futura que envie,
aceite, entregue ou pague deve ser chamada por aqui.
"""
import hashlib
import json
import sys
from collections.abc import Callable
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import TypeVar

T = TypeVar("T")


class ApprovalDenied(RuntimeError):
    """A ação não foi aprovada e não pode ser executada."""


@dataclass(frozen=True)
class ActionRequest:
    action: str
    destination: str
    content: str
    consequences: str

    def __post_init__(self):
        for name, value in asdict(self).items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Campo obrigatório para aprovação: {name}.")

    @property
    def digest(self) -> str:
        data = json.dumps(asdict(self), sort_keys=True, ensure_ascii=True)
        return hashlib.sha256(data.encode("ascii")).hexdigest()


def _visible(text: str) -> str:
    """Mostra caracteres de controle como "?" para não esconder conteúdo no terminal."""
    return "".join(c if c.isprintable() or c == "\n" else "?" for c in text)


def _record(log_path: Path, request: ActionRequest, event: str) -> None:
    entry = {
        "data": datetime.now(timezone.utc).isoformat(),
        "acao": request.action,
        "destino": request.destination,
        "digest": request.digest,
        "evento": event,
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")


def run_with_approval(
    request: ActionRequest,
    execute: Callable[[ActionRequest], T],
    *,
    log_path: Path = Path("relatorios/aprovacoes.jsonl"),
    ask: Callable[[str], str] = input,
    interactive: Callable[[], bool] = lambda: sys.stdin.isatty(),
) -> T:
    """Mostra a ação, pede o código dela e só então executa, uma única vez.

    Bloqueia por padrão: sem terminal interativo, sem resposta, com resposta diferente
    ou sem conseguir registrar a decisão, nada é executado.
    """
    code = f"APROVAR {request.digest[:8]}"
    approved = False
    if interactive():
        prompt = (
            f"\nAção: {_visible(request.action)}\n"
            f"Destino: {_visible(request.destination)}\n"
            f"Conteúdo:\n{_visible(request.content)}\n"
            f"Consequências: {_visible(request.consequences)}\n\n"
            f"Para autorizar, digite exatamente: {code}\n> "
        )
        try:
            approved = ask(prompt).strip() == code
        except (EOFError, KeyboardInterrupt):
            approved = False
    _record(log_path, request, "aprovada" if approved else "negada")
    if not approved:
        raise ApprovalDenied("Ação não autorizada; nada foi executado.")
    try:
        result = execute(request)
    except BaseException:
        _record(log_path, request, "falhou")
        raise
    _record(log_path, request, "executada")
    return result
