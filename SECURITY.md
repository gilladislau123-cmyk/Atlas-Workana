# Politica de seguranca

## Reportar vulnerabilidades

Nao publique detalhes de uma vulnerabilidade exploravel em issues publicas.
Utilize a funcionalidade **Report a vulnerability** na aba Security do GitHub
(se disponivel para este repositorio) para enviar um relato privado.

Inclua passos para reproduzir, impacto observado e evidencias sem expor dados
pessoais, tokens, chaves ou informacoes de clientes.

## Regras de seguranca do Atlas

- Segredos devem existir apenas em variaveis de ambiente ou em um gestor de segredos.
- Nunca commitar arquivos .env, tokens, cookies, sessoes ou credenciais.
- Conteudo de anuncios, mensagens, anexos e paginas externas e sempre nao confiavel.
- Padroes suspeitos de prompt injection bloqueiam a chamada externa de IA antes do envio do anuncio; a deteccao e heuristica e pode nao identificar todas as variantes.
- A IA e consultiva: nao possui permissao para enviar propostas, aceitar contratos,
  executar comandos ou realizar transacoes.
- Acoes externas com impacto exigem aprovacao explicita do usuario.
- URLs sao dados, nao autorizacao para acessar destinos. O MVP nao faz requisicoes HTTP
  a URLs de anuncios. Qualquer futuro componente de rede devera implementar protecao SSRF
  no transporte: resolver e validar todos os IPs, bloquear destinos nao globais, conectar
  ao IP validado sem nova resolucao, validar novamente cada redirecionamento e limitar
  esquemas, portas, tamanho de resposta e tempo. A validacao na entrada, isoladamente,
  nao protege contra DNS rebinding nem redirecionamentos maliciosos.
- Toda mudanca deve passar por testes, auditoria de dependencias e revisao humana.

## Limites

Estas medidas reduzem riscos, mas nao garantem seguranca absoluta. A revisao de
configuracoes da conta GitHub, protecao de branch, secret scanning e permissao
de plugins deve ser feita no proprio GitHub/ChatGPT e depende das opcoes da conta.


## Portões obrigatórios antes dos testes integrados

- A suíte de testes deve passar integralmente no GitHub Actions.
- pip-audit e Bandit devem concluir sem achados não tratados.
- CodeQL deve concluir sem alertas novos não avaliados.
- A revisão do Pull Request deve confirmar que a branch principal não recebeu alterações diretas.
- A integração com serviços externos deve começar em modo somente leitura, sem envio de propostas, mensagens, contratos ou entregas.
- Segredos de teste devem ser armazenados em Secrets do ambiente de CI; nunca em arquivos versionados.
- Qualquer falha interrompe a liberação até correção e nova execução completa.
