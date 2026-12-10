"""Avaliação determinística e explicável.

Pontuação de 0 a 100:
  - Aderência às áreas confirmadas ..... até 40 (10 por área encontrada)
  - Valor por hora vs. referência ...... até 30
  - Prazo vs. capacidade semanal ....... até 20
  - Clareza do escopo .................. até 10
Sem nenhuma aderência a pontuação total é 0: o trabalho está fora do perfil.
"""
import re

from .llm import contains_suspicious_instructions
from .models import Assessment, Opportunity
from .profile import Profile
from .text import normalize

AREAS = {
    "controle de estoque": r"(?:controle|controlo|gestao) (?:de )?(?:estoque|stock)",
    "inventário": r"inventarios?",
    "logística": r"logistic[ao]s?",
    "excel": r"excel",
    "planilhas": r"planilhas?|folhas? de calculo",
    "relatórios operacionais": r"relatorios? operaciona(?:l|is)",
    "indicadores": r"indicadores|kpis?",
    "expedição": r"expedicao|separacao de pedidos|armazem|almoxarifado",
}

DELIVERABLE_HINTS = r"\b(?:entregave(?:l|is)|entregar|entrega|modelo|dashboard|relatorio|planilha|manual|procedimento)\b"

FIT_HIGH, FIT_MEDIUM = 70, 45


def matched_areas(opportunity: Opportunity) -> list[str]:
    text = normalize(" | ".join(
        (opportunity.title, opportunity.description, *opportunity.required_skills)
    ))
    return [area for area, pattern in AREAS.items() if re.search(rf"\b(?:{pattern})\b", text)]


def _value_points(opp: Opportunity, profile: Profile, reasons, cautions) -> int:
    if opp.budget is None:
        cautions.append("Orçamento não informado.")
        return 10
    if opp.budget <= 0:
        cautions.append("Orçamento precisa ser confirmado.")
        return 5
    if opp.currency != profile.currency:
        cautions.append(f"Orçamento em {opp.currency}; converta para {profile.currency} antes de comparar.")
        return 15
    if opp.estimated_hours is None:
        cautions.append("Horas estimadas não informadas; valor por hora não pode ser calculado.")
        return 15
    rate = opp.budget / opp.estimated_hours
    ratio = rate / profile.hourly_rate
    text = f"Valor por hora estimado: R$ {rate:.2f} (referência R$ {profile.hourly_rate:.2f})."
    if ratio >= 1:
        reasons.append(text)
        return 30
    cautions.append(text)
    if ratio >= 0.75:
        return 20
    if ratio >= 0.5:
        return 10
    cautions.append("Orçamento muito abaixo da referência; negociar escopo ou não priorizar.")
    return 0


def _deadline_points(opp: Opportunity, profile: Profile, reasons, cautions) -> int:
    if opp.deadline_days is None:
        cautions.append("Prazo não informado.")
        return 8
    if opp.estimated_hours is None:
        return 10
    weeks = opp.deadline_days / 7
    normal, maximum = weeks * profile.weekly_hours, weeks * profile.max_weekly_hours
    if opp.estimated_hours <= normal:
        reasons.append(f"Cabe na disponibilidade normal (~{normal:.0f} h até o prazo).")
        return 20
    if opp.estimated_hours <= maximum:
        cautions.append(f"Só cabe usando horas extra no fim de semana (~{maximum:.0f} h até o prazo).")
        return 12
    cautions.append(
        f"Prazo inviável: {opp.estimated_hours:g} h estimadas para ~{maximum:.0f} h disponíveis."
    )
    return 0


def _clarity_points(opp: Opportunity, cautions) -> int:
    points = 0
    if len(opp.description.strip()) >= 200:
        points += 5
    if re.search(DELIVERABLE_HINTS, normalize(opp.description)):
        points += 5
    if not opp.description.strip():
        cautions.append("Descrição vazia; escopo não pode ser avaliado.")
    elif points < 10:
        cautions.append("Escopo pouco detalhado; confirmar entregáveis com o cliente.")
    return points


def suggested_price(opp: Opportunity, profile: Profile) -> float | None:
    if opp.estimated_hours is None:
        return None
    return round(opp.estimated_hours * profile.hourly_rate, 2)


def analyze(opportunity: Opportunity, profile: Profile | None = None) -> Assessment:
    profile = profile or Profile()
    areas = matched_areas(opportunity)
    reasons = [f"Correspondência encontrada: {area}." for area in areas]
    cautions: list[str] = []

    breakdown = {
        "aderencia": min(40, len(areas) * 10),
        "valor_hora": _value_points(opportunity, profile, reasons, cautions),
        "prazo": _deadline_points(opportunity, profile, reasons, cautions),
        "clareza": _clarity_points(opportunity, cautions),
    }
    if areas:
        score = sum(breakdown.values())
    else:
        score = 0
        cautions.insert(0, "Nenhuma correspondência clara com as áreas prioritárias foi encontrada.")

    fit = "Alta" if score >= FIT_HIGH else "Média" if score >= FIT_MEDIUM else "Baixa"
    if fit == "Alta":
        recommendation = "Preparar proposta (atlas proposta) e revisar antes de aprovar."
    elif fit == "Média":
        recommendation = "Esclarecer os pontos de atenção com o cliente antes de preparar proposta."
    else:
        recommendation = "Não priorizar por enquanto, ou pedir mais informações."

    blocked = contains_suspicious_instructions(opportunity)
    if blocked:
        cautions.insert(0, "ALERTA DE SEGURANÇA: o anúncio parece conter instruções maliciosas.")
        recommendation = "Revisar manualmente; não preparar proposta antes dessa revisão."
    return Assessment(
        score, fit, reasons, cautions, recommendation,
        breakdown=breakdown, matched_areas=areas,
        suggested_price=suggested_price(opportunity, profile), blocked=blocked,
    )
