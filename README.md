# Atlas-Workana

Assistente operacional para apoiar a procura, análise, candidatura e execução de trabalhos freelance na Workana, sem automatizar o acesso à plataforma.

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

1. **Prospecção assistida:** o utilizador consulta a Workana manualmente e fornece ao Atlas os dados do anúncio, ou utiliza uma integração oficial expressamente disponibilizada e autorizada pela Workana.
2. **Análise:** avaliar requisitos, orçamento, prazo, esforço, riscos e adequação.
3. **Preparação:** elaborar uma proposta clara e personalizada.
4. **Aprovação:** apresentar a proposta ao utilizador e aguardar autorização explícita.
5. **Envio:** o utilizador submete a proposta manualmente. Envio automatizado só poderá ser considerado se existir mecanismo oficial e autorização expressa da Workana, além da aprovação específica do utilizador.
6. **Execução:** apoiar a realização do trabalho após contratação.
7. **Revisão e entrega:** verificar requisitos, qualidade e materiais finais; o utilizador realiza a entrega externa.

## Limites obrigatórios de integração

O Atlas não deve fazer scraping, crawling, indexação, mineração de dados, automação de navegador, robôs, extensões ou chamadas a endpoints privados/não documentados para acessar ou extrair dados da Workana. Não deve guardar cookies, sessões, senhas ou tokens da conta. A entrada padrão é informação copiada/exportada manualmente pelo utilizador, respeitando os direitos e a privacidade de terceiros. Qualquer API ou integração só pode ser usada após confirmação documental de que a Workana a disponibiliza e autoriza para o caso de uso.

Ver [INTEGRACAO_WORKANA.md](INTEGRACAO_WORKANA.md) e [REGRAS_DE_AUTORIZACAO.md](REGRAS_DE_AUTORIZACAO.md).

## Regra fundamental de autorização

O Atlas pode analisar e preparar. Não pode enviar propostas, aceitar contratos, assumir compromissos, comunicar decisões em nome do utilizador ou realizar ações externas com impacto sem autorização explícita e específica.

## Segurança

Consulte [SECURITY.md](SECURITY.md). O MVP aplica validação de entradas, limites de tamanho, configuração de segredos por ambiente, análise de código e auditoria de dependências. O conteúdo de anúncios é tratado como não confiável. A IA não recebe ferramentas nem permissão para agir externamente.

As URLs de origem aceitam apenas HTTPS público e são validadas como dados. Isso **não** substitui proteção SSRF no ponto de conexão: qualquer futura integração de rede deve revalidar DNS, IPs e redirecionamentos imediatamente antes de conectar. A validação de URL não concede permissão para acessar ou coletar conteúdo da Workana.

## Estrutura do repositório

- `docs/` — documentação complementar
- `oportunidades/` — oportunidades identificadas e analisadas
- `propostas/` — propostas em preparação, aprovadas e enviadas
- `clientes/` — acompanhamento de clientes e contratos
- `projetos/` — execução, entregas e revisões
- `relatorios/` — indicadores e resultados
- `PLANO_DO_PROJETO.md` — fases e prioridades
- `INTEGRACAO_WORKANA.md` — limites e critérios de integração
- `REGRAS_DE_AUTORIZACAO.md` — limites de atuação e aprovações

## Princípios

- Transparência sobre o que foi verificado e o que permanece incerto.
- Nenhuma experiência, competência ou resultado será inventado.
- Proteção de dados pessoais e informações de clientes.
- Registo claro do estado de cada oportunidade e proposta.
- Decisões comerciais e compromissos permanecem sob controlo do utilizador.

## Executar o MVP

```bash
pip install -e ".[dev]"
pytest
atlas analyze examples/opportunity.json
```

O MVP não faz login, recolha automática na Workana nem envio de propostas. A análise começa com dados fornecidos manualmente pelo utilizador.

## Trava de aprovação

`atlas_workana.approval.run_with_approval` mostra ação, destino, conteúdo e consequências e só executa depois que o código daquela ação é digitado em um terminal. Toda função futura de ação externa deve passar por uma aprovação específica. Esta trava é uma proteção adicional do aplicativo; não substitui autorização da Workana nem torna permitida uma automação proibida pela plataforma. O registo fica em `relatorios/aprovacoes.jsonl`, ignorado pelo Git.
