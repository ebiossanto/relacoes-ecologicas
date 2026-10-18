# 3. Proposições, resultados demonstráveis e limites

Este documento separa resultados-padrão que podem ser provados de conjecturas de pesquisa.

## Proposição 1 — Exatidão do pushforward de distribuição
Se \(\mu_t\) é a distribuição de \(X_t\) e \(\nu_t=C_\#\mu_t\), então para todo observável macro \(g:\mathcal Y\to\mathbb R\),
\[
\mathbb E_{\nu_t}[g(Y)]=\mathbb E_{\mu_t}[g(C(X))].
\]
**Prova:** pela definição de pushforward, \(\nu_t(y)=\sum_{x:C(x)=y}\mu_t(x)\). Logo
\[
\sum_y\nu_t(y)g(y)=\sum_y\sum_{x:C(x)=y}\mu_t(x)g(y)
=\sum_x\mu_t(x)g(C(x)).
\]
Isso é exato, mas é uma identidade de distribuição instantânea, não prova fechamento dinâmico.

## Proposição 2 — Critério de lumpability forte
Para uma cadeia de Markov finita contínua, a agregação por \(C\) define uma cadeia de Markov com gerador independente do microestado inicial se, para cada bloco macro \(B\) e \(B'\), a soma das taxas de \(x\in B\) para estados em \(B'\) for constante em \(x\in B\). Nesse caso, essa soma é a taxa macro \(B\to B'\).

A prova é padrão: as taxas de saída agregadas são iguais para todos os estados de cada bloco; portanto o risco instantâneo de transição para cada bloco macro depende apenas do bloco atual. A formulação detalhada deve seguir um texto de cadeias de Markov, cuidando da convenção linha/coluna da matriz.

## Proposição 3 — Perda de irreversibilidade observável
Sob hipóteses de coarse-graining de processos estocásticos adequadas, a informação relativa entre distribuições de trajetórias diretas e reversas não aumenta sob um mapa determinístico de observação (desigualdade de processamento de dados). Portanto, a irreversibilidade inferida apenas a partir da trajetória agregada não pode exceder a informação de irreversibilidade da trajetória completa.

Atenção: traduzir essa afirmação em uma fórmula de taxa de produção de entropia exige definir processo estacionário, reversão temporal, observação e limites de tempo. Não aplicar sem essas hipóteses.

## Proposição 4 — Condição para preservar balanços agregados
Se uma quantidade \(q(x)\) é função apenas do estado macro, isto é, existe \(Q\) tal que \(q(x)=Q(C(x))\), então o valor instantâneo dessa quantidade é recuperável exatamente a partir do macroestado. Isso, isoladamente, não garante que sua derivada/fluxo seja determinada apenas por \(Y_t\); para fechamento do balanço dinâmico é necessário que o fluxo líquido condicionado ao macroestado seja função macro ou que as variáveis de fluxo relevantes sejam adicionadas.

## Teorema negativo — impossibilidade geral de fechamento sem hipóteses
Não existe garantia universal de que uma agregação arbitrária de um processo Markoviano produza outro processo Markoviano. Basta um bloco macro conter dois microestados com taxas agregadas de saída diferentes: o risco de sair do bloco depende do microestado oculto e, consequentemente, da história condicionada. Esse contraexemplo deve constar em qualquer artigo para evitar alegação excessiva.

## Conjectura de pesquisa A — fechamento ecológico adaptativo
Para uma classe delimitada de redes tróficas com taxas locais, heterogeneidade limitada e mistura suficientemente rápida dentro dos blocos macro, pode existir uma família de variáveis-resumo \(Z\) (correlações de pares, reservas metabólicas, fluxos ou variáveis ambientais) tal que a dinâmica de \((Y,Z)\) seja aproximada por um processo Markoviano com erro controlável.

Rota de prova:
1. declarar a classe de geradores;
2. provar mistura/relaxação rápida dentro de cada fibra;
3. limitar a discrepância entre distribuição condicional micro e a distribuição de referência;
4. derivar limite para erro no gerador macro;
5. validar a escala do limite numericamente.

## Conjectura B — consistência aproximada entre escalas
Se a redução mantém um conjunto suficiente de observáveis de balanço e um núcleo de memória aproximado, duas rotas de agregação para a mesma escala final podem ter discrepância limitada:
\[
d(\mathcal R_{C_2}(\mathcal R_{C_1}(L)),\mathcal R_{C_2\circ C_1}(L))\le \epsilon.
\]
A métrica \(d\), a classe de modelos e as condições para \(\epsilon\) ainda precisam ser definidas. Não é um teorema nesta versão.

## Conjectura C — certificado de irreversibilidade oculta
Para modelos finitos com taxas conhecidas, o conjunto de correntes microscópicas compatíveis com uma trajetória macro pode gerar limites superior e inferior para a produção de entropia. O objetivo é calcular esse intervalo por otimização convexa ou enumeração em modelos pequenos. É provável que o limite dependa fortemente da informação sobre canais, balanços e taxas.

## O que não está provado
- que ORE-F seja original em relação a toda a literatura;
- que exista um operador único e canônico para todos os ecossistemas;
- que toda informação termodinâmica possa ser preservada em um espaço macro menor;
- que a produção de entropia ecológica tenha uma definição universal independente do modelo;
- que o procedimento funcione melhor em dados reais;
- que uma analogia organísmica implique que ecossistemas sejam organismos individuais.

## Critério de rigor
Cada resultado futuro deve receber um rótulo: **teorema**, **proposição sob hipóteses**, **resultado numérico**, **conjectura**, **interpretação** ou **metáfora**. Nenhum resultado numérico deve ser descrito como prova geral.
