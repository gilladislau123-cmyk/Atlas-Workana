"""Gera rascunhos de proposta; nunca envia conteúdo à plataforma."""
from .models import Assessment, Opportunity
from .profile import Profile
from .analyzer import CURRENCY_SYMBOLS

AREA_APPROACH = {
    "controle de estoque": "organizar o controle de estoque com entradas, saídas e saldo conferível",
    "inventário": "estruturar a rotina de inventário (incluindo contagem cíclica) e o registro de divergências",
    "logística": "mapear o fluxo logístico atual e propor ajustes práticos",
    "excel": "montar a solução em Excel com fórmulas claras e fáceis de manter",
    "planilhas": "padronizar as planilhas, eliminando retrabalho e erros de digitação",
    "relatórios operacionais": "entregar um relatório operacional objetivo, pronto para o dia a dia",
    "indicadores": "definir e calcular os indicadores principais (acuracidade, giro, rupturas)",
    "expedição": "organizar a rotina de expedição e separação de pedidos",
}
PENDING = "[CONFIRMAR]"


def _money(value: float, currency: str) -> str:
    symbol = CURRENCY_SYMBOLS.get(currency)
    if not symbol:
        return PENDING
    formatted = f"{value:,.2f}"
    if currency == "BRL":
        formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{symbol} {formatted}"


def draft_proposal(opp: Opportunity, assessment: Assessment, profile: Profile) -> str:
    if assessment.blocked:
        raise ValueError("Anúncio marcado como suspeito; revise manualmente antes de gerar proposta.")
    approach = [AREA_APPROACH[a] for a in assessment.matched_areas if a in AREA_APPROACH][:4]
    steps = "\n".join(f"{i}. {s[0].upper()}{s[1:]}." for i, s in enumerate(approach, 1)) or \
        f"1. {PENDING} descrever as etapas do trabalho."
    experience = "\n".join(f"- {e[0].upper()}{e[1:]}." for e in profile.experience) or f"- {PENDING} informar experiência relacionada."
    price = _money(assessment.suggested_price, profile.currency) if assessment.suggested_price is not None else PENDING
    hours = f"{opp.estimated_hours:g} h" if opp.estimated_hours is not None else PENDING
    deadline = f"{opp.deadline_days} dias" if opp.deadline_days is not None else PENDING
    questions = [
        "Qual o formato atual dos dados (planilha, sistema, papel)?",
        "Quantos itens/SKUs e quantos locais estão envolvidos?",
        "Quem vai usar o resultado no dia a dia e com que frequência?",
    ]
    if opp.budget is None:
        questions.append("Há um orçamento previsto para o projeto?")
    if opp.deadline_days is None:
        questions.append("Qual o prazo ideal para a entrega?")
    q = "\n".join(f"- {x}" for x in questions[:5])
    caution_block = "\n".join(f"  - {c}" for c in assessment.cautions) or "  - Nenhum."
    parts = ", ".join(f"{k} {v}" for k, v in assessment.breakdown.items())
    return f"""<!-- STATUS: RASCUNHO — revisar antes de enviar manualmente. -->
# Proposta — {opp.title}

## Notas internas (apagar antes de enviar)
- Pontuação: {assessment.score}/100 ({assessment.fit}) — {parts}
- Horas estimadas: {hours} · Preço sugerido: {price} · Prazo: {deadline}
- Pontos de atenção:
{caution_block}
- Revisar todo trecho marcado {PENDING} e confirmar que cada afirmação é verdadeira.

---

Olá! Li com atenção o seu projeto e entendo que o objetivo é {PENDING} resumir, em uma frase, o problema do cliente.

**Como vou trabalhar**
{steps}

**Minha experiência relacionada**
{experience}

**Entregáveis**
- {PENDING} listar os arquivos/materiais que serão entregues.
- Uma rodada de ajustes após a primeira entrega.

**Investimento e prazo**
- Valor: {price}
- Prazo: {deadline}

**Para começar bem, gostaria de confirmar:**
{q}

Fico à disposição para conversar sobre os detalhes.

{profile.name}
"""
