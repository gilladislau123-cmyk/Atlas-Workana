"""CLI mínima para analisar um anúncio em JSON."""
import argparse
import json
from pathlib import Path
from .analyzer import analyze
from .models import Opportunity

def main():
    parser = argparse.ArgumentParser(prog="atlas")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("analyze", help="Analisa uma oportunidade em JSON")
    cmd.add_argument("file", type=Path)
    args = parser.parse_args()
    raw = json.loads(args.file.read_text(encoding="utf-8"))
    result = analyze(Opportunity(**raw))
    print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
