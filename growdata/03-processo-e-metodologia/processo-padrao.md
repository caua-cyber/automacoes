# Processo padrão Grodata: do lead ao ciclo mensal

2026-11-24 · @Caua

Todo cliente passa pelas mesmas 7 etapas, na mesma ordem e com os mesmos entregáveis; o que muda com o tamanho é a profundidade, nunca a sequência.

## Princípios

- **Sem métrica, sem hipótese; sem hipótese, sem execução.** Nada é testado sem uma métrica definida antes.
- **Nenhuma promessa de ganho garantido.** O site já diz isso e o processo precisa sustentar.
- **Nunca pedir senha.** Só exportações, relatórios ou acesso de leitura que o cliente mesmo liberar.
- **Toda afirmação do diagnóstico aponta para um dado:** link, print ou tabela.
- **Cada etapa termina com um entregável e uma decisão:** seguir, ajustar ou encerrar.
- **Máximo de 3 ações por ciclo.** Mais que isso e você não consegue medir o que funcionou.
- **LGPD:** coletar só o necessário, guardar separado por cliente e apagar ao fim do contrato.

## Etapa 0: triagem do lead

**Entregável:** decisão registrada na planilha de leads (entra, não entra ou espera). Tempo: cerca de 15 minutos.

1. Responder no WhatsApp em até 1 hora útil, com 3 perguntas: qual marketplace, link da loja ou do anúncio principal e a maior dificuldade hoje.
2. Registrar nome, contato, marketplace, link e dificuldade.
3. Aplicar os critérios abaixo e decidir.

**Entra se todos forem verdadeiros:**

- Vende em Mercado Livre, Shopee ou Amazon com vendas recorrentes.
- Aceita testar e medir, sem querer garantia de resultado.
- Quem fala é o dono ou decide.
- Tem acesso aos próprios custos.

**Não entra se:** exige ganho garantido, não compartilha custos ou quer apenas “subir anúncios” sem medir.

## Etapa 1: descoberta

**Entregável:** ficha do cliente de uma página. Conversa de cerca de 30 minutos, sempre no mesmo roteiro.

1. **Contexto:** o que vende, há quanto tempo, em quais canais.
2. **Números:** faturamento mensal, ticket médio e a margem que ele acha que tem.
3. **Dor:** o que mudou nos últimos 60 dias, o que já tentou e como mediu se funcionou.
4. **Objetivo:** que resultado em 90 dias seria bom para ele.
5. **Restrições:** estoque, equipe, caixa e prazo.

Pergunte sobre o passado, não sobre o futuro: o que ele fez, não o que ele faria. No fim, combine o prazo do Raio-X e a lista de dados que ele vai enviar.

## Etapa 2: coleta de dados

**Entregável:** um conjunto de dados por cliente, salvo com a data da coleta, para poder comparar nos ciclos seguintes.

| Fonte | O que coletar | Quem fornece |
| --- | --- | --- |
| Anúncios do cliente | Título, fotos, ficha técnica, preço, frete, vendas, nota | Coleta pública |
| Concorrentes (5 a 10 diretos) | Os mesmos campos, mais selo e posição na busca | Coleta pública |
| Reviews e perguntas | Texto, nota e data, do cliente e dos concorrentes | Coleta pública |
| Custos do cliente | Custo, comissão, frete, devolução e imposto por SKU | Cliente, em planilha |
| Vendas do cliente | Vendas por SKU nos últimos 90 dias | Cliente, exportação do marketplace |

Use a API oficial quando existir e confira os termos de uso de cada marketplace antes de automatizar a coleta. Sem os custos do cliente, o Raio-X não analisa margem e o relatório precisa dizer isso.

## Etapa 3: análise do Raio-X

**Entregável:** planilha ou notebook de análise, com os mesmos 6 passos para qualquer cliente.

1. **Limpar e padronizar:** unificar nomes, unidades e SKUs comparáveis.
2. **Posição de preço:** em que percentil o cliente está frente aos concorrentes, SKU a SKU.
3. **Margem por SKU**, quando houver custos:

```latex
\text{margem} = \text{preço} - \text{custo} - \text{comissão} - \text{frete} - \text{imposto} - \text{devolução esperada}
```

4. **Texto:** agrupar reviews negativas e perguntas dos compradores em temas (defeito, tamanho, prazo, dúvida recorrente) e contar a frequência de cada tema.
5. **Anúncio:** comparar título, fotos, ficha técnica, preço e promoção com os líderes da categoria.
6. **Priorizar:** pontuar cada oportunidade por impacto e esforço e escolher no máximo 3.

Regra de ouro: se um achado não tem dado por trás, ele não entra no relatório.

## Etapa 4: entrega e devolutiva

**Entregável:** relatório do Raio-X e uma reunião de cerca de 30 minutos. Prazo sugerido: até 5 dias úteis após receber os dados.

**Estrutura fixa do relatório:**

1. Resumo em 3 linhas.
2. Onde o cliente está frente ao mercado (preço, reputação, anúncio).
3. Oportunidades ordenadas por impacto e esforço.
4. As 3 ações recomendadas, cada uma com hipótese e métrica.
5. Limites da análise: o que não foi possível ver e por quê.

**Na reunião:** apresente, ouça as objeções e pergunte “o que faria sentido testar primeiro?”. Não venda na devolutiva: o Raio-X é de graça e a proposta vai por escrito no dia seguinte.

## Etapa 5: proposta do Plano Ciclo

**Entregável:** proposta escrita e aceite do cliente antes de qualquer execução.

- **Escopo:** as 3 ações do primeiro ciclo, com hipótese e métrica de cada uma.
- **Preço:** taxa fixa mensal mais parte variável sobre o ganho de margem medido, como o site descreve. Os valores ainda não estão definidos: fixe-os antes do primeiro cliente.
- **Linha de base:** período de referência (por exemplo, os últimos 90 dias), a definição de margem e quem fornece os dados.
- **Cálculo do ganho:** regra escrita de como o ganho é medido e o que é descontado (sazonalidade, promoção do marketplace, mudança de custo).
- **Duração e saída:** ciclos mensais, com revisão a cada 3 ciclos e possibilidade de encerrar com aviso prévio.
- **Dados e LGPD:** o que é coletado, onde fica e quando é apagado.

Pendência: o site mostra o CNPJ como “a ser incluído”. Regularize antes de cobrar, porque a parte formal da proposta depende disso.

## Etapa 6: ciclo mensal

**Entregável:** relatório de resultados e decisão do próximo ciclo, todo mês, no mesmo formato.

1. **Semana 1, coletar e planejar:** recoletar os dados, comparar com o mês anterior e fechar as hipóteses do ciclo.
2. **Semanas 2 e 3, executar:** aplicar as ações combinadas, sem mudar mais nada ao mesmo tempo.
3. **Semana 4, medir e decidir:** calcular o resultado contra a linha de base e decidir se mantém, ajusta ou descarta cada ação.
4. **Reunião de resultado:** mostrar o que funcionou, o que não funcionou e o plano do próximo ciclo.

Todo experimento entra na mesma tabela de controle:

| Hipótese | Métrica | Linha de base | Resultado | Decisão |
| --- | --- | --- | --- | --- |
| Exemplo: trocar a foto principal aumenta a conversão | Conversão do anúncio | 2,1% | A preencher | A preencher |

## Adaptação por tamanho do cliente

O processo é o mesmo; o que escala é a profundidade. Os números abaixo são um ponto de partida, para ajustar depois dos primeiros clientes.

| Porte | Raio-X | Concorrentes analisados | Ações por ciclo | Observação |
| --- | --- | --- | --- | --- |
| Pequeno | 1 categoria, 1 anúncio principal | 5 | 1 a 2 | Se o negócio não tem custos e processo organizados, comece pela estrutura (Easy Growth) antes do growth |
| Médio (público do site) | 1 a 2 categorias, anúncios principais | 5 a 10 | 3 | Processo completo, com margem por SKU |
| Grande | Todas as categorias relevantes, priorizadas por receita | 10 | 3 por categoria | Recoleta mais frequente e automação maior; divida em ciclos por categoria |

## Checklists, automação e métricas do processo

**Antes de entregar qualquer coisa ao cliente:**

- [ ] Toda afirmação tem dado de origem e data de coleta.
- [ ] Nenhuma promessa de ganho no texto.
- [ ] Máximo de 3 ações, cada uma com hipótese e métrica.
- [ ] Limites da análise descritos.
- [ ] Dados do cliente guardados só na pasta dele.

**O que automatizar (n8n e Python), depois de repetir o passo manualmente 3 vezes:** captura do lead e resposta automática, coleta e armazenamento dos dados, rascunho do relatório e recoleta mensal. **Sempre manual:** a triagem, o diagnóstico final e as reuniões.

**Métricas do seu processo:**

| Métrica | O que mostra |
| --- | --- |
| Lead para Raio-X entregue | Se a triagem e a descoberta funcionam |
| Raio-X para Plano Ciclo | Se o diagnóstico convence |
| Dias do dado ao relatório | Se o processo escala |
| Ganho de margem medido por cliente | Se você entrega valor |
| Clientes ativos após 3 ciclos | Se a relação se sustenta |
