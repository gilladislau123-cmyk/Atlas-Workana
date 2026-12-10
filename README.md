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

## Segurança

Consulte [SECURITY.md](SECURITY.md). O MVP aplica validação de entradas, limites de tamanho, configuração de segredos por ambiente, análise de código e auditoria de dependências. O conteúdo de anúncios é tratado como não confiável. A IA não recebe ferramentas nem permissão para agir externamente.

As URLs de origem aceitam apenas HTTPS público e são validadas como dados. Isso **não** substitui proteção SSRF no ponto de conexão: qualquer futura integração de rede deve revalidar DNS, IPs e redirecionamentos imediatamente antes de conectar.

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

## Como usar

```bash
pip install -e ".[dev]"
cp perfil.example.json perfil.json      # ajuste preço/hora, horas e experiência
```

Fluxo de uma oportunidade:

```bash
# 1. Copie o texto do anúncio na Workana e cole num arquivo .txt
atlas importar anuncio.txt --url https://www.workana.com/job/... -o op.json
#    Confira op.json (título, orçamento, prazo) antes de seguir.

# 2. Analise informando quantas horas você estima para o trabalho
atlas analisar op.json --horas 10 --registrar

# 3. Gere o rascunho da proposta (fica em propostas/, nada é enviado)
atlas proposta op.json --horas 10 --id 1

# 4. Revise os trechos [CONFIRMAR] e aprove (pede que digite APROVO)
atlas aprovar 1

# 5. Envie VOCÊ MESMO na Workana e registre o resultado
atlas estado 1 enviada
atlas estado 1 ganha --valor 850      # ou: atlas estado 1 perdida

# Acompanhamento
atlas listar
atlas relatorio                       # conversão e quanto falta para a meta mensal
```

## Critérios de pontuação (0–100)

| Critério | Pontos | Regra |
|---|---|---|
| Aderência às áreas | até 40 | 10 por área encontrada (estoque, inventário, logística, Excel, planilhas, relatórios, indicadores, expedição) |
| Valor por hora | até 30 | orçamento ÷ horas estimadas vs. referência do perfil: ≥100% = 30, ≥75% = 20, ≥50% = 10, abaixo = 0 |
| Prazo vs. capacidade | até 20 | cabe nas horas normais = 20; só com fim de semana dobrado = 12; não cabe = 0 |
| Clareza do escopo | até 10 | descrição detalhada (5) + entregáveis mencionados (5) |

Sem nenhuma aderência, a pontuação é 0. **Alta** ≥ 70, **Média** ≥ 45, **Baixa** abaixo disso. Dados em falta recebem pontuação parcial e aparecem como pontos de atenção.

## Integração com a Workana

Por decisão de arquitetura, o Atlas **não** faz login, recolha automática nem envio na Workana: isso violaria os termos da plataforma e arriscaria a conta. A entrada é o texto copiado do anúncio; a saída é um rascunho que o utilizador revê, aprova e envia manualmente. `perfil.json`, o histórico e as propostas ficam fora do Git (`.gitignore`), pois contêm dados de clientes.

A integração com IA (`llm.py`) continua opcional.
