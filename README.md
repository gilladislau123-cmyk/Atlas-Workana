# Atlas-Workana

Assistente operacional para apoiar a avaliação de oportunidades freelance, preparação de propostas e acompanhamento de trabalhos, sem automatizar o acesso às plataformas.

## Objetivo e áreas prioritárias

- Gestão e controlo de estoque e inventário cíclico
- Folhas de cálculo e controlos em Excel/Google Sheets
- Indicadores logísticos e relatórios operacionais
- Organização e melhoria de processos

Competências adicionais só serão apresentadas como disponíveis depois de confirmadas.

## Fluxo operacional

1. O utilizador consulta a plataforma e fornece manualmente os dados do anúncio.
2. O Atlas valida e analisa requisitos, orçamento, prazo, esforço, riscos e adequação.
3. O Atlas prepara um rascunho de proposta.
4. O utilizador revisa e aprova cada proposta individualmente.
5. O utilizador envia manualmente na plataforma.
6. O Atlas pode apoiar a execução, revisão e controle financeiro.

## Autorização e limites de integração

O Atlas não pode enviar propostas, aceitar contratos, assumir compromissos, comunicar decisões em nome do utilizador, entregar ficheiros ou efetuar pagamentos. Não usar scraping, crawling, mineração de dados, robôs, automação de navegador, login automatizado, endpoints privados ou credenciais de sessão.

Consulte [REGRAS_DE_AUTORIZACAO.md](REGRAS_DE_AUTORIZACAO.md), [INTEGRACAO_WORKANA.md](INTEGRACAO_WORKANA.md) e [SECURITY.md](SECURITY.md).

## Segurança

O conteúdo de anúncios é entrada não confiável. A validação de URL não autoriza conexões: qualquer integração de rede futura deve revalidar DNS, IPs e redirecionamentos imediatamente antes de conectar. A integração opcional com IA não recebe ferramentas nem permissão para agir externamente.

Dados pessoais, perfil, oportunidades, propostas, clientes, projetos e relatórios ficam fora do Git por meio do .gitignore. O arquivo perfil.example.json usa placeholders genéricos.

## Como usar

```bash
pip install -e ".[dev]"
cp perfil.example.json perfil.json
pytest
```

Fluxo de uma oportunidade (entrada manual):

```bash
atlas importar anuncio.txt --url https://www.workana.com/job/... -o oportunidades/op.json
# Confira título, orçamento, moeda e prazo.
atlas analisar oportunidades/op.json --horas 10 --registrar
atlas proposta oportunidades/op.json --horas 10 --id 1
atlas aprovar 1
# Envie VOCÊ MESMO na plataforma e registre o resultado:
atlas estado 1 enviada
atlas estado 1 ganha --valor 850
atlas listar
atlas relatorio
```

## Critérios de pontuação (0–100)

| Critério | Pontos | Regra |
|---|---:|---|
| Aderência às áreas | até 40 | 10 por área prioritária encontrada |
| Valor por hora | até 30 | Orçamento dividido pelas horas, comparado à referência do perfil e somente na mesma moeda |
| Prazo vs. capacidade | até 20 | Considera disponibilidade normal e máxima |
| Clareza do escopo | até 10 | Descrição e entregáveis |

Sem nenhuma aderência, a pontuação é 0. Alta ≥ 70, Média ≥ 45, Baixa abaixo disso. Moedas suportadas para comparação e propostas: BRL, USD e EUR. Não há conversão cambial automática; moedas diferentes não são comparadas e o preço fica pendente de confirmação.

## Estado do MVP

A CLI permite importar texto colado, analisar, gerar rascunhos, registrar estados e gerar relatórios. Não acessa contas privadas nem envia propostas. A pesquisa automatizada de plataformas e conectores oficiais ainda não está implementada.
