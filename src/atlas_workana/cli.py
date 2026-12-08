"""CLI mínima para analisar um anúncio em JSON."""
import argparse
import json
from pathlib import Path

from .analyzer import analyze
from .models import Opportunity

MAX_INPUT_BYTES = 1024 * 1024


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


def main():
    parser = argparse.ArgumentParser(prog="atlas")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("analyze", help="Analisa uma oportunidade em JSON")
    cmd.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if args.file.exists() and not args.file.is_file():
            raise ValueError("O caminho deve apontar para um arquivo comum.")
        with args.file.open("rb") as handle:
            raw_bytes = handle.read(MAX_INPUT_BYTES + 1)
        if len(raw_bytes) > MAX_INPUT_BYTES:
            raise ValueError("Arquivo excede o limite de 1 MB.")
        raw = json.loads(
            raw_bytes.decode("utf-8-sig"),
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
        if not isinstance(raw, dict):
            raise ValueError("A raiz do JSON deve ser um objeto.")
        allowed = set(Opportunity.__dataclass_fields__)
        unknown = set(raw) - allowed
        if unknown:
            raise ValueError("Campos desconhecidos: " + ", ".join(sorted(unknown)))
        result = analyze(Opportunity(**raw))
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError, RecursionError) as exc:
        parser.error(_safe(f"Entrada inválida: {exc}"))
    print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
