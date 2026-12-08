"""Avaliação determinística e explicável."""
import re

from .llm import contains_suspicious_instructions
from .models import Assessment, Opportunity
from .text import normalize

AREAS = {
    "controle de estoque": r"(?:controle|controlo|gestao) (?:de )?(?:estoque|stock)",
    "inventário": r"inventarios?",
    "logística": r"logistic[ao]s?",
    "excel": r"excel",
    "planilhas": r"planilhas?|folhas? de calculo",
    "relatórios operacionais": r"relatorios? operaciona(?:l|is)",
}


def analyze(opportunity: Opportunity) -> Assessment:
    text = normalize(" | ".join(
        (opportunity.title, opportunity.description, *opportunity.required_skills)
    ))
    matches = [
        area for area, pattern in AREAS.items()
        if re.search(rf"\b(?:{pattern})\b", text)
    ]
    score = min(100, len(matches) * 20)
    reasons = [f"Correspondência encontrada: {area}." for area in matches]
    cautions = []
    if not matches:
        cautions.append("Nenhuma correspondência clara com as áreas prioritárias foi encontrada.")
    if opportunity.budget is None:
        cautions.append("Orçamento não informado.")
    elif opportunity.budget <= 0:
        cautions.append("Orçamento precisa ser confirmado.")
    if opportunity.deadline_days is None:
        cautions.append("Prazo não informado.")
    if not opportunity.description.strip():
        cautions.append("Descrição vazia; escopo não pode ser avaliado.")
    fit = "Alta" if score >= 60 else "Média" if score >= 20 else "Baixa"
    recommendation = (
        "Revisar escopo, orçamento e prazo antes de preparar uma proposta."
        if score >= 20 else "Pedir mais informações ou não priorizar por enquanto."
    )
    if contains_suspicious_instructions(opportunity):
        cautions.insert(0, "ALERTA DE SEGURANÇA: o anúncio parece conter instruções maliciosas.")
        recommendation = "Revisar manualmente; não preparar proposta antes dessa revisão."
    return Assessment(score, fit, reasons, cautions, recommendation)
