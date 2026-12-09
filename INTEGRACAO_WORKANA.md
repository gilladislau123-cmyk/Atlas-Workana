# Política de Integração com a Workana

**Estado: modo manual seguro; integração automática não autorizada/não implementada.**

## 1. Base normativa

Os Termos e Condições de Uso da Workana proíbem programas, scripts, robôs, processos manuais ou automáticos e dispositivos usados para mineração, rastreamento, extração ou indexação de informações do site. Consulte a [versão oficial em português](https://help.workana.com/hc/pt/articles/360041499974-TERMOS-E-CONDI%C3%87%C3%95ES-DE-USO-DA-WORKANA) e os [termos publicados no site Workana](https://www.workana.com/pt/pages/view/terms).

Esta política adota a interpretação conservadora: não automatizar a navegação, consulta, coleta ou extração de dados da Workana.

## 2. Fluxo permitido por padrão

1. O utilizador abre e consulta a Workana diretamente, pelos meios normais disponibilizados pela plataforma.
2. O utilizador seleciona uma oportunidade e fornece manualmente ao Atlas somente os campos necessários (por exemplo: título, descrição, orçamento, prazo e competências exigidas).
3. O Atlas valida e analisa esses dados localmente; conteúdo do anúncio é tratado como entrada não confiável.
4. O Atlas prepara uma proposta como rascunho.
5. O utilizador revisa e decide.
6. O utilizador envia a proposta manualmente na Workana.

O Atlas pode organizar dados inseridos manualmente em JSON, CSV ou formulário local. Isso não deve ser convertido em automação de coleta do site.

## 3. Integrações futuras

Uma integração técnica só pode ser considerada quando todos os itens abaixo forem confirmados:
- A Workana disponibiliza oficialmente a API, app ou mecanismo.
- A documentação oficial cobre o caso de uso pretendido.
- Há autorização explícita para o acesso e os dados envolvidos, quando exigida.
- Escopo, permissões, limites, retenção e segurança foram revistos.
- A implementação não usa endpoints privados, engenharia reversa, scraping, crawling, automação de navegador ou credenciais de sessão.
- Existe teste controlado e aprovação humana para qualquer ação que represente compromisso do utilizador.

A existência de uma API de terceiro, endpoint observado no navegador, pacote não oficial ou autorização do próprio utilizador não satisfaz estes requisitos.

## 4. Ações externas

Envio de propostas, mensagens, negociação, aceitação de contratos, entrega e pagamentos permanecem manuais por parte do utilizador, salvo autorização oficial expressa da Workana para um mecanismo específico. A trava de aprovação do Atlas é uma camada adicional e não legaliza uma automação que a plataforma proíba.

## 5. Dados e credenciais

- Não solicitar nem armazenar senha, cookie, token de sessão ou código de autenticação da Workana.
- Não armazenar mais dados pessoais ou de clientes do que o necessário para a análise.
- Não registrar conteúdo privado em logs desnecessários.
- Manter dados operacionais fora do Git, conforme as regras do repositório.

## 6. Critério para mudar este estado

Atualizar esta política somente após revisão de documentação oficial atualizada e evidência de autorização da Workana para o caso de uso concreto. Até lá, o estado permanece **manual seguro**.
