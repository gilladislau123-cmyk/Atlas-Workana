# Plano do Projeto Atlas-Workana

## 1. Visão

Criar um sistema de apoio ao trabalho freelance na Workana, com processos organizados para encontrar oportunidades, avaliar a sua viabilidade, preparar candidaturas e acompanhar projetos contratados.

O sistema deve reduzir o tempo gasto em tarefas repetitivas, respeitando a disponibilidade limitada do utilizador e mantendo-o no controlo das decisões.

## 2. Objetivos

- Encontrar trabalhos compatíveis com a experiência e as competências confirmadas do utilizador.
- Priorizar oportunidades com requisitos claros, condições razoáveis e boa adequação.
- Preparar propostas personalizadas, objetivas e honestas.
- Manter um histórico de oportunidades, candidaturas, clientes e projetos.
- Apoiar a execução e a revisão dos trabalhos aceites.
- Acompanhar resultados para melhorar continuamente a estratégia.

## 3. Perfil e áreas prioritárias

Ponto de partida conhecido:
- Experiência operacional em logística e controlo de stock.
- Experiência relacionada com inventário cíclico.
- Interesse em serviços de gestão de stock, folhas de cálculo, indicadores e relatórios operacionais.

Áreas iniciais:
1. Controlo e organização de stock.
2. Inventário físico e inventário cíclico.
3. Modelos e folhas de controlo em Excel.
4. Indicadores e relatórios logísticos.
5. Organização de processos operacionais.

Antes de aceitar um trabalho, devem ser confirmados os requisitos técnicos, ferramentas, nível de complexidade e prazo. Não assumir domínio de ferramentas ou competências não confirmadas.

## 4. Fluxo de trabalho

### Fase A — Prospecção
- Pesquisar oportunidades na Workana.
- Guardar o endereço e os dados essenciais do anúncio.
- Registar data de consulta e estado da oportunidade.

### Fase B — Análise
Avaliar:
- Compatibilidade com a experiência confirmada.
- Clareza do escopo e dos entregáveis.
- Orçamento e condições de pagamento apresentados.
- Prazo e carga de trabalho estimada.
- Competências e ferramentas exigidas.
- Riscos, dúvidas e informações em falta.

Classificar a oportunidade como **Alta**, **Média** ou **Baixa** adequação, justificando a classificação.

### Fase C — Preparação da proposta
- Responder diretamente ao problema do cliente.
- Explicar a abordagem e os entregáveis.
- Destacar apenas experiência e competências verdadeiras.
- Identificar dúvidas que devam ser esclarecidas.
- Sugerir preço e prazo apenas com base no escopo e na capacidade disponível.

### Fase D — Aprovação e envio
- Mostrar ao utilizador o anúncio, a análise e a proposta completa.
- Aguardar aprovação explícita para aquela proposta.
- Não interpretar silêncio, aprovação genérica do projeto ou instruções anteriores como autorização de envio.
- Registar o resultado da decisão.

### Fase E — Execução e revisão
Após contratação:
- Confirmar escopo, prazo e entregáveis acordados.
- Dividir o trabalho em etapas.
- Apoiar a produção e a validação dos materiais.
- Rever o resultado face aos requisitos.
- Pedir aprovação antes de qualquer entrega ou comunicação externa que represente um compromisso do utilizador.

## 5. Etapas de implementação

### Etapa 1 — Fundação
- Criar a estrutura do repositório.
- Definir regras de autorização.
- Documentar o fluxo operacional.
- Criar modelos de registo.

### Etapa 2 — Organização
- Definir um modelo para oportunidades.
- Definir um modelo para propostas.
- Definir um modelo de acompanhamento de projetos.
- Estabelecer critérios de priorização.

### Etapa 3 — Apoio operacional
- Criar listas de verificação para análise e revisão.
- Preparar modelos reutilizáveis de propostas.
- Definir um relatório simples de atividade e resultados.

### Etapa 4 — Integrações e automatização
- Avaliar integrações disponíveis e respetivas permissões.
- Automatizar apenas tarefas autorizadas e tecnicamente suportadas.
- Testar em ambiente controlado antes de qualquer utilização operacional.
- Manter aprovação humana para candidaturas e compromissos externos.

## 6. Indicadores de acompanhamento

- Oportunidades analisadas.
- Oportunidades consideradas adequadas.
- Propostas preparadas.
- Propostas aprovadas e enviadas.
- Respostas recebidas.
- Contratos conquistados.
- Receita e custos registados pelo utilizador.
- Tempo despendido por etapa.

Os indicadores só devem ser calculados a partir de registos reais, sem estimar resultados como se fossem factos.

## 7. Critérios de sucesso

- O utilizador compreende e aprova cada candidatura antes do envio.
- As propostas são verdadeiras, específicas e alinhadas com o escopo.
- O histórico de trabalho é claro e atualizado.
- O processo poupa tempo sem retirar o controlo ao utilizador.
- A qualidade e a fiabilidade são priorizadas em vez do volume de candidaturas.

## 8. Estado atual

Etapas 1 a 3 implementadas na CLI: importação do anúncio, pontuação com critérios definidos (ver README), rascunho de proposta, aprovação explícita, histórico e relatório com meta mensal. Etapa 4 decidida: sem automação na Workana; entrada manual do anúncio e envio sempre feito pelo utilizador.

Próximos passos: usar com anúncios reais durante algumas semanas e calibrar pesos, áreas e referência de preço com base nos resultados registados.
