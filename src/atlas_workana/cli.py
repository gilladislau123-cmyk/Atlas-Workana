"""CLI minima para analisar um anuncio em JSON."""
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


def main():
    parser = argparse.ArgumentParser(prog="atlas")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("analyze", help="Analisa uma oportunidade em JSON")
    cmd.add_argument("file", type=Path)
    args = parser.parse_args()

    try:
        with args.file.open("rb") as handle:
            raw_bytes = handle.read(MAX_INPUT_BYTES + 1)
        if len(raw_bytes) > MAX_INPUT_BYTES:
            raise ValueError("Arquivo excede o limite de 1 MB.")
        raw = json.loads(
            raw_bytes.decode("utf-8"),
            object_pairs_hook=_reject_duplicate_keys,
        )
        if not isinstance(raw, dict):
            raise ValueError("A raiz do JSON deve ser um objeto.")
        allowed = set(Opportunity.__dataclass_fields__)
        unknown = set(raw) - allowed
        if unknown:
            raise ValueError("Campos desconhecidos: " + ", ".join(sorted(unknown)))
        result = analyze(Opportunity(**raw))
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
        parser.error(f"Entrada invalida: {exc}")

    print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
