"""CLI minima para analisar um anuncio em JSON."""
import argparse
import json
from pathlib import Path
from .analyzer import analyze
from .models import Opportunity


MAX_INPUT_BYTES = 1024 * 1024


def main():
    parser = argparse.ArgumentParser(prog="atlas")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("analyze", help="Analisa uma oportunidade em JSON")
    cmd.add_argument("file", type=Path)
    args = parser.parse_args()

    if args.file.stat().st_size > MAX_INPUT_BYTES:
        parser.error("Arquivo excede o limite de 1 MB.")
    try:
        raw = json.loads(args.file.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("A raiz do JSON deve ser um objeto.")
        allowed = set(Opportunity.__dataclass_fields__)
        unknown = set(raw) - allowed
        if unknown:
            raise ValueError("Campos desconhecidos: " + ", ".join(sorted(unknown)))
        opportunity = Opportunity(**raw)
        result = analyze(opportunity)
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
        parser.error(f"Entrada invalida: {exc}")

    print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
