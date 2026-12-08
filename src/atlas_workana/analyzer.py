"""Avaliação determinística e explicável. Não presume competências não confirmadas."""
from .models import Assessment, Opportunity

AREAS = (
    "controle de estoque", "controlo de estoque", "gestão de estoque",
    "gestao de estoque", "inventário cíclico", "inventario ciclico",
    "logística", "logistica", "excel", "planilhas",
    "relatórios operacionais", "relatorios operacionais",
)

def analyze(opportunity: Opportunity) -> Assessment:
    text = f"{opportunity.title} {opportunity.description}".casefold()
    matches = sorted({term for term in AREAS if term in text})
    score = min(100, len(matches) * 20)
    reasons = [f"Correspondência encontrada: {term}." for term in matches]
    cautions = []
    if not matches:
        cautions.append("Nenhuma correspondência clara com as áreas prioritárias foi encontrada.")
    if opportunity.budget is None:
        cautions.append("Orçamento não informado.")
    elif opportunity.budget <= 0:
        cautions.append("Orçamento precisa ser confirmado.")
    if opportunity.deadline_days is None:
        cautions.append("Prazo não informado.")
    elif opportunity.deadline_days <= 0:
        cautions.append("Prazo precisa ser confirmado.")
    if not opportunity.description.strip():
        cautions.append("Descrição vazia; escopo não pode ser avaliado.")
    fit = "Alta" if score >= 60 else "Média" if score >= 20 else "Baixa"
    recommendation = ("Revisar escopo, orçamento e prazo antes de preparar uma proposta."
                      if score >= 20 else "Pedir mais informações ou não priorizar por enquanto.")
    return Assessment(score, fit, reasons, cautions, recommendation)
