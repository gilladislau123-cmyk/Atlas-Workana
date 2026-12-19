# Política de Proteção de Dados e Privacidade — Atlas

**Versão:** 1.0  
**Aplicação:** repositório, CLI, arquivos locais, relatórios, integrações futuras e pessoas que operem o Atlas.  
**Status:** política interna de projeto. Não é, por si só, prova de conformidade integral com a LGPD nem substitui avaliação jurídica.

## 1. Objetivo e princípios

Proteger dados pessoais e informações confidenciais contra acesso, uso, alteração, perda, divulgação ou retenção indevidos. O tratamento deve observar finalidade, adequação, necessidade, livre acesso, qualidade, transparência, segurança, prevenção, não discriminação e prestação de contas, conforme a LGPD.

Antes de coletar qualquer dado, definir a finalidade, a hipótese legal aplicável, quem decide o tratamento, quem recebe os dados e por quanto tempo serão necessários. Não presumir que consentimento seja sempre a base legal correta.

## 2. Escopo e papéis

Esta política cobre dados tratados pelo Atlas em oportunidades, propostas, clientes, projetos, documentos, suporte, registros financeiros, credenciais e integrações.

Os papéis de controlador e operador dependem da atividade concreta e dos contratos. O usuário pode ser controlador de dados de clientes em um projeto freelancer; o Atlas/software pode atuar como ferramenta de apoio. Fornecedores de hospedagem, GitHub, provedores de IA e outros serviços podem tratar dados como operadores independentes ou controladores, conforme seus termos e a operação. Documentar essa avaliação antes de compartilhar dados pessoais.

## 3. Classificação e minimização

Classificar os dados antes de armazenar ou compartilhar:

- **Públicos:** informações publicadas legitimamente e necessárias para avaliar uma oportunidade.
- **Internos:** critérios de avaliação, modelos, métricas e documentação sem dados pessoais desnecessários.
- **Confidenciais:** dados de clientes, contatos, propostas não públicas, contratos, faturamento, documentos e dados de colaboradores.
- **Críticos:** senhas, tokens, cookies, chaves de API, códigos de autenticação, dados bancários completos e dados pessoais sensíveis.

Coletar somente o mínimo necessário. Preferir identificadores internos e dados agregados; remover nomes, e-mails, telefones, endereços, assinaturas, documentos, dados bancários e conteúdo de conversas quando não forem essenciais. Não coletar dados pessoais sensíveis salvo necessidade excepcional, base legal válida e controles reforçados. Não inferir nem classificar pessoas por atributos sensíveis.

## 4. Finalidade permitida

Usar dados somente para:
- avaliar oportunidades e requisitos de serviços;
- preparar rascunhos e materiais autorizados;
- executar e revisar projetos aceitos;
- controlar horas, custos, faturamento e obrigações;
- manter segurança, auditoria e cumprimento legal.

É proibido vender, alugar, enriquecer, perfilar ou reutilizar dados de clientes e candidatos para publicidade, treinamento de modelos, prospecção paralela ou finalidades incompatíveis sem base legal e transparência adequadas.

## 5. Armazenamento, acesso e transmissão

1. Dados operacionais devem permanecer em armazenamento local/privado autorizado, fora do Git.
2. Não versionar perfil real, propostas, contratos, planilhas de clientes, relatórios, bases, anexos, exports, backups ou logs que contenham dados pessoais.
3. Usar criptografia em trânsito (HTTPS/TLS) e, quando disponível, em repouso; proteger dispositivos com senha forte, bloqueio automático e criptografia de disco.
4. Restringir acesso por necessidade de conhecimento e menor privilégio. Revogar acessos quando deixarem de ser necessários.
5. Compartilhar somente com destinatários e serviços aprovados, por canais seguros, com prazo e finalidade definidos.
6. Não usar links públicos ou permissões "qualquer pessoa com o link" para dados confidenciais.
7. Não enviar dados críticos ou dados pessoais de clientes a ferramentas de IA. Para uso de IA, remover identificadores e enviar apenas o trecho mínimo necessário; conferir termos, configurações de retenção, finalidade, localização e contrato do fornecedor antes de qualquer uso com dados pessoais.
8. Nunca colocar segredos em prompts, issues, commits, logs, capturas de tela ou mensagens de suporte.

## 6. Credenciais e segredos

Credenciais devem ficar em gestor de segredos ou variáveis de ambiente protegidas, nunca no código, histórico Git, arquivos de exemplo ou relatórios. Aplicar MFA quando disponível, tokens de escopo mínimo e rotação/revogação após suspeita de exposição. Não solicitar nem armazenar senhas de plataformas freelancer, cookies ou códigos de autenticação.

## 7. Compartilhamento e fornecedores

Antes de habilitar um fornecedor ou integração, registrar: serviço e entidade, finalidade, categorias de dados, país/local de tratamento quando conhecido, papel contratual, base legal, retenção, suboperadores, medidas de segurança, mecanismo de transferência internacional e procedimento de exclusão. Celebrar os termos/DPA necessários. Não ativar integrações não documentadas ou não autorizadas pela plataforma de origem.

Transferências internacionais de dados pessoais só podem ocorrer após identificar hipótese e mecanismo válido conforme a LGPD e regulamentação da ANPD, além de informar os titulares quando aplicável.

## 8. Retenção, devolução e descarte

Manter cada categoria somente pelo tempo necessário à finalidade e às obrigações legais/contratuais. Definir prazos concretos no inventário de dados do projeto, após confirmar as obrigações aplicáveis; não inventar um prazo universal.

Ao encerrar a finalidade ou receber solicitação válida, eliminar, anonimizar ou bloquear o dado, salvo retenção legal/regulatória, exercício regular de direitos ou outra hipótese permitida. Incluir cópias, exports e dispositivos; backups devem expirar conforme ciclo documentado e permanecer inacessíveis para uso ordinário até a eliminação. Registrar a decisão e a exceção de retenção sem copiar o conteúdo eliminado.

## 9. Direitos dos titulares e solicitações

Disponibilizar canal de contato controlado pelo responsável pelo tratamento. Validar a identidade proporcionalmente ao risco sem pedir documentos excessivos. Registrar e encaminhar solicitações de confirmação, acesso, correção, anonimização, bloqueio, eliminação, portabilidade, informação sobre compartilhamentos, revogação de consentimento e oposição, conforme aplicável.

Responder de forma clara e dentro dos prazos legais/regulatórios aplicáveis. Se houver dúvida sobre identidade, base legal, retenção obrigatória ou conflito com direitos de terceiros, escalar para análise responsável antes de executar. Não prometer eliminação quando existir obrigação legítima de conservação.

**Canal do titular:** [PREENCHER e-mail ou canal de contato do controlador].  
**Responsável pelo tratamento:** [PREENCHER nome/entidade e contato].  
Esses campos devem ser preenchidos antes de publicar qualquer aviso de privacidade externo.

## 10. Incidentes

Qualquer suspeita de perda, acesso indevido, malware, envio ao destinatário errado, vazamento de credencial ou exposição de dados deve ser reportada imediatamente ao responsável e tratada conforme [PROCEDIMENTO_INCIDENTES.md](PROCEDIMENTO_INCIDENTES.md). Preservar evidências, limitar o acesso, revogar segredos comprometidos e avaliar impacto aos titulares.

A decisão de comunicar titulares e ANPD cabe ao controlador, observados os critérios e prazos do Regulamento de Comunicação de Incidente de Segurança da ANPD. Não presumir que todo incidente deve ser comunicado, nem atrasar a avaliação. Registrar a justificativa da decisão.

## 11. Registros, revisão e responsabilização

Manter inventário das operações, fornecedores, finalidades, bases legais, acessos, prazos e controles. Revisar esta política pelo menos anualmente e quando houver novo fornecedor, nova categoria de dados, incidente ou mudança relevante de finalidade. Treinar operadores e exigir confidencialidade.

## 12. Referências e limites

- Lei nº 13.709/2018 (LGPD), texto compilado: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
- Resolução CD/ANPD nº 2/2022 (agentes de tratamento de pequeno porte): https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022
- Resolução CD/ANPD nº 15/2024 (comunicação de incidentes): https://www.gov.br/anpd/pt-br/assuntos/legislacao/resolucoes/resolucao-cd-anpd-no-15-de-24-de-abril-de-2024
- Guia de Segurança da Informação da ANPD para agentes de tratamento de pequeno porte: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/anonimizado___guia_orientat-_seg_da_inf_p_atpp.pdf

A aplicação de regras específicas depende do porte, papel, natureza, volume e risco do tratamento. A existência desta política não certifica conformidade nem substitui análise jurídica e operacional.
