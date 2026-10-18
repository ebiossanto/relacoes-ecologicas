# Linhas e Questões de Pesquisa — Programa de Ecologia Teórica e Desenvolvimento de Sistemas Ecológicos

> **Documento P02** · versão 1.0 · 18/10/2026
> Complementa `P01_COMPENDIO_EQUACOES.md` (equações) e `P00_PROGRAMA-MESTRE.md` (análise do corpus).
> Referência de notação: **[T]** teorema · **[H]** hipótese · **[C]** conjectura · **[A]** aberta · **[N]** numérico.

---

## 0. Questão mestra

Todas as linhas derivam de uma única pergunta, formulada de modo a ser **defensável** (não é "a natureza maximiza potência", que é falsificável por contraexemplos conhecidos):

> **Sob quais condições uma rede ecológica aberta, sujeita a balanços de matéria, energia, manutenção, competição e perturbações, desenvolve uma dinâmica adaptativa que aumenta uma potência útil bem definida sem destruir viabilidade, diversidade e resiliência?**

A mudança em relação ao enunciado clássico é decisiva: em vez de um princípio universal, busca-se um **teorema condicional de auto-organização energética**.

### 0.1 Os cinco corolários que organizam o programa

| # | Corolário | Evidência atual no corpus | Linha |
|---|---|---|---|
| C1 | Potência e eficiência são critérios de seleção diferentes | Teorema 1 **[T]**, verificado | L2 |
| C2 | Máxima potência ≠ máxima dissipação: há custo de manutenção e adaptação | balanço $P_{cap}=P_{use}+P_{maint}+P_{adapt}+D$ **[D]** | L1 |
| C3 | O que a seleção maximiza é potência **reprodutivamente convertida** ($\eta P/c$), não potência bruta | replicador derivado de balanços **[T]** | L2 |
| C4 | A estrutura da rede é parte do estado, não um suporte fixo | tensor $K$ **[H]** + OTRA-V **[C]** | L3 |
| C5 | Maximizar potência e maximizar tolerância ambiental são otimizações **distintas**, com configurações ótimas diferentes | fronteira de Pareto **[C]** | L1 |

---

## 1. Ordenação e dependências entre as linhas

```
            L2  Fundamentos (definir P_use; derivar H4)
             |
             v
 L4  Escala   L1  Núcleo OTRA-V  <----------+
 (ORE-F)      |                             |
    |         v                             |
    |        L3  Estrutura como estado -----+
    |         |      (transformidade endógena)
    v         v
        L5  Ancoragem empírica
        (dados, índices, calibração)

 L6  Limites formais  ——  paralela, sem dependência das demais
```

**Ordem de execução recomendada:** L2 → L1 → (L4 ∥ L3) → L5 · L6 em paralelo contínuo.

**Justificativa da ordem:**
1. **L2 primeiro** porque nada do programa funciona sem uma definição operacional de "potência útil" que sobreviva à crítica de que dissipação ≠ potência útil. É a peça que faltava no documento `01_formulacao_variacional_MPP.md`.
2. **L1 em seguida** porque é o núcleo teórico original: converte o protótipo heurístico (OTRA) em operador com restrições físicas e enuncia o teorema-alvo.
3. **L3 e L4 em paralelo** porque atacam o mesmo problema por lados diferentes: L3 torna os *coeficientes* endógenos; L4 torna a *agregação* controlada. Ambas convergem em L5.
4. **L5 por último** porque depende de modelos já fechados para ter o que calibrar.
5. **L6 à parte** — estuda os limites da formalização, não o conteúdo ecológico. Seu resultado é um **mapa de fronteira**: até onde a dedução chega, e onde começam as barreiras de complexidade.

---

## 2. Questões de pesquisa, ordenadas

> Cada questão recebeu um código **Qn**. A ordem é de **dependência lógica**, não de importância.

### Bloco I — Definições e fundamentos (pré-requisito de tudo)

**Q1 [L2]** Existe uma definição de *potência útil* $P_{use}$, dimensionalmente consistente e distinguível de dissipação $D$, manutenção $P_{maint}$ e custo de adaptação $P_{adapt}$, que seja mensurável a partir de fluxos ecológicos observáveis?
→ *Se a resposta for não, todo o programa colapsa. É a questão de maior risco do programa.*

**Q2 [L2]** A hipótese de reinvestimento (H4) pode ser derivada de balanços explícitos de massa-energia com competição, em vez de postulada? Sob quais condições o replicador emerge, e sob quais condições ele **falha**?

**Q3 [L2]** Quais são as condições exatas de validade do MPP? A literatura aponta ambientes limitados por *rendimento* (não por taxa) como contraexemplo. É possível caracterizar essa fronteira analiticamente?

### Bloco II — Adaptação com restrições (núcleo teórico)

**Q4 [L1]** O funcional $\mathcal J=P_{use}-C_{maint}-C_{adapt}-\mu R_{bal}+\rho\mathcal R$, com dinâmica projetada sobre o cone tangente, garante monotonicidade $d\widehat{\mathcal J}/dt\ge0$ e convergência aos pontos estacionários de KKT?

**Q5 [L1]** Como a intensidade de perturbação ambiental $\sigma$ desloca o ótimo arquitetural $A^\star(\sigma)$? A correção é de ordem $\sigma^2$ (previsão do teorema-alvo) ou de ordem superior?

**Q6 [L1]** Existe uma fronteira de Pareto potência–resiliência estável, e o peso ótimo $\rho^\star(\sigma)$ cresce com $\sigma$? ($H_1$) Ou é constante ($H_0$)? Ou tem máximo antes do colapso ($H_2$)?

**Q7 [L1]** Qual é $\sigma_c^\star$, a maior intensidade de perturbação suportável por alguma configuração admissível? A arquitetura de máxima potência $A_P^\star$ e a de máxima tolerância $A_R^\star$ são distintas, e por quanto?

### Bloco III — Estrutura como estado

**Q8 [L3]** A transformidade $\tau$ pode ser promovida a operador dinâmico endógeno, fechando o laço $\tau\to B(\tau)\to W\to C\to B$? O critério $\rho(B+\mathcal D)<1$ é verificável em redes reais?

**Q9 [L3]** Sob quais condições a adaptação $\tau\to B(\tau)\to W\to C\to B$ é uma **dinâmica gradiente**, ligando-se assim a L1 e ao princípio de máxima potência?

**Q10 [L3]** A hipótese de posto baixo do tensor $K$ ($O(rn)$ parâmetros em vez de $O(n^3)$) é identificável estatisticamente a partir de séries de fluxos?

### Bloco IV — Mudança de escala

**Q11 [L4]** Para uma classe declarada de redes tróficas, existe uma família de variáveis-resumo $Z$ (correlações de pares, reservas metabólicas, fluxos) tal que $(Y,Z)$ é aproximadamente Markoviano com erro controlável?

**Q12 [L4]** Qual é o intervalo $[\,\underline{\dot S},\overline{\dot S}\,]$ de produção de entropia compatível com uma trajetória macro observada? O **certificado de irreversibilidade oculta** $\Delta_{hid}$ é computável por otimização convexa?

**Q13 [L4]** Duas rotas de agregação para a mesma escala final divergem quanto? $\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne\mathcal R_{C_2\circ C_1}$ — e que variáveis-resumo tornam a composição aproximadamente consistente?

### Bloco V — Ancoragem empírica

**Q14 [L5]** As hipóteses $dA/dt>0$ (ascendência), $dTST/dt>0$ (throughflow) e $dEx_{eco}/dt>0$ (eco-exergia) são simultaneamente verificáveis em séries temporais de redes tróficas publicadas? Em quais elas falham?

**Q15 [L5]** O modelo com $K\ne0$ (transformidade endógena) reduz o erro de previsão de $\tau$ frente ao modelo linear, com penalização AIC/BIC?

**Q16 [L5]** $\rho^\star(\sigma)$ é estimável a partir de dados empíricos de perturbação, ou só é acessível via simulação?

### Bloco VI — Limites da formalização

**Q17 [L6]** Qual é o crescimento do menor certificado formal que demonstra que um sistema dinâmico $\mathcal D_n$ não possui órbitas de período $N(n)$? (Eixo B: complexidade de provas.)

**Q18 [L6]** Existem propriedades de atração cuja função de Lyapunov é demonstrável em $T^2_2$ mas não em $T^1_2$? A pergunta é atacada primeiro pela rota condicional: *"se uma família dinâmica admite provas uniformes em $T^1_2$, então certa família de tautologias tem provas curtas"*. (Eixo A: aritmética limitada.)

> **Nota de delimitação:** a linha de **indecidibilidade algorítmica** (conexão Gödel–Turing, mapas de Moore) foi **excluída** deste programa. O estudo prévio (E1–E5) já mostrou que ela se resolve por redução direta do Problema da Parada (E5 confirmado, 7/7 instâncias), mas também que os proxies ingênuos de complexidade de Kolmogorov falham: medem a entropia da dinâmica restrita à fronteira, não a dificuldade computacional do conjunto. Mantê-la como linha ativa desviaria o foco.

---

## 3. Linhas de pesquisa

---

### L2 — Fundamentos: potência útil operacional e derivação do reinvestimento

> **Prioridade: máxima. É a fundação de todas as demais.**
> **Horizonte: meses 0–4.**

#### Objetivo
Estabelecer, com rigor de teorema, (i) uma definição operacional de **potência útil** $P_{use}$ distinta de dissipação, manutenção e custo de adaptação; (ii) a **derivação** da hipótese de reinvestimento H4 a partir de balanços explícitos; (iii) as **condições exatas de validade** do princípio de máxima potência, incluindo a caracterização do caso em que ele falha.

#### Por que esta linha vem primeiro
O documento `01_formulacao_variacional_MPP.md` já contém três teoremas verificados (Teorema 1 acoplamento ótimo; Teorema 3 decomposição da ação; Teorema 5 Fisher–Odum). Mas a **ponte entre eles está postulada, não derivada**: a hipótese H4 ("a taxa de crescimento de um design é proporcional à potência útil reinvestida") é assumida, e é exatamente o ponto onde a crítica clássica ao MPP atinge. O `otra.md` §7 já esboça a derivação; falta transformá-la em teorema com hipóteses enumeradas.

#### Escopo
- Modelo mínimo: recurso $R$, consumidor $C$, decompositor $D$, com balanço de carbono explícito.
- Derivação do replicador a partir de $\dot z_k=z_k(\eta_kP_k/c_k - m_k - C(Z))$.
- Caracterização da fronteira *limitado por taxa* × *limitado por rendimento*.

#### Entregáveis
1. Definição formal de $P_{use}$ com dimensão e protocolo de medição.
2. Teorema de derivação de H4 com hipóteses enumeradas e contraexemplos.
3. Teorema de falha do MPP (condição $\eta_iP_i/c_i<\eta_jP_j/c_j$ com $P_i>P_j$).
4. Verificação numérica correspondente (extensão de `02_verificacao_numerica.py`).

#### Marcos

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L2-M1** | mês 1 | Definição operacional de $P_{use}$ | A definição sobrevive aos cinco contra-exemplos de `otra.md` §3 (coeficientes negativos, transferência > energia disponível, criação de biomassa, soma de alocações > 1, especialização-extremo-then-colapso) sem nenhum deles ocorrer |
| **L2-M2** | mês 2 | Derivação do replicador | O Teorema 5 é recuperado **como caso particular** ($\eta_k/c_k$ e $m_k$ homogêneos) e a condição de falha é demonstrada com contraexemplo numérico explícito |
| **L2-M3** | mês 3 | Fronteira de validade | Existe uma desigualdade em termos medíveis que separa os dois regimes; verificada em simulação para ≥ 3 parametrizações |
| **L2-M4** | mês 4 | Nota técnica fechada | Todos os resultados rotulados corretamente (teorema / proposição sob hipóteses / numérico / conjectura); zero resultado numérico descrito como prova |

#### Riscos
- **Risco alto:** $P_{use}$ pode não ser observável em dados de campo sem medições de fluxo a resolução fina. *Mitigação:* iniciar com Ecopath e redes de fluxo publicadas, onde $T_{ij}$ é dado.
- **Risco médio:** a derivação pode exigir hipóteses tão fortes que o resultado fique trivial. *Mitigação:* enumerar hipóteses uma a uma e testar a remoção de cada uma.

---

### L1 — Núcleo: potência viável × resiliência em redes adaptativas (OTRA-V)

> **Prioridade: máxima. É a contribuição teórica original.**
> **Horizonte: meses 3–15. Depende de L2-M1.**

#### Objetivo
Transformar o protótipo heurístico OTRA em um operador com restrições físicas (dinâmica projetada sobre o cone tangente), enunciar e provar o **teorema de adaptação robusta local**, e estabelecer experimental e teoricamente a **fronteira de Pareto potência–resiliência** e o limiar crítico $\sigma_c^\star$.

#### Por que esta linha é o núcleo
Ela resolve simultaneamente as três deficiências já identificadas no protótipo:
1. **O termo adaptativo não é o gradiente declarado** — o código usa $\dot a_{12}=0{,}01(0{,}5X_2-0{,}05a_{12})$, que não é $\partial\Pi_{total}/\partial a_{12}$.
2. **Faltam restrições físicas** — o gradiente irrestrito gera redes inviáveis.
3. **A potência não está definida operacionalmente** — depende de L2-M1.

#### Escopo
- Funcional $\mathcal J$ com cinco termos (potência útil, manutenção, adaptação, balanço, resiliência).
- Dinâmica estocástica com os quatro tipos de ruído (multiplicativo, correlacionado, OU colorido, saltos).
- Quatro medidas de resiliência compostas com pesos fixados **a priori**.

#### Entregáveis
1. Implementação OTRA-V com verificação de invariantes ($a_{ij}\ge0$, $\sum_ia_{ij}\le B_j$, balanço fechado).
2. Comparação OTRA original × OTRA-V em 7 métricas.
3. Curva $\rho^\star(\sigma)$, curva $\sigma_c(A)$, fronteira $\mathcal P_\sigma$.
4. Teorema de adaptação robusta local, com verificação numérica da expansão em $\sigma^2$.

#### Marcos

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L1-M1** | mês 5 | Controle determinístico ($\sigma=0$) | OTRA-V converge; **zero** violações de balanço e **zero** coeficientes negativos; OTRA original produz pelo menos uma violação (demonstrando que a correção importa) |
| **L1-M2** | mês 7 | Regime de ruído fraco | A expansão $A^\star(\sigma)=A_0^\star-\frac{\sigma^2}{2}H_0^{-1}\nabla J_2+o(\sigma^2)$ é confirmada numericamente com erro decrescendo como $o(\sigma^2)$ em ≥ 3 topologias |
| **L1-M3** | mês 9 | Fronteira de Pareto e $\rho^\star(\sigma)$ | A fronteira $\mathcal P_\sigma$ é estável sob mudança de solver; $\rho^\star(\sigma)$ é estimada com intervalo de confiança; **qualquer um dos resultados A–E** (crescente / constante / decrescente / sino / histerese) é publicável — não há resultado negativo |
| **L1-M4** | mês 12 | Limiar crítico $\sigma_c^\star$ | $\sigma_c$ é estimado por busca binária com $p_{safe}\ge1-\alpha$; os indicadores de alerta precoce são medidos e comparados com a transição real |
| **L1-M5** | mês 15 | Teorema-alvo | Teorema de adaptação robusta local enunciado com hipóteses (i)–(vi) verificadas ou explicitamente falhando; validação em topologias **fora** do conjunto de treino |

#### Protocolo de simulação obrigatório (6 etapas)
1. Determinístico ($\sigma=0$) → equilíbrios, $A_0^\star$, Jacobiana
2. Ruído fraco ($\sigma\in\{0{,}01;0{,}02;0{,}05;0{,}10\}$) → expansão em $\sigma^2$
3. Regime intermediário ($\sigma\in\{0{,}15;\dots;0{,}50\}$) → transições, Pareto, $\rho^\star$
4. Próximo ao colapso → busca binária de $\sigma_c$
5. Choques raros (variar $\lambda_J$ e $\mathbb E[Z]$) → separar flutuação contínua de evento extremo
6. Ambientes não estacionários ($\sigma(t)=\sigma_0+rt$) → atraso adaptativo

**Desenho estatístico:** $N=200$ réplicas para triagem; $N=1000$ perto dos limiares. **Validação:** calibrar em redes aleatórias e modulares; testar em hierárquicas, espaciais, com decompositores, cadeias, cíclicas e com onivoria.

#### Riscos
- **Risco alto:** o funcional $\mathcal R$ escolhido pode não capturar a resiliência relevante (resultado B: $\rho^\star$ constante). *Mitigação:* usar as quatro medidas separadas antes da composição; reportar a fronteira em vez do escalar.
- **Risco alto:** $\mathcal A$ compacto e $\widehat{\mathcal J}$ limitada superiormente podem não valer. *Mitigação:* verificar a invariância de $\Omega$ numericamente antes de enunciar o teorema.
- **Risco médio:** histerese (resultado E) pode tornar $\sigma_c$ dependente da história. *Mitigação:* protocolo de subida e descida de $\sigma$.

---

### L3 — Estrutura como estado: transformidade endógena e redes ponderadas

> **Prioridade: alta.**
> **Horizonte: meses 8–20. Depende de L1-M1 (compartilha a ideia de rede cuja estrutura é estado).**

#### Objetivo
Fechar o laço $\tau\to B(\tau)\to W\to C\to B$ tornando a transformidade um operador dinâmico endógeno, estabelecer o critério espectral $\rho(B+\mathcal D)<1$ e a condição de bifurcação por complexidade, e determinar se essa adaptação é uma **dinâmica gradiente** — o que a unificaria com L1.

#### Por que esta linha e L1 são a mesma família
Ambas transformam a matriz de interação em variável de estado. Diferem no mecanismo:
- **L1** evolve $A$ pelo gradiente de um funcional com restrições (topologia livre, com custo).
- **L3** faz $B$ depender da qualidade do fluxo $\tau$ (topologia fixa, coeficientes endógenos).

**Unificação alvo:** mostrar que L3 é o caso em que a adaptação é *forçada pelo estado* enquanto L1 é o caso em que é *guiada por seleção*. Um operador único que reduza a ambos seria a síntese do programa.

#### Escopo
Redes de 5–8 compartimentos (produtor, herbívoro, carnívoro, detritívoro, decompositor).

#### Entregáveis
1. Verificação numérica das Proposições 1–6 (Jacobiano, estabilidade, correção espectral, amplificador, existência/unicidade, bifurcação por posto 1).
2. Procedimento de identificação de $K$ (lasso / decomposição CP por mínimos quadrados alternados).
3. Comparação preditiva contra o modelo linear (AIC/BIC).

#### Marcos

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L3-M1** | mês 10 | Verificação das 6 proposições | Autovalores do Jacobiano, bifurcação em $\gamma$ e Sherman–Morrison conferem com as fórmulas em ≥ 3 parametrizações; $K=0$ recupera exatamente o modelo linear |
| **L3-M2** | mês 13 | Identificação de $K$ | Com séries sintéticas de fluxos e $K$ verdadeiro de posto 1–2, o procedimento recupera $K$ com erro relativo < 20% e seleção correta de posto via validação cruzada |
| **L3-M3** | mês 16 | Critério de gradiente **(Q9)** | Resposta explícita a: *sob quais condições $\tau\to B\to W\to C\to B$ é gradiente?* Se sim, demonstrar a ligação com L1; se não, dar contraexemplo |
| **L3-M4** | mês 20 | Dados reais | Estimativa de $K$ a partir de redes tróficas publicadas com emergia; $\tau$ prevista com erro menor que o modelo linear |

#### Riscos
- **Risco alto:** a forma exponencial do operador $b_{ji}$ é **escolha de modelagem, não teorema**. *Mitigação:* comparar contra ≥ 2 formas alternativas (potência, racional) com o mesmo número de parâmetros.
- **Risco médio:** falta de dados com emergia em unidades consistentes. *Mitigação:* iniciar com redes de fluxo de energia (J/dia) e tratar $\tau$ como latente.

---

### L4 — Mudança de escala: ORE-F, coarse-graining com balanços e auditoria de entropia

> **Prioridade: alta. Paralela a L1/L3.**
> **Horizonte: meses 3–18.**

#### Objetivo
Construir o **ORE-F** (Operador de Renormalização Ecológica com Fechamento e Fluxos): um procedimento que combina mapa de agregação, projeção probabilística, fechamento dinâmico ou memória explícita, ledger de matéria/energia, métrica de irreversibilidade observável e limite para irreversibilidade oculta, e critério de seleção de resolução.

#### Por que esta linha existe
As linhas L1 e L3 produzem redes de 5–8 compartimentos. Ecossistemas reais têm centenas de espécies. Sem uma teoria de agregação **com balanços preservados e perda de informação quantificada**, não há como levar o programa a dados de campo. Adicionalmente, é a linha que impede o erro de categoria mais grave do campo: reportar $\dot S_{macro}$ como se fosse toda a irreversibilidade.

#### Escopo
Iniciar com sistema finito e pequeno (recurso, consumidor, decompositor, ambiente) — **provar resultados nesse modelo antes de ampliar**.

#### Entregáveis
1. Implementação de teste de lumpability forte e construção de $L_C$.
2. Comparação com **quatro** baselines: mean-field; agregação Markoviana ingênua; ORE-F sem memória; ORE-F com memória/variáveis auxiliares.
3. Certificado de irreversibilidade oculta $\Delta_{hid}$ com limites superior e inferior.
4. Fronteira de Pareto erro-preditivo × custo-modelo para seleção de resolução.

#### Marcos

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L4-M1** | mês 6 | Nota matemática | Definições, proposições-padrão, **contraexemplo de não-fechamento** e código mínimo; cada resultado com rótulo correto (teorema / proposição sob hipóteses / numérico / conjectura / interpretação / metáfora) |
| **L4-M2** | mês 10 | Artigo metodológico | ORE-F supera os **quatro** baselines em erro preditivo fora da amostra, com intervalos de confiança e replicações independentes; treino/validação/teste separados por trajetória para evitar vazamento temporal |
| **L4-M3** | mês 14 | Conjectura A **(Q11)** | Classe de geradores declarada; mistura rápida dentro das fibras provada ou refutada; escala do erro num limite explícito |
| **L4-M4** | mês 18 | Certificado de irreversibilidade **(Q12)** | Intervalo $[\underline{\dot S},\overline{\dot S}]$ computado para ≥ 3 modelos finitos por otimização convexa, com o contraexemplo do ciclo interno (E-11.6) incluído |

#### Riscos
- **Risco alto:** o ORE-F pode não ser original frente a coarse-graining, Mori–Zwanzig, lumpability e inferência termodinâmica. *Mitigação obrigatória:* matriz comparativa objeto/hipótese/teoremas/grandezas/memória/limitações/diferença-real para cada artigo candidato, **antes** de qualquer alegação de novidade.
- **Risco médio:** $\Delta_{hid}$ pode não ser não-negativo fora das hipóteses. *Mitigação:* provar a desigualdade no modelo usado ou remover a palavra "perdida".

---

### L5 — Ancoragem empírica: índices de rede, exergia e calibração

> **Prioridade: média-alta. Depende de L1 e/ou L3 produzirem modelos fechados.**
> **Horizonte: meses 12–24.**

#### Objetivo
Levar o programa a dados: construir a base de redes de fluxo, calcular o painel completo de índices (ascendência, capacidade, $\Phi$, ciclagem de Finn, eco-exergia, exergia específica) e testar as hipóteses de desenvolvimento contra séries temporais reais.

#### Escopo
Ecopath / matrizes de fluxo de Ulanowicz / redes com emergia publicadas.

#### Entregáveis
1. Banco de redes de fluxo com unidades consistentes e metadados de fronteira.
2. Pipeline de cálculo de $\{TST,\ H,\ I,\ A,\ C,\ \Phi,\ A/C,\ \mathrm{FCI},\ \rho(W),\ \lambda_2,\ Ex_{eco},\ Ex_{sp}\}$.
3. Teste das hipóteses $dA/dt>0$, $dTST/dt>0$, $dEx_{eco}/dt>0$ contra séries temporais.

#### Marcos

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L5-M1** | mês 14 | Base de dados | ≥ 10 redes publicadas com fronteiras documentadas, unidades verificadas e **mesmo** ambiente de referência para as comparações de exergia |
| **L5-M2** | mês 17 | Painel de índices replicável | O pipeline reproduz valores publicados para ≥ 3 redes de referência dentro de tolerância declarada |
| **L5-M3** | mês 20 | Teste das hipóteses **(Q14)** | Para cada hipótese ($dA/dt>0$ etc.): confirmada, refutada ou não decidível — **com as condições de falha documentadas**. Nenhuma deve ser apresentada como lei monotônica |
| **L5-M4** | mês 24 | Comparação preditiva **(Q15)** | Modelo com $K\ne0$ contra modelo linear, com seleção por AIC/BIC e penalização por complexidade |

#### Riscos
- **Risco alto:** incompatibilidade de unidades entre redes publicadas. *Mitigação:* documentar a conversão e recusar redes cuja fronteira não esteja clara.
- **Risco médio:** $\beta_i$ da eco-exergia é o maior ponto de arbitrariedade. *Mitigação:* reportar $Ex_{eco}$ para ≥ 3 tabelas de $\beta$ diferentes e verificar a robustez da conclusão.

---

### L6 — Limites formais: complexidade de provas aplicada a dinâmica

> **Prioridade: secundária. Paralela, sem dependência das demais.**
> **Horizonte: contínuo, 12 meses por ciclo.**

#### Objetivo
Estabelecer **teoremas de tradução quantitativa** entre a complexidade de um invariante dinâmico e a complexidade da prova formal correspondente — mapeando, com isso, até onde a dedução sobre sistemas dinâmicos é possível e onde começam as barreiras.

> **Delimitação explícita:** a linha de indecidibilidade algorítmica (Gödel/Turing/mapas de Moore) foi excluída. O experimento prévio E5 já confirmou a indecidibilidade por redução direta do Problema da Parada (7/7 instâncias), mas E2 e E3 **refutaram** a hipótese H1: o proxy de Kolmogorov sobre trajetórias isoladas mede a entropia da dinâmica restrita à fronteira (0,140 bits/símbolo na Basílica contra 3,766 de um controle aleatório; 98,7% de acurácia por cadeia de Markov), não a dificuldade computacional do conjunto. Manter essa linha desviaria o foco.

#### Pergunta nuclear
$$\boxed{\text{Como a complexidade mínima de um invariante dinâmico controla a complexidade mínima de uma prova formal?}}$$

#### Hipóteses prioritárias
- **H1:** para certa família de mapas finitos, certificados de Lyapunov de grau $d$ induzem refutações de ausência de ciclos em Polynomial Calculus com grau limitado polinomialmente por $d$.
- **H2:** sob condições adicionais, refutação de baixo grau → certificado dinâmico de complexidade controlada. H1+H2 = equivalência estrutural.
- **H3:** codificar princípios proposicionais difíceis como sistemas dinâmicos (refutação do princípio ⟷ prova de ausência de órbita). **Mais promissor** que buscar dificuldade em mapas caóticos aleatórios.
- **H4:** separação **condicional** de teorias (em vez de direta).

#### Escopo de níveis
1. Sistemas Booleanos síncronos $f:\{0,1\}^n\to\{0,1\}^n$ — **começar aqui**
2. Sistemas inteiros limitados $f:\{0,\dots,2^b-1\}^d\to\{0,\dots,2^b-1\}^d$
3. Mapas polinomiais racionais com domínio compacto

#### Marcos (mantidos do plano original de 12 meses)

| Marco | Prazo | Resultado | **Critério de aceitação** |
|---|---|---|---|
| **L6-M1** | mês 2 | Especificação de ≥ 2 famílias dinâmicas | "Estabilidade", "existe ciclo" e "existe certificado" têm codificação inequívoca |
| **L6-M2** | mês 4 | Tradutores para SAT e Polynomial Calculus | Instâncias pequenas conferem com enumeração exaustiva |
| **L6-M3** | mês 6 | Sintetizador de Lyapunov / ranking | **Todo** certificado aceito é verificado por aritmética exata (a saída de SDP em ponto flutuante **nunca** é aceita como prova) |
| **L6-M4** | mês 8 | Corpus de provas de ausência de órbitas | ≥ 3 sistemas de prova ou codificações comparáveis |
| **L6-M5** | mês 10 | Primeira conjectura quantitativa | Ex.: $\deg_{\min}(V_n)=\Omega(n)$ ou $\mathrm{size}_{PC}(\Phi_n)\ge2^{\Omega(n^\alpha)}$; **estável sob mudança de solver e codificação** |
| **L6-M6** | mês 12 | Primeiro teorema | Um destes: equivalência Lyapunov↔ranking; limite superior explícito; limite inferior em Resolução/PC restrito; formalização do verificador em teoria fraca; redução família combinatória↔família dinâmica |

#### Progressão obrigatória para limites inferiores
Resolução → Polynomial Calculus de grau limitado → Nullstellensatz → Cutting Planes → Frege restrito → **somente depois** Extended Frege.

#### Regras de evidência
- **Regra da codificação:** se a dificuldade desaparecer após pequena alteração de codificação, era artefato do solver, não barreira lógica. Testar codificação direta, com variáveis auxiliares, por circuito, com ordenação diferente, e simetrias quebradas/não quebradas.
- **Regra da IA:** a IA fica **fora** da base de confiança. Base de confiança = especificação formal + verificadores pequenos + aritmética exata + checadores de certificados + kernel do provador de teoremas. Nunca aceitar da IA: prova de separação, certificado numérico aproximado, alegação de inexistência baseada em falha de busca, referência não conferida, saída de solver sem certificado.

---

## 4. Quadro-resumo de marcos

| Linha | M1 | M2 | M3 | M4 | M5 | M6 |
|---|---|---|---|---|---|---|
| **L2** Fundamentos | m.1 $P_{use}$ | m.2 replicador derivado | m.3 fronteira de validade | m.4 nota fechada | — | — |
| **L1** Núcleo | m.5 controle det. | m.7 ruído fraco | m.9 Pareto + $\rho^\star$ | m.12 $\sigma_c$ | m.15 teorema-alvo | — |
| **L4** Escala | m.6 nota | m.10 metodológico | m.14 Conj. A | m.18 certificado $\Delta_{hid}$ | — | — |
| **L3** Estrutura | m.10 proposições | m.13 identificação | m.16 gradiente | m.20 dados reais | — | — |
| **L5** Empírica | m.14 base | m.17 pipeline | m.20 hipóteses | m.24 comparação | — | — |
| **L6** Formal | m.2 spec | m.4 tradutores | m.6 Lyapunov | m.8 corpus | m.10 conjectura | m.12 teorema |

### Gargalos críticos

| Gargalo | Linhas afetadas | Data-alvo | Plano B |
|---|---|---|---|
| **Definição operacional de $P_{use}$** | L1, L2, L3, L5 | mês 1 | Começar com $P_{use}=e\,\alpha x_1x_2$ do modelo de 2 níveis, já verificado |
| **Implementação OTRA-V com invariantes** | L1, L3 | mês 5 | Usar o funcional com apenas 3 dos 5 termos e justificar a omissão |
| **Base de dados de redes com unidades consistentes** | L3, L5 | mês 14 | Restringir a Ecopath e a duas redes de referência |
| **Formalização em Lean do verificador de Lyapunov** | L6 | mês 6 | Aceitar verificação por aritmética intervalar certificada como estágio intermediário |

---

## 5. Questões transversais (método)

1. **Todo resultado recebe rótulo:** teorema / proposição sob hipóteses / resultado numérico / conjectura / interpretação / metáfora. Nenhum resultado numérico é descrito como prova geral.
2. **Nenhuma métrica isolada substitui observação ecológica.** Calcular o conjunto $(Ex_{eco}, Ex_{sp}, A, A/C, H, \Phi, \mathcal R_{loc}, \tau_{rec})$ e reportar a fronteira, não o escalar.
3. **Nenhum baseline é deliberadamente fraco.** Comparar contra pelo menos quatro representações sérias.
4. **Validação reserva famílias inteiras de topologias** fora do treino — não apenas instâncias.
5. **Conferência bibliográfica antes de qualquer alegação de novidade.** As referências do corpus estão marcadas como "a conferir" e devem ser verificadas na edição original.
6. **Reprodutibilidade:** semente, versão de gerador/solver, limites de tempo e memória, hardware e certificado armazenados a cada execução.

---

## 6. Questões excluídas ou adiadas

| Questão | Situação | Motivo |
|---|---|---|
| Indecidibilidade em sistemas dinâmicos (Gödel–Turing, mapas de Moore) | **Excluída** | Resolvida por redução direta (E5, 7/7); proxies ingênuos de Kolmogorov refutados (E2, E3) |
| "Provar que ecossistemas maximizam potência como lei universal" | **Excluída** | Vulnerável a contraexemplos documentados (Månsson, McGlade); substituída pela questão mestra condicional |
| Maximização universal de produção de entropia (MEP) | **Excluída como objetivo** | O Corolário do Teorema 3 mostra que exige $\mathcal A=$ const. — condição verificável, não universal |
| Separação direta $T^1_2$ vs $T^2_2$ | **Adiada** | Objetivo de longo prazo; a rota viável é a condicional (H4 da L6) |
| Limites inferiores para Extended Frege | **Adiada** | Barreira central da complexidade de provas; progressão obrigatória pelos sistemas fracos primeiro |
| Extensão espacial explícita (advecção–dispersão na rede adaptativa) | **Adiada** | Aumenta dimensionalidade antes de o núcleo estar fechado; E-12.6 já fornece o bloco quando for necessário |
