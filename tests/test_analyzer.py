from atlas_workana.analyzer import analyze
from atlas_workana.models import Opportunity

def test_stock_and_excel_match():
    result = analyze(Opportunity(title="Controle de estoque em Excel", description="Organizar planilhas", budget=500, deadline_days=7))
    assert result.score > 0
    assert result.fit in {"Alta", "Média", "Baixa"}

def test_missing_data_is_flagged():
    result = analyze(Opportunity(title="Projeto", description=""))
    assert any("Orçamento" in item for item in result.cautions)
    assert any("Prazo" in item for item in result.cautions)
    assert any("Descrição" in item for item in result.cautions)

def test_unrelated_job_has_low_fit():
    result = analyze(Opportunity(title="Ilustração 3D", description="Criar personagem"))
    assert result.score == 0
    assert result.fit == "Baixa"
