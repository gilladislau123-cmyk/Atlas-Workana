"""Integração opcional com OpenAI; só envia dados quando chamada explicitamente."""
from .config import Settings
from .models import Opportunity

def summarize_with_ai(opportunity: Opportunity, settings: Settings) -> str:
    if not settings.api_key:
        raise RuntimeError("Configure OPENAI_API_KEY para habilitar a integração de IA.")
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError('Instale a dependência com: pip install -e ".[openai]"') from exc
    client = OpenAI(api_key=settings.api_key)
    response = client.chat.completions.create(
        model=settings.model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "Analise em português. Separe fatos, dúvidas e riscos. Não invente qualificações nem assuma compromissos."},
            {"role": "user", "content": f"Título: {opportunity.title}\\nDescrição: {opportunity.description}\\nOrçamento: {opportunity.budget} {opportunity.currency}\\nPrazo em dias: {opportunity.deadline_days}\\nCompetências exigidas: {', '.join(opportunity.required_skills)}"},
        ],
    )
    return response.choices[0].message.content or ""
