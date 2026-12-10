"""CLI do Atlas-Workana.

Fluxo: importar (texto do anúncio) → analyze → proposta → aprovar → estado enviada
→ estado ganha/perdida → relatorio. Nada é enviado à Workana pelo Atlas.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from .analyzer import analyze
from .intake import parse_listing
from .models import Opportunity
from .profile import Profile
from .proposal import draft_proposal
from .registry import Registry
from .text import normalize

MAX_INPUT_BYTES = 1024 * 1024
REGISTRY_PATH = Path("oportunidades/registro.json")
PROPOSALS_DIR = Path("propostas")
APPROVAL_WORD = "APROVO"


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Chave JSON duplicada: {key}")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError(f"Valor não permitido no JSON: {value}")


def _safe(text):
    """Impede que o conteúdo do arquivo injete comandos no terminal."""
    return "".join(c if c.isprintable() else "?" for c in text)[:300]


def _read_limited(path: Path) -> bytes:
    if path.exists() and not path.is_file():
        raise ValueError("O caminho deve apontar para um arquivo comum.")
    with path.open("rb") as handle:
        raw = handle.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError("Arquivo excede o limite de 1 MB.")
    return raw


def load_opportunity(path: Path, hours: float | None = None) -> Opportunity:
    raw = json.loads(
        _read_limited(path).decode("utf-8-sig"),
        object_pairs_hook=_reject_duplicate_keys,
        parse_constant=_reject_constant,
    )
    if not isinstance(raw, dict):
        raise ValueError("A raiz do JSON deve ser um objeto.")
    unknown = set(raw) - set(Opportunity.__dataclass_fields__)
    if unknown:
        raise ValueError("Campos desconhecidos: " + ", ".join(sorted(unknown)))
    if hours is not None:
        raw["estimated_hours"] = hours
    return Opportunity(**raw)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", normalize(text)).strip("-")[:60] or "proposta"


def _print(data) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="atlas", description="Assistente de triagem freelance (Workana).")
    parser.add_argument("--perfil", type=Path, default=None, help="perfil.json (padrão: ./perfil.json)")
    parser.add_argument("--registro", type=Path, default=REGISTRY_PATH)
    sub = parser.add_subparsers(dest="command", required=True)

    imp = sub.add_parser("importar", help="Converte o texto colado de um anúncio em JSON")
    imp.add_argument("file", type=Path)
    imp.add_argument("--url", default=None, help="Link do anúncio na Workana")
    imp.add_argument("-o", "--saida", type=Path, default=None)

    an = sub.add_parser("analyze", aliases=["analisar"], help="Analisa uma oportunidade em JSON")
    an.add_argument("file", type=Path)
    an.add_argument("--horas", type=float, default=None, help="Horas estimadas de trabalho")
    an.add_argument("--registrar", action="store_true", help="Guarda no histórico")

    pr = sub.add_parser("proposta", help="Gera rascunho de proposta (não envia)")
    pr.add_argument("file", type=Path)
    pr.add_argument("--horas", type=float, default=None)
    pr.add_argument("--id", type=int, default=None, help="Oportunidade já registrada")

    ap = sub.add_parser("aprovar", help="Aprova uma proposta (pede confirmação digitada)")
    ap.add_argument("id", type=int)

    st = sub.add_parser("estado", help="Atualiza o estado: enviada, ganha, perdida, descartada, concluida")
    st.add_argument("id", type=int)
    st.add_argument("status")
    st.add_argument("--valor", type=float, default=None, help="Valor fechado (para 'ganha')")

    sub.add_parser("listar", help="Lista oportunidades do histórico")
    sub.add_parser("relatorio", help="Indicadores e progresso da meta mensal")
    return parser


def _register(registry: Registry, opp: Opportunity, result) -> int:
    record = registry.add(
        title=opp.title, score=result.score, fit=result.fit, budget=opp.budget,
        currency=opp.currency, source_url=opp.source_url,
    )
    return record.id


def run(args) -> None:
    profile = Profile.load(args.perfil)

    if args.command == "importar":
        text = _read_limited(args.file).decode("utf-8-sig")
        data = parse_listing(text, args.url)
        Opportunity(**data)  # valida antes de gravar
        if args.saida:
            args.saida.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Rascunho salvo em {args.saida}. Confira título, orçamento e prazo antes de analisar.")
        else:
            _print(data)
        return

    registry = Registry(args.registro)

    if args.command in {"analyze", "analisar"}:
        opp = load_opportunity(args.file, args.horas)
        result = analyze(opp, profile)
        out = dict(result.__dict__)
        if args.registrar:
            out["id"] = _register(registry, opp, result)
            registry.save()
        _print(out)

    elif args.command == "proposta":
        opp = load_opportunity(args.file, args.horas)
        result = analyze(opp, profile)
        text = draft_proposal(opp, result, profile)
        record_id = args.id if args.id is not None else _register(registry, opp, result)
        record = registry.move(record_id, "rascunho")
        PROPOSALS_DIR.mkdir(exist_ok=True)
        target = PROPOSALS_DIR / f"{record_id:03d}-{_slug(opp.title)}.md"
        target.write_text(text, encoding="utf-8")
        record.proposal_file = str(target)
        registry.save()
        print(f"Rascunho #{record_id} salvo em {target} (pontuação {result.score}, {result.fit}).")
        print("Revise os trechos [CONFIRMAR]. Para aprovar: atlas aprovar", record_id)

    elif args.command == "aprovar":
        record = registry.get(args.id)
        print(f"Proposta #{record.id}: {_safe(record.title)}")
        print(f"Arquivo: {record.proposal_file}")
        print("Aprovar autoriza VOCÊ a enviar esta proposta manualmente na Workana.")
        if not sys.stdin.isatty():
            raise PermissionError("Aprovação só pode ser feita num terminal interativo.")
        answer = input(f"Digite {APPROVAL_WORD} para confirmar: ").strip()
        registry.move(args.id, "aprovada", confirmed=answer == APPROVAL_WORD)
        registry.save()
        print(f"Proposta #{args.id} aprovada. Depois de enviar na Workana: atlas estado {args.id} enviada")

    elif args.command == "estado":
        record = registry.move(args.id, args.status, value_won=args.valor)
        registry.save()
        print(f"#{record.id} agora está '{record.status}'.")

    elif args.command == "listar":
        if not registry.records:
            print("Histórico vazio.")
        for r in registry.records:
            print(f"#{r.id:03d}  {r.status:<10}  {r.score:>3} {r.fit:<5}  {_safe(r.title)[:70]}")

    elif args.command == "relatorio":
        _print(registry.report(profile.monthly_goal))


def main():
    parser = _build_parser()
    args = parser.parse_args()
    try:
        run(args)
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError,
            RecursionError, PermissionError) as exc:
        parser.error(_safe(f"Entrada inválida: {exc}"))


if __name__ == "__main__":
    main()
