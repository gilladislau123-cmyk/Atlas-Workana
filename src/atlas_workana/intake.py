"""Converte o texto de um anúncio copiado da Workana numa oportunidade estruturada.

Não há login nem recolha automática: o utilizador copia o anúncio e cola num
arquivo de texto. O resultado é um rascunho que deve ser conferido.
"""
import re

from .text import normalize

MAX_TEXT_CHARS = 25000

_CURRENCY = {"R$": "BRL", "US$": "USD", "USD": "USD", "$": "USD", "€": "EUR", "EUR": "EUR"}


def _to_number(raw: str) -> float | None:
    raw = raw.strip().rstrip(".,")
    if not raw:
        return None
    if "," in raw and "." in raw:
        raw = raw.replace(".", "").replace(",", ".") if raw.rfind(",") > raw.rfind(".") else raw.replace(",", "")
    elif "," in raw:
        whole, _, frac = raw.rpartition(",")
        raw = f"{whole.replace(',', '')}.{frac}" if len(frac) <= 2 else raw.replace(",", "")
    elif raw.count(".") >= 1 and len(raw.rpartition(".")[2]) == 3:
        raw = raw.replace(".", "")
    try:
        return float(raw)
    except ValueError:
        return None


def parse_listing(text: str, source_url: str | None = None) -> dict:
    if len(text) > MAX_TEXT_CHARS:
        raise ValueError(f"Texto do anúncio excede {MAX_TEXT_CHARS} caracteres.")
    text = "".join(c for c in text if c.isprintable() or c in "\n\t")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        raise ValueError("Texto do anúncio vazio.")

    title = lines[0][:500]
    skills: list[str] = []
    body: list[str] = []
    for line in lines[1:]:
        label = normalize(line)
        m = re.match(r"^(?:habilidades|competencias|skills|habilidades necessarias)\s*:?\s*(.*)$", label)
        if m:
            original = line.split(":", 1)[1] if ":" in line else ""
            skills += [s.strip()[:100] for s in re.split(r"[,;|•]", original) if s.strip()]
            continue
        body.append(line)
    description = "\n".join(body)[:20000]

    result: dict = {"title": title, "description": description, "required_skills": skills[:100]}

    # Orçamento: quando há faixa ("R$ 500 - 1.000"), usa o valor máximo, sinalizado na descrição.
    money = re.findall(r"(R\$|US\$|USD|\$|€|EUR)\s*([0-9][0-9.,]*)", text)
    values = [(cur, _to_number(v)) for cur, v in money]
    values = [(cur, v) for cur, v in values if v is not None]
    if values:
        result["currency"] = _CURRENCY[values[0][0]]
        result["budget"] = max(v for _, v in values)
    norm = normalize(text)
    deadline = re.search(r"(\d{1,3})\s*(dias?|semanas?|mes(?:es)?)\b", norm)
    if deadline:
        n, unit = int(deadline.group(1)), deadline.group(2)
        days = n * (7 if unit.startswith("semana") else 30 if unit.startswith("mes") else 1)
        if days > 0:
            result["deadline_days"] = days
    if source_url:
        result["source_url"] = source_url
    return result
