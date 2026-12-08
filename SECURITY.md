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
- A IA e consultiva: nao possui permissao para enviar propostas, aceitar contratos,
  executar comandos ou realizar transacoes.
- Acoes externas com impacto exigem aprovacao explicita do usuario.
- URLs sao dados, nao autorizacao para acessar destinos. Qualquer futuro componente
  de rede devera implementar protecao SSRF tambem no momento da conexao, incluindo
  validacao de DNS e bloqueio de redirecionamentos para redes privadas.
- Toda mudanca deve passar por testes, auditoria de dependencias e revisao humana.

## Limites

Estas medidas reduzem riscos, mas nao garantem seguranca absoluta. A revisao de
configuracoes da conta GitHub, protecao de branch, secret scanning e permissao
de plugins deve ser feita no proprio GitHub/ChatGPT e depende das opcoes da conta.
