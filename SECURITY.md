# Segurança técnica do Atlas-Workana

Este documento descreve os controles técnicos do repositório e os requisitos mínimos para desenvolvimento e operação. **Não é uma política de privacidade, parecer jurídico ou certificação de conformidade.**

## 1. Modelo de ameaça

O projeto deve considerar anúncios, arquivos e textos externos maliciosos (incluindo prompt injection); arquivos JSON malformados ou excessivamente grandes; exposição acidental de chaves, tokens, cookies, sessões ou dados operacionais; dependências vulneráveis; tentativas de acesso a destinos internos caso uma integração de rede seja adicionada; ações externas sem autorização; e alterações indevidas no código ou na branch principal.

## 2. Controles existentes no código

- Validação de tipos, limites de tamanho, campos permitidos e conteúdo JSON.
- Rejeição de chaves JSON duplicadas e constantes não padrão.
- Validação de URLs HTTPS como dados; a aplicação atual não faz requisições HTTP para essas URLs.
- Bloqueio heurístico de anúncios com padrões conhecidos de instruções suspeitas antes da chamada opcional à IA.
- Envio de dados mínimos para o provedor de IA; a URL de origem é omitida do payload.
- Endpoint oficial da API, timeout definido e retries automáticos desativados na integração atual.
- Mensagens de erro da API não reproduzem o conteúdo original da exceção.
- A IA não recebe ferramentas nem permissão para executar ações externas.
- Ações comerciais e compromissos externos permanecem manuais e dependem de aprovação específica do usuário.

**Limitações conhecidas:** o filtro de prompt injection é heurístico e não detecta todas as variantes. Validação de URL não é proteção SSRF completa. Não adicionar cliente HTTP, navegador automatizado, scraping ou integração de plataforma sem revisão de segurança específica.

## 3. Segredos e dados locais

- Guardar chaves somente em variáveis de ambiente ou gestor de segredos.
- Nunca inserir segredos em código, exemplos, prompts, issues, commits ou logs.
- Não solicitar senhas, cookies, tokens de sessão ou códigos MFA de plataformas freelancer.
- Manter perfil real, propostas, clientes, oportunidades, projetos, relatórios, bases e backups fora do Git.
- O .gitignore reduz commits acidentais futuros; **não remove arquivos já versionados nem limpa o histórico Git**.
- Se um segredo for exposto, revogar/rotacionar primeiro. Depois avaliar remoção do histórico, caches, forks e artefatos.

## 4. Dependências e CI

O repositório mantém testes automatizados com pytest, auditoria de dependências com pip-audit, análise estática com Bandit, análise de código com CodeQL e atualizações automatizadas via Dependabot. Os workflows atuais usam permissões explícitas reduzidas e ações fixadas por SHA.

Requisitos para cada alteração: executar a suíte de testes; executar pip-audit e tratar achados; executar bandit -q -r src; revisar CodeQL; revisar diffs e permissões dos workflows; não aprovar mudanças com checks pendentes ou falhos.

## 5. GitHub e branch principal

Verificar nas configurações do GitHub: exigir Pull Request para main; exigir checks de CI e CodeQL; exigir resolução de conversas; impedir force push e exclusão de main; habilitar Secret Scanning e Push Protection, se disponíveis; manter Dependabot alerts e atualizações; revisar colaboradores, tokens, GitHub Apps e permissões.

A existência deste arquivo não comprova que essas opções estejam ativas. A integração usada nesta auditoria não permitiu ler a configuração de proteção da branch; confirmar em Settings → Rules → Rulesets ou Settings → Branches.

## 6. Integrações e SSRF

A aplicação atual não acessa automaticamente as URLs de anúncios. Se futuramente houver acesso de rede: aceitar somente esquemas e hosts necessários; resolver DNS e validar todos os IPs; bloquear loopback, redes privadas, link-local, multicast, endereços reservados e metadados de nuvem; conectar ao IP validado sem resolver novamente; repetir a validação em cada redirecionamento; limitar portas, tamanho, tempo, redirecionamentos e tipos de conteúdo; não encaminhar cookies, credenciais ou cabeçalhos de autorização para destinos fornecidos por usuários.

A validação atual de URL, isoladamente, não satisfaz esses requisitos.

## 7. Plataformas freelancer e autorização

O Atlas deve respeitar os termos e mecanismos oficiais de cada plataforma. Não implementar scraping, crawling, login automatizado, automação de navegador, endpoints privados/não documentados ou reutilização de sessões. A entrada padrão da Workana permanece manual. Envio de propostas, mensagens, contratos, pagamentos e entregas não são executados automaticamente.

## 8. Resposta a suspeita de incidente

1. Interromper a ação ou integração afetada.
2. Revogar/rotacionar credenciais possivelmente expostas.
3. Restringir o acesso ao arquivo, repositório ou conta.
4. Preservar evidências sem publicar segredos.
5. Identificar commits, artefatos, logs, cópias e integrações afetadas.
6. Corrigir a causa e executar novamente os testes.
7. Comunicar o responsável pela conta/serviço quando necessário.

Não apagar ou reescrever histórico antes de preservar evidências e avaliar o impacto.

## 9. Revisão

Revisar estes controles quando houver nova integração, novo fluxo de dados, mudança de dependências, incidente ou alteração relevante na arquitetura. Toda mudança de segurança deve ser feita em branch separada, passar por CI e revisão, e só chegar a main por PR aprovado.
