# Checklist de Segurança Técnica — Atlas

Este checklist cobre controles técnicos e operacionais do software. Não substitui avaliação jurídica nem política de privacidade.

## Repositório e arquivos

- [x] .env e variantes locais ignoradas pelo Git.
- [x] Arquivo de perfil real ignorado.
- [x] Pastas operacionais ignoradas, preservando somente .gitkeep.
- [x] Bancos locais, logs, backups, exports e anexos ignorados.
- [ ] Verificar se algum dado sensível já foi versionado no histórico.
- [ ] Confirmar que nenhum segredo foi exposto em commits, issues, logs ou artefatos.

## Código e entradas

- [x] Limites de tamanho para entrada JSON.
- [x] Validação de campos e tipos.
- [x] Rejeição de chaves JSON duplicadas e constantes não padrão.
- [x] Validação de URL HTTPS e bloqueio de hosts/IPs reservados na entrada.
- [x] Tratamento de erros sem reproduzir segredos da API.
- [x] Conteúdo externo tratado como dado não confiável.
- [ ] Reforçar e testar o filtro de prompt injection contra novas variantes.
- [ ] Adicionar proteção SSRF no transporte antes de qualquer funcionalidade de rede.

## IA e ações externas

- [x] Chave da API lida do ambiente.
- [x] URL de origem omitida do payload enviado à IA.
- [x] Timeout definido e retries automáticos desativados.
- [x] Nenhuma ferramenta de execução externa concedida à IA.
- [x] Propostas e compromissos externos não são enviados automaticamente.
- [ ] Verificar se todos os fluxos futuros de ação exigem aprovação vinculada ao conteúdo exato.
- [ ] Testar alterações de conteúdo após uma aprovação e garantir que exigem nova confirmação.

## Dependências e CI

- [x] pytest no GitHub Actions.
- [x] pip-audit no GitHub Actions.
- [x] Bandit no GitHub Actions.
- [x] CodeQL configurado.
- [x] Dependabot configurado.
- [ ] Confirmar checks verdes no HEAD mais recente de cada PR ativo.
- [ ] Avaliar alertas reais do Dependabot e CodeQL, sem ignorar achados.
- [ ] Confirmar que workflows não recebem permissões desnecessárias.

## GitHub — requer confirmação nas configurações da conta

- [ ] Confirmar regras ativas para main.
- [ ] Exigir PR e checks obrigatórios.
- [ ] Impedir force push e exclusão da branch principal.
- [ ] Confirmar revisão humana antes de merge.
- [ ] Ativar/verificar Secret Scanning e Push Protection, se disponíveis.
- [ ] Revisar colaboradores, GitHub Apps, tokens e permissões.

## Liberação

- [ ] Revisar diff completo.
- [ ] Executar testes e auditorias na versão exata que será integrada.
- [ ] Confirmar ausência de segredos nos arquivos e histórico relevante.
- [ ] Confirmar que a integração respeita as regras oficiais da plataforma.
- [ ] Obter aprovação explícita antes do merge ou de qualquer ação externa.

## Limitações desta auditoria

A validação de URL não é uma proteção SSRF completa. O filtro de prompt injection é heurístico. O estado das regras de proteção da branch e das opções de secret scanning não pôde ser lido pela integração GitHub disponível nesta execução e precisa ser confirmado diretamente no GitHub.
