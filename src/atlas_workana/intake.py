"""Converte texto fornecido manualmente em oportunidade estruturada; não coleta dados."""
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
    if not isinstance(text, str) or len(text) > MAX_TEXT_CHARS:
        raise ValueError(f"Texto do anúncio deve ser texto com até {MAX_TEXT_CHARS} caracteres.")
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

    # Não mistura moedas: com moedas diferentes, deixa o orçamento para conferência manual.
    money = re.findall(r"(R\$|US\$|USD|\$|€|EUR)\s*([0-9][0-9.,]*)", text)
    values = [(_CURRENCY[cur], _to_number(value)) for cur, value in money]
    values = [(currency, value) for currency, value in values if value is not None]
    currencies = {currency for currency, _ in values}
    if len(currencies) == 1 and values:
        result["currency"] = next(iter(currencies))
        result["budget"] = max(value for _, value in values)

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
