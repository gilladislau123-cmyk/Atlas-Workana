# Atlas-Workana

Assistente operacional para apoiar a procura, análise, candidatura e execução de trabalhos freelance na Workana.

## Objetivo

Organizar um fluxo de trabalho consistente que ajude a identificar oportunidades adequadas ao perfil profissional do utilizador, preparar propostas de qualidade e acompanhar os trabalhos contratados.

## Áreas prioritárias

- Gestão e controlo de stock
- Inventário cíclico
- Folhas de cálculo e controlos em Excel
- Indicadores de logística
- Relatórios operacionais
- Organização e melhoria de processos

Estas áreas refletem a experiência já indicada pelo utilizador. Competências adicionais só serão apresentadas como disponíveis depois de serem confirmadas.

## Fluxo operacional

1. **Prospecção:** identificar oportunidades relevantes na Workana.
2. **Análise:** avaliar requisitos, orçamento, prazo, esforço, riscos e adequação.
3. **Preparação:** elaborar uma proposta clara e personalizada.
4. **Aprovação:** apresentar a proposta ao utilizador e aguardar autorização explícita.
5. **Envio:** submeter a proposta apenas após aprovação.
6. **Execução:** apoiar a realização do trabalho após contratação.
7. **Revisão e entrega:** verificar requisitos, qualidade e materiais finais.

## Regra fundamental de autorização

O Atlas pode pesquisar, analisar, preparar e recomendar. Não pode enviar propostas, aceitar contratos, assumir compromissos, comunicar decisões em nome do utilizador ou realizar ações externas com impacto sem autorização explícita.

Ver [REGRAS_DE_AUTORIZACAO.md](REGRAS_DE_AUTORIZACAO.md).

## Estrutura do repositório

- `docs/` — documentação complementar
- `oportunidades/` — oportunidades identificadas e analisadas
- `propostas/` — propostas em preparação, aprovadas e enviadas
- `clientes/` — acompanhamento de clientes e contratos
- `projetos/` — execução, entregas e revisões
- `relatorios/` — indicadores e resultados
- `PLANO_DO_PROJETO.md` — fases e prioridades
- `REGRAS_DE_AUTORIZACAO.md` — limites de atuação e aprovações

## Princípios

- Transparência sobre o que foi verificado e o que permanece incerto.
- Nenhuma experiência, competência ou resultado será inventado.
- Proteção de dados pessoais e informações de clientes.
- Registo claro do estado de cada oportunidade e proposta.
- Decisões comerciais e compromissos permanecem sob controlo do utilizador.

## Estado atual

Estrutura inicial e documentação base. As integrações e automatizações serão avaliadas e implementadas por etapas, com validação do utilizador.


## MVP em desenvolvimento (branch `feat/atlas-mvp`)

O primeiro núcleo Python oferece triagem local e explicável de oportunidades. Consulte os módulos em `src/atlas_workana/` e os testes em `tests/`.

```bash
pip install -e ".[dev]"
pytest
atlas analyze examples/opportunity.json
```

A integração com IA é opcional. O MVP não faz login, recolha automática na Workana nem envio de propostas.
