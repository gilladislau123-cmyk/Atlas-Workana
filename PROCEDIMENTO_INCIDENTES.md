# Procedimento de Resposta a Incidentes de Dados — Atlas

**Objetivo:** detectar, conter, investigar, corrigir e documentar incidentes que envolvam dados pessoais, credenciais ou informações confidenciais.

## 1. O que reportar

Exemplos: arquivo ou repositório público com dados; token, senha ou cookie exposto; conta acessada indevidamente; dispositivo perdido; malware/ransomware; envio de proposta/documento ao destinatário errado; acesso indevido por colaborador ou fornecedor; perda ou alteração de base.

Qualquer pessoa que identifique suspeita deve avisar imediatamente o responsável interno, usando canal privado. Não publicar evidências em issue pública.

## 2. Primeiras ações

1. Abrir registro privado do incidente com data/hora de conhecimento, quem detectou e descrição inicial sem reproduzir segredos.
2. Conter sem destruir evidências: suspender compartilhamento/link, restringir permissões, isolar dispositivo afetado quando necessário e interromper integração comprometida.
3. Revogar/rotacionar credenciais expostas; invalidar sessões e tokens; habilitar MFA e revisar acessos.
4. Preservar logs, hashes, commits, e-mails e evidências relevantes em local restrito, mantendo cadeia de custódia básica.
5. Não apagar histórico ou reescrever provas antes de avaliar o impacto. Remover conteúdo exposto do acesso público e tratar também caches, forks, artefatos e cópias, quando possível.
6. Identificar sistemas, fornecedores, categorias de dados, titulares potencialmente afetados, período, volume, acesso/exfiltração provável e medidas já tomadas.

## 3. Avaliação e decisão

O responsável pelo tratamento, com apoio jurídico/técnico quando necessário, avalia:
- se há dados pessoais envolvidos e quais categorias;
- quantidade e grupos de titulares;
- dados sensíveis, financeiros, credenciais ou dados de crianças/adolescentes;
- possibilidade de fraude, discriminação, dano material/moral ou roubo de identidade;
- medidas de proteção existentes (por exemplo, criptografia efetiva);
- consequências, probabilidade e gravidade;
- operadores, controladores e autoridades que precisam ser envolvidos.

Documentar a conclusão, inclusive quando se decidir não comunicar.

## 4. Comunicação regulatória

Quando o incidente com dados pessoais puder acarretar risco ou dano relevante aos titulares, o controlador deve avaliar e realizar comunicação à ANPD e aos titulares nos prazos e condições da Resolução CD/ANPD nº 15/2024. A regra geral indicada pela ANPD é de **três dias úteis**, contados do conhecimento pelo controlador de que o incidente afetou dados pessoais, ressalvadas regras específicas e a aplicabilidade de prazo diferenciado para agentes de tratamento de pequeno porte. Não presumir que o Atlas ou o usuário se enquadrem automaticamente nessa categoria; verificar os requisitos e exceções vigentes.

A comunicação deve conter, conforme aplicável, natureza e categorias dos dados, riscos/impactos, medidas de proteção, medidas de mitigação, data de conhecimento, justificativa de eventual atraso e canal de contato. Se faltarem informações, verificar o procedimento de comunicação preliminar e complementar previsto na regulamentação. A comunicação aos titulares deve usar linguagem simples e ser direta/individualizada quando possível.

## 5. Recuperação e prevenção

- Corrigir a causa raiz e testar a correção.
- Revisar permissões, segredos, dependências, integrações e logs.
- Notificar clientes/fornecedores quando contratual ou legalmente necessário.
- Confirmar restauração segura e integridade dos dados.
- Criar ações preventivas com responsável e prazo.

## 6. Modelo de registro (não incluir dados pessoais desnecessários)

- ID interno:
- Data/hora de detecção:
- Data/hora de conhecimento pelo controlador:
- Quem reportou:
- Sistemas/fornecedores envolvidos:
- Categorias de dados:
- Categorias/estimativa de titulares:
- Descrição objetiva:
- Contenção executada:
- Evidências preservadas/local seguro:
- Risco e impacto avaliados:
- Controlador responsável pela decisão:
- Comunicação à ANPD: sim/não/não aplicável — justificativa:
- Comunicação aos titulares: sim/não/não aplicável — justificativa:
- Datas e comprovantes:
- Causa raiz:
- Correções e responsáveis:
- Data de encerramento e revisão:

## 7. Referência oficial

ANPD — Comunicação de Incidente de Segurança: https://www.gov.br/anpd/pt-br/anpd/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis

Este procedimento é operacional e não substitui a avaliação jurídica do incidente concreto.
