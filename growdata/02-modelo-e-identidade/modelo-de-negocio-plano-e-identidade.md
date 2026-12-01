# Grodata: modelo de negócio, plano e identidade visual

2026-11-21 · @Caua

A Grodata ajuda pequenos negócios de alimentação a crescer com dados e a se diferenciar com automação em n8n. Primeiro você valida tudo à mão, com clientes reais. Só depois escala com agentes.

## Grodata em 1 página

Lance pelo **Raio-X Sem Igual**: um diagnóstico de 7 dias para restaurantes e delivery da Grande SP Oeste. A automação em n8n entra depois, como consequência do diagnóstico.

| Item | Decisão |
| --- | --- |
| Marca | Grodata (grow + data) |
| Oferta em 1 frase | Em 7 dias, mostro com os seus dados e os dos concorrentes onde você pode ser o único da região. |
| Cliente-alvo | Restaurante, hamburgueria, doceria ou delivery com 50+ avaliações, de 1 a 15 funcionários |
| Raio-X | R$0 nos 3 primeiros cases; depois R$197 (preço de fundador) e R$397 |
| Implantação | R$900 a R$1.500 por automação |
| Recorrência | R$397 a R$597 por mês (painel e ajustes) |
| Meta do fim de semana | 40 mensagens, 4 diagnósticos marcados, 1 pagamento ou 3 cases com depoimento |
| Orçamento | R$0 neste fim de semana; até R$150 por mês nos 3 primeiros meses |

Pergunta aberta: qual negócio será a demo? Preferência: um restaurante de alguém que você conhece.

## Proposta de valor

A Grodata não vende robô. Ela descobre com dados onde o negócio pode se diferenciar e só depois automatiza o que provou valer a pena.

| Pilar | O que o cliente recebe | Como entregamos | Prova |
| --- | --- | --- | --- |
| Crescer com dados | O motivo número 1 pelo qual clientes compram ou deixam de voltar | Análise de avaliações e concorrentes com Python e IA | Raio-X de 1 página em 7 dias |
| Diferenciar com automação | Uma ação que resolve esse motivo sem contratar mais gente | Fluxo no n8n: pedido de avaliação, reativação, resposta a perguntas repetidas | Nota e recorrência medidas em 90 dias |

Posicionamento: **Cresça com dados. Diferencie-se com automação.**

Para não parecer mais uma agência de automação:

- Começa pelo diagnóstico do cliente, não pela ferramenta.
- Promete um resultado medido, não "atendimento 24h".
- Atende um nicho só, alimentação local, nos primeiros 6 meses.

Resultado é meta, não garantia. Escreva isso na proposta.

## Modelo de negócio (Canvas)

Os nove blocos abaixo descrevem o modelo recomendado. Preços são hipóteses para testar, não tabela de mercado verificada.

| Bloco | Conteúdo |
| --- | --- |
| Segmentos de clientes | Donos de restaurante, hamburgueria, doceria e delivery, de 1 a 15 funcionários, na Grande SP Oeste |
| Proposta de valor | Diagnóstico com dados que mostra onde o negócio pode ser o único da região, e a automação que comprova o resultado |
| Canais | Visita e WhatsApp local, rede pessoal, Instagram com cases, indicação de contadores |
| Relacionamento | Pessoal: call de 20 minutos, depois WhatsApp; painel mensal no nível Hard Growth |
| Fontes de receita | Raio-X R$197 a R$397; implantação R$900 a R$1.500; mensalidade R$397 a R$597 |
| Recursos-chave | Notebook com Python, n8n local (VPS depois do 1º cliente), API de IA, modelos de relatório, cases |
| Atividades-chave | Coletar avaliações de forma lícita, classificar temas com IA, comparar concorrentes, montar relatório, implantar fluxos |
| Parcerias-chave | Contadores de bairro, associações comerciais, fornecedores de alimentação |
| Estrutura de custos | Seu tempo; VPS de R$28 a R$70 por mês; API de IA; domínio de cerca de R$40 por ano |

## Oferta e preços

A oferta tem três degraus. Cada um só se vende depois que o anterior entrega valor.

| Degrau | Entrega | Prazo | Preço | Objetivo |
| --- | --- | --- | --- | --- |
| 1. Raio-X Sem Igual (Growth Starter) | Análise de avaliações, 5 concorrentes e 3 ações priorizadas, em 1 página | 7 dias | R$0 nos 3 primeiros; depois R$197 e R$397 | Provar valor e ganhar confiança |
| 2. Implantação de 1 ação (Growth) | Um fluxo no n8n, como pedir avaliação 2 horas após o pedido ou reativar clientes sumidos | 7 a 14 dias | R$900 a R$1.500 | Resultado concreto |
| 3. Painel e gestão (Hard Growth) | Painel mensal, ajustes nas automações e uma reunião de decisão por mês | Mensal | R$397 a R$597 por mês | Recorrência |

Regra: o valor pago no Raio-X é abatido da implantação se o cliente fechar em até 15 dias.

Não ofereça o degrau 3 antes de entregar uma implantação.

## Operação com dados e n8n

O diagnóstico segue seis passos. O n8n orquestra; o Python e a IA fazem a análise.

1. **Coleta:** avaliações exportadas pelo próprio dono, ou amostra lida à mão. Notas via API oficial do Google Places. Gatilho manual no n8n.
2. **Limpeza:** pandas remove duplicatas, textos vazios e datas inválidas. Nomes de clientes finais são removidos.
3. **Classificação:** a IA marca cada avaliação com temas (sabor, demora, preço, atendimento, embalagem) e sentimento.
4. **Comparação:** a tabela de temas do negócio é cruzada com 5 concorrentes para achar lacunas.
5. **Relatório:** três gráficos simples e três ações priorizadas, em uma página.
6. **Entrega e registro:** o n8n envia o PDF ao cliente e grava o caso na planilha de CRM.

Regras que não mudam:

- Não enviar telefone, CPF ou nome de cliente final para a IA. Enviar só o texto anonimizado.
- Não usar scraping que viole os termos das plataformas.
- Hospedagem compartilhada, como a da Hostinger, não roda n8n. O n8n vai em VPS, depois do primeiro cliente pagante.
- No WhatsApp, usar a API oficial na conta do cliente. Evolution API e Baileys não, porque o número é ativo do negócio.

## Plano financeiro

Dois cenários para o mês 12. Os valores são hipóteses para orientar decisões, não promessas.

| Cenário | Premissas | Clientes recorrentes no mês 12 | Receita do mês 12 |
| --- | --- | --- | --- |
| Conservador | 1 implantação a cada 2 meses; 1 recorrente novo a cada 2 meses; 1 cancelamento a cada 6 meses | 5 | cerca de R$4.280 |
| Realista | 1 implantação por mês; 1 recorrente novo por mês; cancelamento de 10% ao ano | 10 | cerca de R$7.360 |

Premissas de preço: Raio-X R$297 em média, implantação R$1.200, mensalidade R$497.

Custos mensais estimados: R$50 a R$80 nos meses 1 a 3, e R$260 a R$610 nos meses 6 a 12, com VPS, API de IA e contador.

Capacidade: 10 clientes recorrentes exigem cerca de 20 horas por mês de operação. Isso chega ao limite da sua agenda com CLT. Acima disso, suba o preço ou automatize mais.

## Identidade visual

Nome: **Grodata**, de *grow + data*. Use essa grafia em tudo. Evite Grothdata e GrowthData.

Frase de marca: **Cresça com dados. Diferencie-se com automação.**

| Cor | Hex | Uso | Regra de contraste |
| --- | --- | --- | --- |
| Azul-noite | #0B1F3A | Fundos escuros e títulos | Texto branco sobre ele |
| Verde-crescimento | #1FAA6B | Botões e ações positivas | Texto azul-noite sobre ele; branco fica fraco |
| Ciano-dado | #2EC4D6 | Gráficos e destaques de dados | Sobre azul-noite |
| Âmbar | #F5A623 | Alerta e chamada secundária | Texto azul-noite sobre ele |
| Gelo | #F4F6F8 | Fundo claro | Texto grafite sobre ele |
| Grafite | #2B2F36 | Texto corrido | Sobre gelo |

**Tipografia:** Inter para títulos (Bold) e texto (Regular). JetBrains Mono para números e código. As duas são gratuitas no Google Fonts.

**Logo (conceito, a desenhar no Canva ou no Figma):** palavra "grodata" em minúsculas, Inter Bold. O símbolo são três barras crescentes, com a última em verde. Um ponto ciano fecha o nome. Antes de usar em público, faça a busca de marca no INPI.

**Proporção:** 60% gelo ou branco, 30% azul-noite, 10% cores de acento. Gráficos usam no máximo três cores. Evite degradê forte.

**Tom de voz:** direto, concreto, em linguagem de dono e não de técnico.

| Faça | Evite |
| --- | --- |
| "Seu negócio", com número e fonte | "Solução end-to-end" |
| "Diagnóstico" | "Consultoria" |
| "Raio-X" | "Analytics" |
| O que muda na semana, com prazo | Promessa sem prazo |

**Layout do Raio-X (uma página, leitura no celular):** cabeçalho com o nome do negócio; três cartões, "O que elogiam", "O que reclamam" e "3 ações"; rodapé com a data e a marca.

## Hoje: sábado, 21/11

Sábado começa às 7h. Antes disso, durma.

| Horário | Missão | Entregável | Pronto quando |
| --- | --- | --- | --- |
| 07:00–07:30 | Escolher o negócio da demo (de preferência alguém que você conhece) e listar 5 concorrentes no Google Maps | Lista de 5 concorrentes | Nome e 5 endereços anotados |
| 07:30–09:30 | Coletar 100 a 200 avaliações: export do dono ou leitura de amostra pública | avaliacoes.csv | 100 linhas com texto, nota e data |
| 09:30–11:30 | Limpar e classificar com Python e IA: temas e sentimento | Tabela de temas e 3 gráficos | Dá para responder: qual é o problema número 1? |
| 12:30–14:00 | Montar o Raio-X de 1 página no Canva, com 3 ações | PDF do Raio-X | Cabe em uma tela de celular |
| 14:00–14:45 | Opcional: fluxo n8n que lê o CSV, classifica e grava na planilha | Workflow v1 | Roda de ponta a ponta uma vez |
| 14:45–16:15 | Listar 40 potenciais clientes com bairro, nota e contato | Planilha de leads | 40 linhas preenchidas |
| 16:30–17:30 | Enviar 15 mensagens para a rede pessoal | Mensagens enviadas | Registro no Notion |
| 17:30–18:30 | Publicar o post de lançamento, com dados anonimizados ou autorizados | Post no ar | Link publicado |
| 18:30–19:00 | Revisar: enviadas, respostas e o que travou | Nota de 3 linhas | Parar às 19h |

## Amanhã: domingo, 22/11

Domingo é leve: envio, agendamento e revisão. Descanse no resto do dia.

| Horário | Missão | Entregável | Pronto quando |
| --- | --- | --- | --- |
| 09:00–10:00 | Enviar 25 mensagens personalizadas, cada uma com um insight do negócio | 25 mensagens (total 40) | Kanban atualizado |
| 10:00–10:30 | Responder quem respondeu e marcar diagnósticos | Agenda | 2 diagnósticos marcados |
| 10:30–11:30 | Preparar o roteiro do diagnóstico de 20 minutos e a proposta de 1 página | 2 modelos prontos | Dá para copiar e usar |
| 11:30–12:00 | Revisão da semana e plano de segunda | Retrospectiva de 3 linhas | Feito; o resto do domingo é livre |
| 20:00–20:15 | Checar respostas no WhatsApp | — | Só isso |

Meta até domingo à noite: 40 mensagens enviadas e 4 diagnósticos marcados.

## Depois de amanhã: segunda, 23/11

Segunda é dia de CLT. Tudo cabe em uma hora à noite.

| Horário | Missão | Entregável | Pronto quando |
| --- | --- | --- | --- |
| 21:00–21:30 | Registrar cada conversa no log: dor em palavras do dono, objeção, reação ao preço e tempo gasto | Log no Notion, uma linha por conversa | Todas as conversas da semana estão registradas |
| 21:30–21:50 | Ajustar a oferta com o que ouviu: preço, promessa e primeiro entregável | Oferta v2 | Cabe em uma frase, sem jargão |
| 21:50–22:10 | Revisar a prévia do Raio-X dos diagnósticos de terça e quarta | Prévia revisada | Três achados com número |
| 22:10 | Parar | — | — |

Se nenhuma conversa aconteceu, a tarefa é mandar 10 mensagens novas, não reescrever a oferta.

Não crie agente, site nem CNPJ nesta semana.

## Critérios para escalar e criar agentes

Cada etapa só começa quando a anterior passa no critério.

| Etapa | Critério para avançar | Libera |
| --- | --- | --- |
| Validação manual | 10 diagnósticos feitos e 1 pagamento, ou 3 cases com depoimento | Documentar o processo |
| Padronização | Um passo repetido pelo menos 5 vezes, sempre igual | Primeiro workflow no n8n |
| Primeiro agente | 20 Raio-X registrados no log e um passo que consome muitas horas | Agente para o passo que mais consome seu tempo |
| Produto | Resultado parecido em 3 clientes diferentes | Ferramenta self-service ou agente de validação de modelo de negócio |

Automatize o passo que mais consome seu tempo, não o mais bonito. O agente de validação de modelo de negócio que você já anotou fica nessa última etapa, porque depende dos dados dos primeiros casos.

## Riscos, formalização e pendências

O maior risco é o dono achar o diagnóstico interessante e não pagar.

| Risco | Sinal de alerta | O que fazer |
| --- | --- | --- |
| Ninguém paga | 40 mensagens e nenhum pagamento | Trocar o nicho ou o canal antes de mexer no preço |
| Cliente some | Negócio fecha ou cancela em 3 meses | Contrato curto e meta de resultado visível |
| Tempo do CLT | Mais de 12 horas por semana, por 3 semanas | Cortar entrega, nunca o sono |
| Dados sensíveis | Cliente pede dados de consumidores finais | Anonimizar e registrar a finalidade no termo |

**Formalização (confirmar com contador):**

- Sem CNPJ, dá para prestar serviço como pessoa física, com recibo e carnê-leão.
- Segundo o relatório de pesquisa, o MEI não cobre as atividades de programação e análise de sistemas. Confirme antes de escolher o CNAE.
- Abra uma ME quando houver cerca de R$3 mil por mês recorrentes por 2 meses, ou quando um cliente exigir nota fiscal.
- LGPD: um termo de 1 página com finalidade, dados usados e prazo de exclusão, como 90 dias, e um canal de contato com o titular.

**Ainda não verificado:**

- Disponibilidade de grodata.com.br, do @grodata no Instagram e do registro no INPI.
- Preços de dashboards no Workana e no 99Freelas.
- Regras atuais do Simples e da reforma tributária para o seu caso.

## Fontes

Estas fontes vêm do relatório de pesquisa; as páginas não foram reabertas nesta versão. Sem data de verificação: confirme antes de usar em venda.

- Sobrevivência de empresas: [Strong, taxa de sobrevivência segundo o Sebrae](https://strong.com.br/blog/taxa-de-sobrevivencia-das-empresas-no-brasil-sebrae/)
- E-commerce 2025 e projeção 2026: [Akuma, e-commerce brasileiro 2026](https://www.akuma.com.br/akuma-academy/ecommerce-brasileiro-2026-crescimento-projecoes-riscos)
- Preços de automação com n8n e WhatsApp: [iadobrasil, vender automação de IA 2026](https://iadobrasil.com/vender-automacao-de-ia-2026/)
- Custo de n8n em VPS: [Hora de Codar, n8n em VPS 2026](https://horadecodar.com.br/quanto-custa-n8n-vps-hostinger-2026/)
- WhatsApp não oficial e banimento: [NexusAI, 2026](https://nexusai.com.br/whatsapp-nao-oficial-banimento-2026/)
- n8n em hospedagem compartilhada: [FindStack](https://findstack.com/resources/can-you-run-n8n-on-shared-hosting)
- LGPD e canal com o titular: [Resolução CD/ANPD nº 2/2022](https://baptistaluz.com.br/privacyhub/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022/)
- Emenda Constitucional 141/2026 (fim da escala 6x1): Câmara, Senado e Agência Brasil, sem link nesta versão.
