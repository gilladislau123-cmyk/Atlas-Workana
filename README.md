# Atlas-Workana

Assistente operacional para apoiar a procura, analise, candidatura e execucao de trabalhos freelance na Workana.

## Objetivo

Organizar um fluxo de trabalho consistente que ajude a identificar oportunidades adequadas ao perfil profissional do utilizador, preparar propostas de qualidade e acompanhar os trabalhos contratados.

## Areas prioritarias

- Gestao e controlo de stock
- Inventario ciclico
- Folhas de calculo e controlos em Excel
- Indicadores de logistica
- Relatorios operacionais
- Organizacao e melhoria de processos

Estas areas refletem a experiencia ja indicada pelo utilizador. Competencias adicionais so serao apresentadas como disponiveis depois de serem confirmadas.

## Fluxo operacional

1. **Prospeccao:** identificar oportunidades relevantes na Workana.
2. **Analise:** avaliar requisitos, orcamento, prazo, esforco, riscos e adequacao.
3. **Preparacao:** elaborar uma proposta clara e personalizada.
4. **Aprovacao:** apresentar a proposta ao utilizador e aguardar autorizacao explicita.
5. **Envio:** submeter a proposta apenas apos aprovacao.
6. **Execucao:** apoiar a realizacao do trabalho apos contratacao.
7. **Revisao e entrega:** verificar requisitos, qualidade e materiais finais.

## Regra fundamental de autorizacao

O Atlas pode pesquisar, analisar, preparar e recomendar. Nao pode enviar propostas, aceitar contratos, assumir compromissos, comunicar decisoes em nome do utilizador ou realizar acoes externas com impacto sem autorizacao explicita.

Ver [REGRAS_DE_AUTORIZACAO.md](REGRAS_DE_AUTORIZACAO.md).

## Seguranca

Consulte [SECURITY.md](SECURITY.md). O MVP aplica validacao de entradas, limites de tamanho, configuracao de segredos por ambiente, analise de codigo e auditoria de dependencias. O conteudo de anuncios e tratado como nao confiavel. A IA nao recebe ferramentas nem permissao para agir externamente.

As URLs de origem aceitam apenas HTTPS publico e sao validadas como dados. Isso **nao** substitui protecao SSRF no ponto de conexao: qualquer futura integracao de rede deve revalidar DNS, IPs e redirecionamentos imediatamente antes de conectar.

## Estrutura do repositorio

- `docs/` — documentacao complementar
- `oportunidades/` — oportunidades identificadas e analisadas
- `propostas/` — propostas em preparacao, aprovadas e enviadas
- `clientes/` — acompanhamento de clientes e contratos
- `projetos/` — execucao, entregas e revisoes
- `relatorios/` — indicadores e resultados
- `PLANO_DO_PROJETO.md` — fases e prioridades
- `REGRAS_DE_AUTORIZACAO.md` — limites de atuacao e aprovacoes

## Executar o MVP

```bash
pip install -e ".[dev]"
pytest
atlas analyze examples/opportunity.json
```

A integracao com IA e opcional. O MVP nao faz login, recolha automatica na Workana nem envio de propostas.
