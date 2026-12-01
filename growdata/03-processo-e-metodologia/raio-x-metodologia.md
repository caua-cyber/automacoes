# Raio X Grodata — Metodologia padrão do diagnóstico

2026-11-25 · @Caua

## Resumo

O Raio X da Categoria é um diagnóstico gratuito, entregue em até 5 dias úteis após a chegada dos dados, que termina em no máximo 3 ações priorizadas para o vendedor de marketplace vender mais e proteger a margem. Todo Raio X segue o mesmo roteiro, as mesmas variáveis e a mesma régua, para qualquer cliente e de qualquer tamanho.

Este doc detalha as etapas 2, 3 e 4 do [Processo padrão Grodata](https://claude.ai/artifact/NCj2nLuxf6c7K8Gs1TiTdt): coleta, análise e entrega. As regras de lá continuam valendo aqui.

**Regra de ouro:** todo achado precisa ter um dado por trás e mexer em uma variável da árvore de receita (visitas, conversão, ticket médio ou margem). Só vira ação o achado que tiver métrica, linha de base e impacto estimado em R$. Achado que não mexe em nenhuma delas não entra no relatório.

**O que o cliente recebe**

- Índice de Saúde Grodata, de 0 a 100, com semáforo por pilar.
- Panorama da categoria e comparação com 5 a 10 concorrentes diretos.
- O que os compradores elogiam, reclamam e perguntam.
- No máximo 3 ações priorizadas por impacto e esforço, cada uma com hipótese, métrica e estimativa em faixa de R$ por mês.
- A recomendação do próximo passo, que é o Plano Ciclo.

**O que o Raio X não promete:** venda garantida, posição no ranking ou percentual fixo de crescimento. O impacto é uma hipótese até ser medido antes e depois, como o próprio site já diz.

**Base:** dados públicos da categoria e o que o cliente compartilhar por relatório exportado ou planilha, sem pedir senha.

## Passo a passo

O Raio X tem 9 passos fixos e cabe em até 5 dias úteis contados da chegada dos dados (D1 a D5). Os tempos são estimativas para o trabalho manual: meça os 3 primeiros Raio X e ajuste.

1. **Recorte (na descoberta, antes do D1).** Fechar marketplace, categoria, anúncios foco, objetivo principal (vender mais ou proteger margem) e a margem mínima que o cliente aceita. Entregável: recorte escrito na ficha do cliente.
2. **Coleta (D1, cerca de 3 h).** Preencher a base padrão com as variáveis deste doc, do cliente e de 5 a 10 concorrentes diretos. Entregável: base salva com a data da coleta.
3. **Limpeza (D1, cerca de 1 h).** Padronizar nomes, unidades e SKUs comparáveis e marcar o que faltou. Entregável: base limpa e lista de lacunas.
4. **Análises (D2 e D3, cerca de 4 h).** Rodar as 7 análises padrão, sempre na mesma ordem. Entregável: planilha ou notebook com uma aba por análise.
5. **Pontuação (D3, cerca de 30 min).** Aplicar a régua do Índice de Saúde a cada pilar. Entregável: nota por pilar, nota geral e cobertura dos dados.
6. **Ações (D4, cerca de 2 h).** Transformar achados em oportunidades, estimar impacto em R$ e esforço e escolher no máximo 3. Entregável: uma ficha por ação.
7. **Relatório (D4, cerca de 2 h).** Montar no modelo fixo, em linguagem de dono. Entregável: relatório em PDF.
8. **Revisão (D5, cerca de 30 min).** Passar o checklist de qualidade e refazer todas as contas. Entregável: checklist marcado.
9. **Devolutiva (até D5, 30 min).** Apresentar, ouvir objeções e perguntar o que faz sentido testar primeiro. A proposta vai por escrito no dia seguinte. Entregável: decisão do cliente registrada.

São cerca de 13,5 horas de trabalho manual por Raio X, e esse é o número que a automação precisa derrubar. Se a agenda apertar, aumente o prazo no recorte e nunca corte a revisão.

## Coleta

O que o Raio X pode afirmar depende do nível de dados recebido, por isso o nível é anotado no recorte e aparece no relatório.

| Nível | O que entra | O que libera |
| --- | --- | --- |
| 1. Público | Anúncios do cliente e dos concorrentes: preço, frete, fotos, ficha, nota, avaliações, perguntas, reputação visível e posição na busca | Panorama, preço, anúncio, voz do cliente e reputação |
| 2. Planilha do cliente | Custo, imposto, comissão, frete e devolução por SKU; vendas por SKU dos últimos 90 dias; margem mínima | Margem por SKU, curva ABC e impacto em R$ |
| 3. Relatórios do painel | Visitas por anúncio; gasto e vendas de ads; métricas de reputação | Funil do anúncio e retorno dos ads |

Sem o nível 2, o impacto sai em % e o relatório avisa que a conta em R$ depende dos custos do cliente.

**Como escolher os concorrentes (sempre igual)**

1. Buscar no marketplace os 3 termos que o comprador usaria para achar o produto do cliente.
2. Separar anúncios do mesmo produto ou de substituto direto, com vendas recentes.
3. Ficar com 5 a 10: pelo menos 2 líderes da categoria e 2 com preço parecido com o do cliente.
4. Registrar link, data e se o anúncio aparecia como patrocinado.

**O que pedir ao cliente**

- Relatório de vendas dos últimos 90 dias, exportado do marketplace.
- Custo unitário e imposto de cada SKU do recorte.
- Gasto e vendas com ads nos últimos 90 dias, se ele anuncia.
- Visitas por anúncio, se o painel mostrar.
- Margem mínima aceita e restrições de estoque ou caixa.
- Autorização por escrito para usar esses dados no diagnóstico.

**Segurança e LGPD**

- Nunca pedir senha: só arquivos exportados ou acesso de leitura que o próprio cliente liberar.
- Apagar nome, CPF, endereço e telefone de compradores assim que o arquivo chegar, porque o Raio X não usa esses dados.
- Uma pasta por cliente, no padrão cliente_marketplace_AAAA-MM-DD.
- Se o cliente não fechar o Plano Ciclo, apagar os dados dele em até 30 dias após a devolutiva.

## Variáveis padrão

Toda variável do Raio X pendura em um galho da árvore de receita e margem; a que não pendura não é coletada. As de nível 1 são obrigatórias em todo Raio X, e as de níveis 2 e 3 entram quando o cliente manda os dados.

> **Diagrama: árvore de receita e margem do Raio X (4 galhos)**
> *Cada variável chega à margem por visitas, conversão, ticket ou custos. Os códigos são os da tabela abaixo.*
>
> - **Margem de contribuição** (G1 Margem por SKU · G2 Curva ABC) = **Faturamento** − **Custos variáveis**
> - **Faturamento** (R$ por mês) = **Visitas** × **Conversão** × **Ticket médio**
>   - **Visitas:** V1 Posição na busca · V2 Título · V3 Ficha · V4 Visitas · V5 Ads · G5 Ruptura
>   - **Conversão:** Oferta (C1 Conversão · C2 Preço · C3 Fotos · C4 Entrega · C5 Perguntas sem resposta); Confiança (R1 Nota · R2 Avaliações · R3 Reclamações · R4 Reputação da conta)
>   - **Ticket médio:** T1 Ticket · T2 Itens por pedido · T3 Kits
> - **Custos variáveis** (R$ por mês): produto + comissão + frete + imposto + devoluções (G4) + ads (G3)

M1 a M3 descrevem o mercado e dão a referência dos critérios; não entram na conta.

| Código | Variável | Como medir | Nível |
| --- | --- | --- | --- |
| M1 | Faixa de preço da categoria | Mínimo, mediana e máximo do preço final dos concorrentes, com frete | 1 |
| M2 | Concentração | Vendas visíveis dos 3 maiores ÷ vendas visíveis de todos os concorrentes | 1 |
| M3 | Sazonalidade | Interesse de busca do termo principal nos últimos 12 meses (Google Trends) | 1 |
| V1 | Posição na busca | Posição do anúncio nos 3 termos principais; fora da 1ª página conta como sem posição | 1 |
| V2 | Título | Quantos destes 4 itens ele tem: termo principal, marca, modelo e atributo-chave | 1 |
| V3 | Ficha técnica | Atributos preenchidos ÷ atributos preenchidos pelo líder | 1 |
| V4 | Visitas | Visitas por anúncio nos últimos 90 dias | 3 |
| V5 | Dependência de ads | Vendas via ads ÷ vendas totais | 3 |
| C1 | Taxa de conversão | Vendas ÷ visitas do anúncio | 3 |
| C2 | Posição de preço | Percentil do preço final do cliente entre os concorrentes | 1 |
| C3 | Fotos e vídeo | Número de fotos e se tem vídeo, contra a mediana dos concorrentes | 1 |
| C4 | Entrega | Modalidade de envio e prazo exibido, contra os concorrentes | 1 |
| C5 | Perguntas sem resposta | Perguntas sem resposta ÷ perguntas visíveis | 1 |
| R1 | Nota do anúncio | Nota média, contra a mediana dos concorrentes | 1 |
| R2 | Volume de avaliações | Avaliações do cliente ÷ mediana dos concorrentes | 1 |
| R3 | Reclamações por tema | % das avaliações negativas em cada tema (defeito, tamanho, prazo e outros) | 1 |
| R4 | Reputação da conta | Cor ou nível no marketplace e as métricas que o definem | 1 e 3 |
| T1 | Ticket médio | Faturamento ÷ pedidos | 2 |
| T2 | Itens por pedido | Unidades vendidas ÷ pedidos | 2 |
| T3 | Kits e variações | Se oferece kit, combo ou variação que os concorrentes vendem | 1 |
| G1 | Margem de contribuição | Fórmula abaixo, por SKU, em R$ e em % do preço | 2 |
| G2 | Curva ABC | Participação de cada SKU no faturamento e na margem | 2 |
| G3 | ACOS | Gasto em ads ÷ faturamento vindo de ads | 3 |
| G4 | Devoluções e cancelamentos | Pedidos devolvidos ou cancelados ÷ pedidos | 2 |
| G5 | Ruptura | Dias sem estoque nos últimos 90 dias | 2 |

Letras do código: M mercado, V visitas, C conversão pela oferta, R conversão pela confiança, T ticket e G margem. As duas contas que amarram tudo:

```latex
\text{Faturamento} = \text{Visitas} \times \text{Conversão} \times \text{Ticket médio}
```

```latex
\text{Margem de contribuição} = \text{preço} - \text{custo} - \text{comissão} - \text{frete} - \text{imposto} - \text{devolução esperada} - \text{ads por unidade}
```

O ACOS de equilíbrio é a margem de contribuição antes dos ads, em %. Se o ACOS passar dele, cada venda feita por ads dá prejuízo.

## Tipos de análise

São 7 análises fixas, sempre nesta ordem, e cada uma responde a uma pergunta que o dono faria. A análise que não tiver dados para rodar vira "não avaliada" e vai para os limites do relatório.

| Análise | Pergunta que responde | Como fazer |
| --- | --- | --- |
| 1. Panorama da categoria | Esse mercado cresce e quem manda nele? | Faixa de preço, concentração e sazonalidade (M1 a M3); descrever os líderes em 3 linhas |
| 2. Posição de preço | Estou caro, barato ou no lugar certo? | Percentil do preço final (C2) e distribuição dos preços, com a mediana e os líderes marcados |
| 3. Comparação de anúncio | Por que o comprador escolhe o concorrente? | Matriz cliente × concorrentes com V1 a V3, C3, C4 e T3, marcando cada atributo acima ou abaixo da mediana |
| 4. Voz do cliente | O que o comprador elogia, reclama e pergunta? | Classificar avaliações negativas e perguntas em temas e contar a frequência de cada um (R3 e C5), do cliente e dos concorrentes |
| 5. Confiança e reputação | O comprador confia em mim tanto quanto no líder? | Nota, volume de avaliações e reputação da conta (R1, R2 e R4), contra os concorrentes e a régua oficial do marketplace |
| 6. Margem e mix | Onde ganho e onde perco dinheiro? | Margem por SKU, curva ABC de faturamento e de margem, ACOS contra o equilíbrio e devoluções (G1 a G4) |
| 7. Funil do anúncio | Falta visita ou falta venda? | Visitas, conversão e dependência de ads por anúncio (V4, V5 e C1), comparando os anúncios do próprio cliente |

A análise 7 decide onde atacar primeiro. Visita baixa com conversão boa pede visibilidade: título, ficha e ads. Visita alta com conversão baixa pede oferta: preço, fotos, frete e avaliações.

Na análise 6, procure primeiro o SKU que vende muito e dá margem baixa ou negativa: é o achado que responde direto a quem diz que vende bem e não sobra dinheiro.

Na análise 4, a IA pode classificar os textos, mas confira 20 exemplos à mão antes de usar as contagens. As demais rodam em planilha ou em pandas, com o mesmo modelo para todo cliente.

## Índice de Saúde Grodata

O índice dá uma nota de 0 a 100 em 4 pilares de 25 pontos, com a mesma régua para todo cliente. Esta é a versão 1: revise as faixas depois dos 10 primeiros Raio X.

Cada critério vale 2, 1 ou 0 pontos. A referência é a mediana dos concorrentes coletados, a régua oficial do marketplace ou a margem mínima do cliente.

| Pilar | Critério | 2 pontos | 1 ponto | 0 ponto |
| --- | --- | --- | --- | --- |
| Visibilidade | V1 Posição na busca | 1ª página nos 3 termos | 1ª página em 1 ou 2 termos | Fora da 1ª página |
| Visibilidade | V2 Título | Tem os 4 itens | Tem 3 | Tem 2 ou menos |
| Visibilidade | V3 Ficha técnica | 90% ou mais do líder | De 70% a 89% | Menos de 70% |
| Oferta | C2 Preço final | Até a mediana | Até o percentil 75 | Acima do percentil 75 |
| Oferta | C3 Fotos e vídeo | Fotos na mediana ou acima, com vídeo | Fotos na mediana ou acima, sem vídeo | Fotos abaixo da mediana |
| Oferta | C4 Entrega | Prazo igual ou menor que o do líder | Até 2 dias a mais | Mais de 2 dias a mais |
| Oferta | T3 Kits e variações | Tem o que os líderes têm | Tem parte | Não tem |
| Confiança | R1 Nota | Na mediana ou acima | Até 0,2 abaixo | Mais de 0,2 abaixo |
| Confiança | R2 Volume de avaliações | Na mediana ou acima | De 50% a 99% da mediana | Menos de 50% |
| Confiança | R3 Avaliações de 1 e 2 estrelas | % na mediana ou abaixo | Até 1,5 vez a mediana | Mais de 1,5 vez |
| Confiança | R4 Reputação da conta | Melhor faixa da régua oficial | Faixa intermediária | Faixa de alerta |
| Confiança | C5 Perguntas sem resposta | Nenhuma | Até 10% | Mais de 10% |
| Margem | G1 Margem do recorte | Na margem mínima ou acima | Positiva, abaixo da mínima | Negativa |
| Margem | G2 Faturamento com margem negativa | 0% | Até 10% | Mais de 10% |
| Margem | G3 ACOS | Até 80% do equilíbrio | De 80% a 100% | Acima do equilíbrio |
| Margem | G5 Ruptura na curva A | Nenhum dia | De 1 a 7 dias | Mais de 7 dias |

A margem do recorte é a média das margens dos SKUs, ponderada pelo faturamento de cada um.

**Como calcular**

1. Nota do pilar = pontos obtidos ÷ pontos possíveis × 25. Critério sem dado sai da conta.
2. Índice = soma dos pilares. Se um pilar ficou sem dados, some os outros e reescale para 100.
3. O relatório mostra a cobertura: critérios avaliados ÷ 16.

Exemplo: Visibilidade com 2 + 1 + 1 = 4 de 6 pontos dá 4 ÷ 6 × 25 = 16,7 pontos, ou 67% do pilar.

**Semáforo**

- Pilar: verde com 75% ou mais dos pontos, amarelo de 50% a 74% e vermelho abaixo de 50%.
- Índice: saudável de 75 a 100, atenção de 50 a 74 e crítico abaixo de 50.

## Do achado à ação

Cada ação nasce de um achado com dado, mexe em uma variável da árvore e chega ao relatório com impacto em R$ e esforço; entram no máximo 3. O resto vai para um anexo de ajustes menores.

**Como chegar às 3 ações**

1. Listar os achados: todo critério do índice com 0 ponto e toda diferença grande que as análises mostraram.
2. Ligar cada achado a um galho da árvore (visitas, conversão, ticket ou margem). Achado sem galho sai.
3. Estimar o impacto com a regra abaixo, em faturamento e em margem.
4. Medir o esforço e posicionar o achado na matriz impacto × esforço.
5. Escolher até 3, começando por "Fazer já". No empate, vence a maior confiança: dado do próprio cliente, depois comparação com concorrentes, por último suposição.
6. Preencher a ficha de cada ação.

**Regra de impacto (sempre conservadora)**

A referência é o líder, a mediana dos concorrentes ou o melhor anúncio do próprio cliente. O cenário conservador supõe fechar 25% da distância até ela; o provável, 50%. Para conversão, use o melhor anúncio do próprio cliente, porque a dos concorrentes não é pública.

```latex
\text{variável nova} = \text{atual} + p \times (\text{referência} - \text{atual}), \quad p = 0{,}25 \text{ ou } 0{,}50
```

```latex
\Delta\text{Faturamento} = \text{Faturamento atual} \times \left(\frac{\text{variável nova}}{\text{atual}} - 1\right)
```

```latex
\Delta\text{Margem} = \Delta\text{Faturamento} \times \text{margem de contribuição (\%)}
```

Mudança de preço segue outra conta: no conservador, o volume cai na mesma proporção do aumento; no provável, metade disso. Ações no mesmo anúncio não se somam, porque disputam o mesmo ganho.

Impacto alto = ganho provável de 5% ou mais da margem mensal do recorte (ou do faturamento, sem dados de nível 2). Esforço baixo = até 1 dia de trabalho, sem custo extra e sem depender de terceiros.

> **Diagrama: matriz impacto × esforço (4 quadrantes)**
> *Comece pelo impacto alto com esforço baixo. Impacto alto: ganho provável de 5% ou mais da margem mensal do recorte. Esforço baixo: até 1 dia, sem custo extra e sem terceiros; esforço alto: mais de 1 dia, com custo ou terceiros.*
>
> | | Esforço baixo | Esforço alto |
> | --- | --- | --- |
> | **Impacto alto** | **Fazer já** — entra primeiro nas 3 ações | **Planejar** — entra se sobrar vaga nas 3; senão, vira projeto do Plano Ciclo |
> | **Impacto baixo** | **Ajuste rápido** — vai para o anexo de ajustes menores | **Descartar** — não entra no relatório |

Cada achado cai em um quadrante; as 3 ações saem de "Fazer já" e, se sobrar vaga, de "Planejar".

**Ficha da ação**

| Campo | Exemplo ilustrativo (números fictícios) |
| --- | --- |
| Achado | 22% das avaliações negativas do anúncio A falam de tamanho, e 4 de 6 concorrentes mostram tabela de medidas |
| Galho e variável | Conversão (C1), com efeito em devoluções (G4) |
| Hipótese | Se a 2ª foto e a descrição trouxerem a tabela de medidas, a conversão sobe e as devoluções por tamanho caem |
| Ação | Criar a foto com medidas e reescrever o 1º parágrafo da descrição; quem faz: o cliente |
| Métrica e linha de base | Conversão do anúncio A: 1,5% nos últimos 90 dias, com 10.000 visitas/mês, ticket de R$ 90, faturamento de R$ 13.500/mês e margem de 18% |
| Impacto estimado | Referência: 2,4%, o melhor anúncio do cliente. A conversão vai a 1,73% (conservador) ou 1,95% (provável): +R$ 2.025 a +R$ 4.050/mês de faturamento e +R$ 364,50 a +R$ 729/mês de margem |
| Esforço | Cerca de 2 horas, sem custo: baixo |
| Como medir | 30 dias depois contra os 90 dias anteriores, sem mexer em preço nem em ads no período |
| Decisão no fim do ciclo | Manter, ajustar ou encerrar, registrada na tabela de controle do Plano Ciclo |

## Estrutura do relatório

Todo relatório tem as mesmas 7 partes, na mesma ordem, e o resumo cabe na primeira página. As partes 1 a 5 são as do processo padrão; a capa e o próximo passo fecham o formato.

| Parte | O que entra |
| --- | --- |
| Capa | Cliente, marketplace, categoria, anúncios do recorte, nível de dados e data da coleta |
| 1. Resumo | Em 3 linhas: índice e semáforo, o maior problema e a ação nº 1 com impacto provável em R$/mês |
| 2. Onde você está | Nota por pilar, panorama da categoria, quadro você × concorrentes e as 3 reclamações e dúvidas mais comuns |
| 3. Oportunidades | Todos os achados na matriz impacto × esforço |
| 4. As 3 ações | Uma ficha por ação, no formato da seção anterior |
| 5. Limites | Nível de dados, cobertura do índice, análises não avaliadas e premissas das estimativas |
| Próximo passo | Qual ação testar primeiro e como medir o resultado em 30 dias |

**3 gráficos fixos**

- Barras do índice por pilar, nas cores do semáforo.
- Distribuição de preços da categoria, com o cliente e a mediana marcados.
- Matriz impacto × esforço com os achados.

**Regras de escrita**

- Linguagem de dono: termo técnico só com explicação ao lado, como "ACOS (quanto do faturamento dos ads vai embora em custo de ads)".
- Todo número com fonte e data: link, print ou tabela no anexo.
- Impacto sempre em faixa, do conservador ao provável, em faturamento e em margem.
- Frase fixa no fim do resumo: "As estimativas são hipóteses baseadas nos dados de [data]. O resultado só existe depois de testado e medido."
- Anexos: base de dados, prints dos concorrentes e lista de ajustes menores.

## Adaptação por porte e canal

O porte muda o tamanho do recorte e o canal muda a fonte de algumas variáveis; os 9 passos, os 4 pilares e o relatório ficam iguais. O número de concorrentes e de ações por porte segue a tabela do processo padrão.

- **Pequeno:** sem custos organizados, o pilar Margem fica "não avaliado" e a primeira ação recomendada passa a ser montar o custo por SKU. É o Easy Growth, antes do growth.
- **Médio:** processo completo; com 2 categorias, um índice por categoria.
- **Grande:** um Raio X por categoria, na ordem do faturamento. Para uma nota única, use a média dos índices ponderada pelo faturamento de cada categoria.
- **Mais de um marketplace:** um Raio X por canal, porque concorrentes, réguas e taxas mudam.
- **Vendas mostradas em faixas:** quando o marketplace mostra vendas por faixa, use o limite inferior e marque o dado como aproximado.
- **Reputação (R4):** cada canal tem sua régua oficial, resumida em Referências. Confira sempre no painel do cliente, porque as réguas mudam.

## Qualidade, promessas e acompanhamento

Nenhum Raio X sai sem passar pelo checklist, e todo Raio X entregue ganha medição em 30, 60 e 90 dias, porque é isso que vira case.

**Checklist antes de enviar**

- [ ] Capa com recorte, nível de dados, cobertura do índice e data da coleta.
- [ ] Todo número com fonte e data.
- [ ] Contas feitas por fórmula na planilha ou no notebook e conferidas uma segunda vez.
- [ ] No máximo 3 ações, cada uma com galho, hipótese, métrica, linha de base e impacto em faixa.
- [ ] Nenhuma promessa de ganho, e a frase fixa no resumo.
- [ ] Dados pessoais de compradores apagados.
- [ ] O resumo, lido em voz alta, faz sentido para um dono em 1 minuto.

**O que nunca dizer**

| Em vez de | Diga |
| --- | --- |
| "Vou aumentar suas vendas em 30%" | "Se a conversão chegar perto do seu melhor anúncio, o ganho provável fica entre R$ X e R$ Y por mês. Vamos medir." |
| "Seu anúncio vai para o topo" | "Vamos acompanhar a posição nos 3 termos principais antes e depois." |
| "Garantido" ou "com certeza" | "Estimativa", "hipótese" e "vamos testar" |

**Acompanhamento depois da devolutiva**

1. **D+30:** pedir os mesmos números da linha de base e registrar o resultado de cada ação na tabela de controle. Se o cliente não aplicou nada, registre também: isso diz algo sobre a sua oferta.
2. **D+60:** medir de novo e, se o ganho apareceu, pedir autorização para usar o caso, com nome ou anônimo.
3. **D+90:** recoletar os dados públicos e recalcular o índice para mostrar a evolução.

Compare o ganho medido com a faixa estimada. Se ele cair fora da faixa em 3 Raio X seguidos, revise os 25% e 50% da regra de impacto.

## Referências

As réguas de reputação mudam sem aviso, então a fonte final é sempre o painel do cliente no dia da coleta. A tabela abaixo, consultada em 25/11/2026, é o ponto de partida para pontuar o critério R4.

| Canal | O que define a régua | 2 pontos | 1 ponto | 0 ponto |
| --- | --- | --- | --- | --- |
| [Mercado Livre](https://ecommercenapratica.com/?p=18745) | Reclamações, vendas canceladas pelo vendedor e envios atrasados; a pior das três define a cor | Verde: até 2%, 1,5% e 10% | Amarelo: até 4,5%, 3,5% e 18% | Laranja ou vermelho |
| [Shopee](https://upseller.com/pt/blog-article-946) | Pontos de penalidade do trimestre, em Desempenho da Conta | 0 ponto | 1 ou 2 pontos, só alerta | 3 pontos ou mais, com restrições |
| [Amazon](https://gosmarter.com.br/?p=14673) | Defeito do pedido, envio atrasado e cancelamento antes do envio | As 3 dentro da meta: abaixo de 1%, 4% e 2,5% | 1 fora da meta | 2 ou mais fora da meta |

No Mercado Livre, o termômetro só aparece depois de 10 vendas concluídas; antes disso, R4 fica sem dado. As três fontes são blogs do setor, não páginas oficiais, e as páginas oficiais não abriram na consulta.

**Fontes**

- [Site da Grodata](https://growdata.com.br): promessa do Raio-X da Categoria e do Plano Ciclo.
- [Processo padrão Grodata: do lead ao ciclo mensal](https://claude.ai/artifact/NCj2nLuxf6c7K8Gs1TiTdt).
- [Reputação no Mercado Livre](https://ecommercenapratica.com/?p=18745), E-commerce na Prática, atualizado em 19/11/2025.
- [Pontos de penalidade da Shopee](https://upseller.com/pt/blog-article-946), UpSeller, atualizado em 23/11/2026.
- [Saúde da conta na Amazon](https://gosmarter.com.br/?p=14673), GoSmarter, 23/09/2026.
