# Política de Integração com a Workana

**Estado: modo manual seguro; integração automática não autorizada/não implementada.**

## Fluxo permitido por padrão

1. O utilizador consulta a Workana diretamente.
2. Copia manualmente somente os campos necessários do anúncio.
3. O Atlas valida e analisa localmente; o conteúdo é entrada não confiável.
4. O Atlas prepara um rascunho.
5. O utilizador revisa e decide.
6. O utilizador envia manualmente na plataforma.

Não implementar scraping, crawling, mineração, robôs, automação de navegador, login automatizado, endpoints privados/não documentados ou reutilização de cookies/sessões.

## Integrações futuras

Só considerar mecanismo oficialmente disponibilizado e autorizado pela Workana para o caso de uso concreto, após revisão de escopo, permissões, limites, retenção e segurança. A autorização do usuário, isoladamente, não substitui a autorização da plataforma.

## Ações externas e dados

Envio de propostas, mensagens, negociação, aceitação de contratos, entregas e pagamentos permanecem manuais. Não armazenar senhas, cookies, tokens de sessão ou dados desnecessários de clientes. Manter dados operacionais fora do Git.
