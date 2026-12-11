# Sistemas ecológicos como redes adaptativas energéticas: o princípio da máxima potência em três níveis, uma definição operacional de potência útil e a derivação do replicador

**Rascunho de artigo — versão 0.1, 11/12/2026 — NÃO SUBMETIDO**

> **Estado deste documento.** Rascunho de consolidação do repositório
> `relacoes-ecologicas` (programa-mestre P00–P06, formulação variacional do
> MPP, compêndio de equações, experimentos E1–E5, B3, A5, A6 e base de dados
> EcoBase/BioTIME). Só entra aqui o que está verificado no repositório; o
> que é proposta, conjectura ou pendente está marcado como tal. Nenhum número,
> citação ou resultado foi inventado. As referências bibliográficas do corpus
> estão marcadas como "a conferir" no próprio repositório e precisam ser
> verificadas na edição original antes de qualquer submissão (ver §9).

**Autor:** Euzébio Soares (pesquisador independente).
**Classificação de evidência usada no texto:** **[T]** teorema demonstrado ·
**[P]** proposição sob hipóteses · **[N]** resultado numérico (verificado por
execução registrada) · **[C]** conjectura · **[A]** aberto · **[D]** definição
proposta.

---

## Resumo

O princípio da máxima potência (MPP) de Odum mistura três enunciados
diferentes, e essa mistura é a fonte de suas controvérsias. Este artigo
consolida um programa que os separa: (E1) acoplamento ótimo em regime linear,
com eficiência de máxima potência $\eta_{MP}=(q^2/4)/(1-q^2/2)\to 1/2$ e a
demonstração de que não há contradição com a mínima produção de entropia de
Prigogine ($X_2^*=\tfrac12 X_2^\sigma$); (E2) uma decomposição exata da ação
estocástica, $I[x]=\mathcal A[x]-\tfrac12W[x]$, com o corolário que delimita
quando "mínima ação" equivale a "máxima produção de entropia" (só sob
atividade $\mathcal A$ constante); e (E3) um teorema de seleção do tipo
Fisher–Odum, $\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ge 0$, com a derivação
do replicador a partir de balanços energéticos e a condição exata de falha do
MPP. A segunda contribuição é uma definição operacional de potência útil,
$P_{use}^{op}$, com restrições físicas (simplex de alocação, balanço de
energia, manutenção paga) — necessária porque a fórmula ingênua
$P_{use}=e\alpha x_1x_2$ superestima sistematicamente a potência real: em
46 redes tróficas reais (EcoBase), a razão média $P_{op}/P_{bruta}$ é 0,122
(superestimativa de ~87,8%), e com a definição operacional a razão sobe para
0,884. A terceira é a confirmação, num modelo explícito, de que reduções
agregadas não comutam quando o passo é aproximado (Q13), com a
não-Markovianidade do macroestado quantificada. O artigo delimita com igual
clareza o que não está feito: a transformidade endógena não tem resultado
sustentado nos arquivos do repositório (ver §5.3), nenhuma hipótese de
desenvolvimento foi testada em séries temporais, e o operador adaptativo com
restrições (OTRA-V) ainda não foi implementado.

**Palavras-chave:** princípio da máxima potência; Odum; potência útil;
replicador; transformidade; lumpability; EcoBase; redes tróficas.

---

## 1. Introdução: a questão mestra

O enunciado clássico — "a natureza maximiza a potência" — é falsificável por
contraexemplos conhecidos (ambientes limitados por rendimento, não por taxa;
estratégias de alto rendimento e baixa taxa que vencem em ambientes
estruturados). O programa aqui consolidado substitui o enunciado universal por
uma questão condicional, que é a questão mestra do documento P02:

> **Sob quais condições uma rede ecológica aberta, sujeita a balanços de
> matéria, energia, manutenção, competição e perturbações, desenvolve uma
> dinâmica adaptativa que aumenta uma potência útil bem definida sem destruir
> viabilidade, diversidade e resiliência?**

A mudança é decisiva: em vez de um princípio universal, busca-se um **teorema
condicional de auto-organização energética**. O programa organiza-se em seis
linhas (P02): L2 fundamentos (definição operacional de $P_{use}$; derivação
de H4); L1 núcleo (OTRA-V, o operador adaptativo com restrições); L3
estrutura como estado (transformidade endógena); L4 mudança de escala
(ORE-F, agregação com balanços preservados); L5 ancoragem empírica
(calibração); L6 limites formais. Este artigo consolida o que as linhas L2,
L3, L4 e L5 produziram até 18/10/2026, com o núcleo teórico da formulação
variacional do MPP e os experimentos executados.

**Organização.** A §2 apresenta os três níveis do MPP com os teoremas
verificados. A §3 define a potência útil operacional e mostra por que a
fórmula ingênua falha. A §4 deriva o replicador de balanços e dá a condição
de falha do MPP. As §§5–7 tratam da transformidade endógena, da saturação e
da agregação. A §8 traz os índices de rede em dados reais. A §9 lista
honestamente o que não se sustenta. A §10 conclui.

---

## 2. O MPP em três níveis

### 2.1 Modelo

Seja $x\in\mathbb{R}^n_{\ge0}$ o vetor de estoques de energia/biomassa dos
compartimentos de uma rede trófica e $\theta$ os parâmetros de "projeto"
(topologia, taxas, alocação). Processos $\rho=1,\dots,m$, matriz
estequiométrica $S$, fluxos líquidos $J_\rho=J_\rho^+-J_\rho^-$:

$$\dot x = S\,J(x,\theta)=: b(x,\theta).$$

**Hipóteses do modelo.** **H1** balanço detalhado local
($J^+_\rho/J^-_\rho=e^{A_\rho}$); **H2** ruído de pequena amplitude
($\varepsilon\to0$); **H3** atividade fixa (a parte simétrica $\mathcal A$ da
ação é a mesma na classe de trajetórias comparadas); **H4** reinvestimento
(a taxa de crescimento de um design é proporcional à potência útil
reinvestida); **H5** separação de escalas ($\theta$ varia muito mais devagar
que $x$). Convenção: $k_B=1$.

Em regime estacionário, particionando os processos em entrada $\mathcal I$,
trabalho útil $\mathcal U$ e dissipação $\mathcal D$:

$$P_{in}=P_u+T\sigma_{int},\qquad \eta=\frac{P_u}{P_{in}},$$

onde $P_u$ é a taxa de energia livre armazenada/exportada em produtos que
realimentam o sistema — definição operacional da potência de Odum, distinta
da dissipação total $T\sigma$.

### 2.2 Nível E1 — Acoplamento ótimo **[T]**

**Teorema 1 (potência máxima, regime linear).** Dois fluxos acoplados,
$J_i=\sum_j L_{ij}X_j$, $L_{12}=L_{21}$, $L$ definida positiva, $X_1>0$ fixo
(fonte), $X_2<0$ a força da carga. Potência de saída $P=-J_2X_2$, máxima em
$X_2^*=-L_{21}X_1/(2L_{22})$, com $q^2=L_{12}^2/(L_{11}L_{22})\in[0,1]$:

$$\eta_{MP}=\frac{P^*}{J_1X_1}=\frac{q^2/4}{1-q^2/2}\;\xrightarrow{q\to1}\;\frac12.$$

Equivale ao casamento de impedâncias $R_{carga}=r_{int}$ (analogia elétrica
de Odum). Verificação numérica registrada (`02_verificacao_numerica.py`,
`03_saida_verificacao.txt`): $X_2^*=-0{,}4$, $P^*=0{,}24$,
$\eta=0{,}1578947$ nos parâmetros usados, numérico e analítico concordantes.

**Proposição 2 (MPP × Prigogine) [T].** A produção de entropia
$\sigma=L_{11}X_1^2+2L_{12}X_1X_2+L_{22}X_2^2$ é mínima em
$X_2^{\sigma}=-L_{12}X_1/L_{22}$ (isto é, $J_2=0$, o estado estacionário
"livre" de Prigogine), enquanto $X_2^*=\tfrac12X_2^{\sigma}$ (razão
numérica 0,499998). **Não há contradição:** Prigogine responde o que o
sistema faz com uma carga livre e forças fixas; Odum responde qual carga é
selecionada quando a potência útil é o que se paga. Longe do equilíbrio, o
critério de Glansdorff–Prigogine só garante $\delta_X P\le0$, não um extremo
de $\sigma$.

### 2.3 Nível E2 — Ação estocástica e Lyapunov **[T]**

Com $dx=b(x)\,dt+\sqrt{2\varepsilon}\,B(x)\,dW$, $D=BB^{\!\top}\succ0$, a
densidade de caminhos satisfaz $\mathbb P[x]\asymp e^{-I[x]/\varepsilon}$ com
a ação de Onsager–Machlup/Freidlin–Wentzell
$I[x]=\tfrac14\int_0^T(\dot x-b)^{\!\top}D^{-1}(\dot x-b)\,dt$.

**Teorema 3 (decomposição da ação).** Com $\tilde x(t)=x(T-t)$ o caminho
revertido e $W[x]=\int_0^T\dot x^{\!\top}D^{-1}b\,dt$:

$$\boxed{\,I[x]=\mathcal A[x]-\tfrac12 W[x]\,},\qquad
\mathcal A[x]=\tfrac14\int_0^T\!\big(\dot x^{\!\top}D^{-1}\dot x+b^{\!\top}D^{-1}b\big)dt.$$

Verificação numérica: $I[\tilde x]-I[x]=-1{,}946350280379942$,
$W=-1{,}9463502803799417$. **Corolário [T]:** entre caminhos com mesmos
extremos e mesma atividade $\mathcal A$ (**H3**), minimizar $I$ ⇔ maximizar
$W$ — o conteúdo exato (e as condições) da argumentação MaxEnt de Dewar. Se
$\mathcal A$ varia entre os candidatos, a equivalência **falha**, o que
explica as controvérsias sobre "MEP" (produção máxima de entropia). A versão
exata não-gaussiana (processos de saltos, simetria de Gallavotti–Cohen)
identifica as **afinidades de ciclo** — a parte não-conservativa que sustenta
circulação nas teias tróficas — como as afinidades fora da imagem de
$S^{\!\top}$.

**Teorema 4 (quase-potencial como Lyapunov generalizado) [T].** Com
$V(x)=\inf_{\gamma:\,x^*\to x}I[\gamma]$, $V$ resolve Hamilton–Jacobi e, ao
longo do fluxo determinístico, $\dot V=-\nabla V^{\!\top}D\nabla V\le0$.
Decomposição de Ao/Graham, $b=-(D+Q)\nabla\phi$: a parte $D\nabla\phi$ é
gradiente (reversível) e $Q\nabla\phi$ é a circulação dissipativa — é aí que
reside a "potência" que mantém o ecossistema longe do equilíbrio. $V$ é o
análogo dinâmico da energia livre; **não** é igual à potência útil $P_u$ — a
ponte entre os dois é o nível E3.

### 2.4 Nível E3 — Seleção entre projetos **[T]**

**Teorema 5 (Fisher–Odum).** Com $K$ projetos de potência útil estacionária
$P_k$ e abundâncias $n_k$, sob **H4**,
$\dot n_k=n_k(\gamma P_k-\delta(N))$, as frações $p_k=n_k/N$ obedecem
$\dot p_k=\gamma p_k(P_k-\bar P)$, logo

$$\boxed{\;\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ \ge 0\;.}$$

Verificação numérica: $\bar P$ monótona (verdadeiro),
$\bar P$ final $=1{,}3990833929985782$, $\max P_k=1{,}4$. Com $\theta$
evoluindo por dinâmica adaptativa (H5), $\dot P_u=\nabla P_u^{\!\top}\Gamma
\nabla P_u\ge0$; com mutações difusivas,
$\rho_{ss}(\theta)\propto e^{P_u(\theta)/\mu}$. **Esta é a formulação
precisa de "sistemas que maximizam potência prevalecem".** Como
$P_u=P_{in}-T\sigma_{int}$, maximizar $P_u$ **não** é maximizar a dissipação
total: há um *trade-off* (Teorema 1).

### 2.5 Exemplo analítico completo: cadeia trófica de dois níveis **[T]**

$$\dot x_1=x_1(r_1-a_{11}x_1-\alpha x_2),\qquad \dot x_2=x_2(-r_2+e\,\alpha\,x_1).$$

Lyapunov de Volterra com $\dot V=-e\,a_{11}(x_1-x_1^*)^2\le0$ (máximo
numérico de $\dot V$ na varredura: $3{,}09\times10^{-13}$, ruído numérico).
Potência do nível 2: $P_2=e\alpha x_1^*x_2^*$, máxima em
$s^*=er_1/(2a_{11}r_2)$, $P_2^*=er_1^2/(4a_{11})$, com
$x_1^*=K/2$, $K=r_1/a_{11}$. Verificação numérica: $\alpha^*$ teórico
$1{,}3333333$, numérico (grade) $1{,}3288135593220338$; $P_2^*=0{,}15$
(numérico $0{,}1499982644768252$); $x_1^*=1{,}0000000000009361$,
$K/2=1{,}0$.

**Resultado:** o projeto de máxima potência estabiliza a presa em $K/2$ — o
ponto de rendimento máximo sustentável da logística. Aqui o MPP deixa de ser
metáfora: é um teorema do modelo, composto por Volterra (E2) + otimização de
$\alpha$ (E1/E3).

### 2.6 Limites de validade **[T/C]**

1. **Seleção por eficiência:** em ambientes estruturados/espaciais ou
   limitados por rendimento, estratégias de alto rendimento e baixa taxa
   vencem (Pfeiffer, Schuster & Bonhoeffer 2001). H4 falha nesses casos — o
   MPP vale para ambientes bem misturados e limitados por taxa.
2. **MEP universal é falso:** o Corolário do Teorema 3 mostra a condição
   $\mathcal A=\text{const}$.
3. Sem unicidade do atrator, $\bar P$ pode ficar presa em máximos locais.
4. A eficiência $1/2$ é do regime linear e acoplamento forte; fora dele o
   valor muda (Curzon–Ahlborn; Esposito et al. 2009).

---

## 3. Potência útil operacional: por que a fórmula ingênua falha

### 3.1 O experimento E1 **[N]**

A fórmula $P_{use}=e\alpha x_1x_2$ é dimensionalmente consistente mas
fisicamente ingênua: não distingue o capturado do convertido, não impõe que
a captura não exceda a oferta, nem que as alocações somem no máximo 1, nem
que a manutenção seja paga antes de contar "potência útil". O experimento E1
(`e1_puse.py`, 0 falhas) compara $P_{use}$ contra a potência do nível 2
($P_2=r_2x_2$) e contra a potência líquida
$P_{liq}=(e\alpha x_1-r_2)x_2$ na cadeia presa–consumidor
($r_1=1$, $r_2=0{,}4$, $a_{11}=0{,}5$, $e=0{,}3$).

No equilíbrio do modelo não-constrito, $P_{use}$ é coerente internamente:
$P_{use}(\alpha^*)=P_2(\alpha^*)=0{,}15$. Fora dele, três violações dos
contrarrequisitos de `otra.md` §3.3 foram demonstradas:

- **(b) Captura maior que a oferta de energia:** a razão $e\alpha x_2$
  ultrapassa 1 em vastas regiões (ex.: $\alpha=\alpha^*$, $x_2=3{,}75$
  → $1{,}5$; $\alpha=6{,}67$, $x_2=18{,}75$ → $37{,}5$).
- **(c) Soma de alocações maior que 1:** a fração $f=\alpha x_2/r_1$ chega a
  $66{,}7$ ($\alpha=13{,}3$, $x_2=5$). Sem simplex.
- **(e) Especialização extrema, depois colapso:** $\alpha=20\alpha^*$
  → $x_1^*=0{,}05$ (queda de 95% da base trófica). $P_{use}$ continua
  "interessada" em $\alpha$ alto, mas esteriliza a presa.

E a superestimativa contra a potência líquida é sistemática:

| $x_1/x_1^*$ | $P_{use}$ | $P_{liq}$ | $P_{use}/P_{liq}$ |
|---|---|---|---|
| 0,50 | 0,075 | **−0,075** | ∞ (prejuízo) |
| 1,00 | 0,150 | 0,000 | ∞ (equilíbrio) |
| 1,10 | 0,165 | 0,015 | 11,0 |
| 2,00 | 0,300 | 0,150 | 2,0 |
| 5,00 | 0,750 | 0,600 | 1,25 |

Abaixo do equilíbrio, $P_{liq}<0<P_{use}$: $P_{use}$ é positiva onde há
prejuízo líquido. **249 pontos** na varredura têm
$P_{use}>2\cdot P_{liq}$ — superestimativa material e sistemática, não
marginal.

**Veredito de E1:** $P_{use}$ é válida como potência útil apenas no
equilíbrio do modelo não-constrito. Longe dele — e sempre sob as restrições
físicas — ela superestima e admite configurações energeticamente impossíveis.
Isso confirma a lacuna central do programa: $P_{use}$ precisa de definição
operacional com restrições (o gargalo L2-M1).

### 3.2 A definição operacional $P_{use}^{op}$ **[D]**

A definição proposta (P05) impõe as restrições como parte da própria
definição, não como correção posterior:

$$\boxed{P_{use}^{op}(x,A)=\sum_{i,j}\eta_{ij}\,a_{ij}\,x_i\,\phi_{ij}(x)\cdot\mathbb{1}_{\{e_i a_{ij}x_i\phi_{ij}(x)\le F_{i,\max}\}}\cdot\mathbb{1}_{\{x_i\ge x_{i,\min}\}}}$$

com simplex de alocação ($\sum_j a_{ij}\le1$, $\sum_i a_{ij}\le1$),
balanço de energia ($e_i a_{ij}x_i\phi_{ij}\le F_{i,\max}$) e manutenção
paga ($x_i\ge x_{i,\min}$). A potência líquida é
$P_{net,i}=\sum_j\eta_{ij}a_{ij}x_i\phi_{ij}-m_ix_i$. A maximização é do
funcional restrito
$\mathcal J=P_{use}^{op}-C_{maint}-C_{adapt}-\mu R_{bal}+\rho\mathcal R$,
com dinâmica de gradiente **projetada** sobre o cone tangente ao conjunto
admissível $\mathcal A$ (OTRA-V) — é a projeção que impede os cinco
contrarrequisitos de ocorrerem. A fórmula ingênua é o caso particular de
$P_{use}^{op}$ com todas as restrições removidas ($F_{1,\max}=\infty$,
$x_{1,\min}=0$, $C_{adapt}=R_{bal}=\mathcal R=0$).

### 3.3 Verificação numérica A5 e protocolo A6 **[N]**

- **A5** (`a5_puse_op.py`): 0 violações em 4000 passos de gradiente, em 4
  parametrizações. A fórmula ingênua viola sistematicamente nas mesmas
  condições.
- **A6** (`a6_protocolo.py`, `a6_protocolo.csv`, 46 modelos EcoBase): o
  protocolo de medição exige 6 fluxos indispensáveis (biomassa, Q/B, dieta,
  EE, respiração, exportação). Razão média $P_{op}/P_{bruta}=0{,}884$
  (superestimativa de ~11,6% nos dados reais, contra ~87,8% da fórmula
  ingênua). 5 modelos sem violações; 41 com "prejuízo" em alguns fluxos
  (esperado: fluxos com balanço negativo no modelo publicado).

**Status:** a definição é uma **proposta** (P05), não teorema. A sobrevivência
aos contrarrequisitos é verificada numericamente em simulação (A5) e o
protocolo foi aplicado a dados reais (A6); falta a verificação formal da
monotonicidade de $\widehat{\mathcal J}$ sob as hipóteses do OTRA-V e a
validação do protocolo em séries temporais.

---

## 4. Derivação do replicador e a condição de falha do MPP

### 4.1 Teorema B1 — H4 como caso particular **[T]**

Modelo mínimo: recurso, consumidor, decompositor; $m$ projetos com
abundância $z_k$, potência útil $P_k$, custo energético $c_k$, fração
reinvestida $\eta_k$, mortalidade $m_k$, competição compartilhada $C(Z)$.
Sob balanço energético (H1), competição compartilhada (H2) e
não-negatividade (H3):

$$\dot z_k=z_k\left(\frac{\eta_kP_k}{c_k}-m_k-C(Z)\right)\quad\Longrightarrow\quad
\dot p_k=p_k\,(f_k-\bar f),\quad f_k=\frac{\eta_kP_k}{c_k}-m_k.$$

O replicador é **derivado**, não postulado. Se $\eta_k/c_k$ e $m_k$ são
homogêneos entre projetos ($\eta_k/c_k=\gamma$, $m_k=m$), então
$f_k=\gamma P_k-m$ e o replicador reduz-se exatamente ao Teorema 5
(Fisher–Odum). **Consequência:** H4 é válida apenas quando
$\eta_k/c_k$ e $m_k$ são homogêneos. Fora desse regime, a seleção maximiza
$\eta_kP_k/c_k$ (potência **reprodutivamente convertida**), não $P_k$
(potência bruta). Verificação numérica B3 (`b3_replicador.py`): 0 falhas;
L2-M2 avançado (B1–B5 concluídos; B6, a extensão da verificação do
compêndio, pendente).

### 4.2 Teorema B2 — Condição de falha do MPP **[T]**

Sob H1–H3, a seleção favorece o projeto $i$ sobre $j$ se e somente se
$\eta_iP_i/c_i>\eta_jP_j/c_j$ — de modo que um projeto de **maior potência
bruta** $P_i>P_j$ pode **perder** se sua conversão for pior. Esta é a
condição exata de falha do MPP, demonstrada com contraexemplo numérico
(P06). É a fronteira analítica entre os regimes "limitado por taxa" e
"limitado por rendimento" (questão Q3, parcialmente respondida: a
desigualdade é a fronteira; falta a caracterização completa em termos
medíveis, marco L2-M3).

---

## 5. Transformidade endógena

### 5.1 A proposta **[P/C]**

A linha L3 promove a transformidade $\tau$ a operador dinâmico endógeno,
fechando o laço $\tau\to B(\tau)\to W\to C\to B$ (documento "Acoplamento
não-linear com transformidade endógena em redes tróficas ponderadas"):
$b_{ji}=b^0_{ji}\exp(\sum K\theta)\exp(-\gamma\Delta C)$, com Proposições
1–6 (Jacobiano, estabilidade, correção espectral, amplificador,
existência/unicidade, bifurcação por posto 1) e critério espectral
$\rho(B+\mathcal D)<1$. **Status:** proposta fechada — falta executar
(L3-M1: verificação das 6 proposições em ≥ 3 parametrizações). A forma
exponencial é escolha de modelagem, não teorema, e deve ser comparada com
≥ 2 formas alternativas (potência, racional) com o mesmo número de
parâmetros.

### 5.2 O que foi testado: E3 **[N, com ressalva — ver §5.3]**

O experimento E3 (`e3_tau.py`) testa a existência e a estabilidade do ponto
fixo de $\tau$ para três formas funcionais (exponencial, potência,
racional) em modelos EcoBase. O resumo registrado no repositório
(`dados/README.md`, `CONTINUIDADE.md`) afirma: racional converge em 8/10
modelos ($\tau\approx0{,}036$); exponencial/potência estáveis em 9/10
($\rho<1$); 1 modelo instável (780, $\rho=69{,}14$).

### 5.3 Ressalva: o arquivo de resultados não sustenta o resumo **[A]**

O arquivo de resultados armazenado no repositório
(`dados/ecobase/e3_tau_resultados.csv`) contém **apenas 2 modelos** (773
Carretas-Pereyra e 780 Bonifacio Straits), com **todas as linhas marcadas
`estavel=False`**, a forma exponencial divergindo ($\tau\approx1{,}4\times
10^{217}$) e $\rho_{BD}$ entre 45 e 6274 — valores incompatíveis com o
resumo ("9/10 estáveis, $\rho<1$") e com o valor $\rho=69{,}14$ citado para
o modelo 780 (o arquivo traz $\rho=46{,}49$ para a forma racional). Os
resumos divergem ainda entre si (10 modelos, 44 modelos, 46 modelos).
**Conclusão honesta:** E3 não tem, neste repositório, um resultado
sustentado pelo arquivo de resultados armazenado. O experimento precisa ser
reexecutado e o arquivo regenerado (ou o resumo corrigido) antes de
qualquer citação. Nenhum número de E3 é usado como evidência neste artigo
além desta ressalva.

---

## 6. Saturação: E2 **[N]**

O experimento E2 (`e2_saturacao.py`, `e2_saturacao_resultados.csv`, 46
modelos EcoBase) mede o índice de saturação $S$ por subgrafo. O resumo
registrado no repositório afirma: correlação de Spearman($S$, biomassa)
$=-0{,}4301$ (S cai onde há dominância — previsão confirmada) e
$S(\text{consumidor})=0{,}0066 < S(\text{produtor})=0{,}0975$ (saturação em
consumidores confirmada). **Ressalvas:** (i) os valores de $S$ no arquivo
são quase todos ≤ 0,0028, com o valor médio de $S(\text{produtor})$
dominado por um único modelo atípico (Arachania, $S_{produtor}=2{,}5632$);
(ii) um modelo apresenta biomassa total negativa ($-9876{,}29$, modelo 242),
indicando problema nos dados de entrada ou no parse; (iii) a correlação
de Spearman é **reportada**, não recalculada aqui. E2 é evidência
preliminar, não confirmação robusta: o sinal existe na direção prevista,
mas é fraco e concentrado em poucos modelos.

---

## 7. Agregação e irreversibilidade oculta

### 7.1 E4 — Lumpability e $\Delta_{hid}$ em 46 redes reais **[N]**

O experimento E4 (`e4_lump.py`, `e4_lump_resultados.csv`) agrega cada rede
fina em guildas (produtor, consumidor primário/secundário, topo,
decompositor, outro) e mede lumpability forte, $\Delta_{hid}$ (certificado
de irreversibilidade oculta) e a distância entre trajetórias $d_{traj}$.

- **Lumpability forte violada em 45/46 modelos** (esperado — lumpability
  forte é rara).
- **$\Delta_{hid}<0$ em 6/46 modelos** (242, 567, 728, 768, 776, 780):
  nesses casos a agregação não é termodinamicamente consistente — o
  certificado falha, o que é em si um resultado (a agregação esconde
  irreversibilidade de modo não controlado).
- **$d_{traj}$ médio ≈ 0,14** (reportado): diferença significativa entre a
  dinâmica fina e a agregada.

**Ressalvas:** o arquivo contém anomalias que precisam de investigação
antes de publicação — $d_{traj}=-1{,}0$ no modelo 773 (uma distância não
pode ser negativa; provável código sentinela), $d_{traj}=1{,}64$ e $1{,}68$
nos modelos 777 e 780, FCI agregado até $8{,}13$ (modelo 777) e FCI
negativo em vários modelos (o FCI deve estar em $[0,1]$), e ascendência
negativa em vários modelos. Esses valores indicam problemas numéricos na
agregação (ou nos dados de entrada), não física. A conclusão qualitativa
(lumpability forte é rara; a agregação perde informação) é robusta; os
valores extremos individuais não devem ser citados sem correção.

### 7.2 E5 — Não-comutatividade das reduções (Q13) **[N]**

O experimento E5 (`e5_q13.py`, 0 falhas) confirma a questão Q13 **neste
modelo**: uma família 8×8 construída como generalização do contraexemplo
4×4 de E-11.6, com spread $s$ variável e controle exato ($s=0$ →
lumpability forte). Comparando a rota direta com a rota por etapas (ajuste
por mínimos quadrados, operação não-associativa):

| $s$ | $d(\text{rotas})$ | não-Markovianidade $\\|\text{macro}_A-\text{macro}_B\\|_\infty$ |
|---|---|---|
| 0,00 | **0,000000** | **0,000000** (Markoviano) |
| 0,25 | **0,667611** | **0,140915** |
| 0,75 | **2,007674** | **0,476574** |

$s=0$ dá $d=0$ exato (controle: agregação exata é comutativa); $s>0$ dá
$d>0$ e crescente com $s$. A rota direta fica sistematicamente mais perto
da verdade — o erro compõe no passo intermediário. Consequência prática:
*reduzir por etapas com passos aproximados acumula erro; prefira redução
direta sempre que possível.* E o macroestado sozinho não contém informação
suficiente para prever a transição quando a lumpability forte falha
(taxas de saída par/ímpar: 2,0/2,0 em $s=0$; 2,5/1,5 em $s=0{,}25$;
3,5/0,5 em $s=0{,}75$).

**Veredito de E5:** Q13 confirmada neste modelo, com controles limpos: a
não-comutatividade é específica do passo aproximado e é monótona no grau
de assimetria $s$. É o resultado teórico mais original do programa em
potencial (a síntese bibliográfica marca Q13 como possivelmente inédita),
mas demonstrado num modelo construído, não em dados reais.

---

## 8. Índices de rede em dados reais

Base: 46 modelos EcoBase parseados (o README da pasta `dados/ecobase`
ainda diz 35 modelos coletados; os experimentos processaram 46 — a
contagem precisa ser unificada antes da submissão), com metadados,
biomassa, P/B, Q/B, EE, GE, respiração e matriz de dieta; BioTIME com
metadados (2,43 MB) e dados brutos (~12 milhões de registros, 198 estudos)
baixados mas **não versionados** no git (muito grandes).

### 8.1 Finn Cycling Index (FCI) **[N]**

FCI $=(\mathrm{tr}(N)-n)/\mathrm{tr}(N)$, $N=(I-G)^{-1}$: média **0,0096**
(variação $-0{,}0436$ a $0{,}0550$) nos 46 modelos. A maioria dos modelos
marinhos tem FCI baixo ($<0{,}03$), consistente com a literatura (a
ciclagem é tipicamente pequena em ecossistemas marinhos). Valores
negativos de FCI indicam problema numérico na matriz de throughflow, a ser
investigado — não devem ser interpretados como ciclagem negativa.

### 8.2 Potência útil em redes reais **[N]**

- **Fórmula ingênua:** razão média $P_{op}/P_{bruta}=0{,}122$
  (superestimativa de ~87,8%; variação 0,000–0,437). Confirma
  empiricamente, em dados reais, a hipótese central da linha L2.
- **Definição operacional (A6):** razão média $0{,}884$
  (superestimativa de ~11,6%). A correção funciona na direção certa e na
  ordem de grandeza certa, mas 41/46 modelos ainda apresentam "prejuízo"
  em alguns fluxos — o protocolo mede, mas não resolve, os balanços
  negativos dos modelos publicados.

### 8.3 Compêndio de equações **[N]**

O compêndio P01 reúne 13 blocos e ~110 equações com componentes, contexto
e exemplo numérico, verificadas por `P03_verificacao_compendio.py`
(**30 verificações, zero falhas**, Python puro, sem dependências), incluindo
6 exemplos que não existiam no corpus: exergia solar de corpo negro
($\psi=0{,}932389$), balanço radiativo planetário ($T_e=254{,}578$ K),
eco-exergia de lago ($Ex_{sp}=5{,}730659$), ascendência de rede
($A/C=0{,}611407$), ciclagem de Finn (FCI $=0$ em cadeia, $0{,}230769$ em
ciclo), transformidade de 2 níveis ($\tau_2/\tau_1=10$).

---

## 9. O que não se sustenta (ainda)

Esta seção é parte do artigo, não apêndice. Um artigo que escondesse
estas ressalvas seria rejeitado por um referee atento; registrá-las é o
que torna o restante publicável.

1. **E3 sem arquivo de resultados consistente (§5.3).** Reexecutar e
   regenerar, ou corrigir o resumo.
2. **Anomalias numéricas em E2/E4 (§§6–7.1).** Biomassa total negativa,
   FCI fora de $[0,1]$, ascendência negativa, $d_{traj}$ negativo e
   $>1$. Investigar se são artefatos de parse, de unidades ou de
   agregação — e corrigir antes de citar valores individuais.
3. **OTRA-V não implementado.** O operador adaptativo com restrições
   (L1) é o núcleo teórico original do programa, mas existe só como
   documento (`otra.md`): o termo adaptativo do protótipo original
   **não é o gradiente declarado**, e a dinâmica projetada, a fronteira
   de Pareto potência–resiliência e o limiar $\sigma_c^\star$ não foram
   medidos. Sem L1-M1, não há experimento de adaptação.
4. **L3 e L4 são propostas, não resultados.** As Proposições 1–6 da
   transformidade endógena não foram verificadas numericamente; o ORE-F
   existe como dossiê, sem implementação.
5. **Nenhuma hipótese de desenvolvimento testada em séries temporais.**
   Q14 ($dA/dt>0$, $dTST/dt>0$, $dEx_{eco}/dt>0$) não foi testada; BioTIME
   está baixado, não usado; LTER não foi baixado.
6. **Referências a conferir.** As 16 referências da formulação
   variacional estão marcadas como "verificar edições" no próprio
   repositório; as tabelas de $\beta_i$ da eco-exergia variam entre
   publicações e precisam ser conferidas na fonte primária (Jørgensen &
   Mejer 1979; Jørgensen 1995). A síntese bibliográfica já corrigiu erros
   de fato (o "Food Web Challenge" não foi encontrado; "BioTherm" não é o
   de food webs; não existe pacote "emergy" no CRAN/PyPI; o portal Web of
   Life estava fora do ar; "Leopold & Milliman 1965" não existe).
7. **A Quarta Lei ecológica ($\max Ex_{eco}$ sob restrições) é tentativa,
   não lei física consensual** (advertência herdada dos compêndios).
8. **Contagem de modelos inconsistente** (35 no README da pasta, 46 nos
   experimentos) e **arquivos duplicados** (`mpp_odum.zip` e
   `mpp_odum (1).zip`, cópias exatas) — higiene de repositório pendente.
9. **Sem README na raiz do repositório** — o que este artigo e o README
   que o acompanha pretendem corrigir.

---

## 10. Conclusões

1. O MPP não é um princípio extremal único: é a composição de uma
   otimização local de acoplamento (Teorema 1), de um princípio de mínima
   ação que só equivale a máxima produção de entropia sob atividade
   constante (Teorema 3 e corolário) e de um argumento de seleção que exige
   a hipótese de reinvestimento (Teorema 5). Tornar essas hipóteses
   explícitas é o que transforma a heurística em teorema — e o que delimita
   onde ela falha (Teorema B2).
2. A potência útil precisa de definição operacional com restrições. A
   fórmula ingênua superestima em ~88% em redes reais; a definição
   operacional reduz a superestimativa para ~12% e sobrevive, em simulação,
   aos cinco contrarrequisitos físicos.
3. O replicador emerge de balanços energéticos, não precisa ser postulado
   — e a seleção maximiza potência reprodutivamente convertida
   ($\eta P/c$), não potência bruta.
4. Reduções agregadas não comutam quando o passo é aproximado (Q13,
   confirmada num modelo), e o macroestado sozinho não prevê a transição
   quando a lumpability forte falha.
5. Em dados reais, a lumpability forte é rara (45/46), a ciclagem é
   pequena (FCI médio 0,0096) e a agregação esconde irreversibilidade de
   modo não controlado em 6/46 modelos ($\Delta_{hid}<0$).

**Próximos passos (em ordem):** (i) reexecutar E3 e corrigir as anomalias
numéricas de E2/E4; (ii) implementar o OTRA-V (L1-M1) com invariantes
verificados; (iii) verificar numericamente as Proposições 1–6 da
transformidade endógena (L3-M1); (iv) testar Q14 em séries temporais
BioTIME; (v) verificar as referências e as tabelas de $\beta_i$ na fonte
primária; (vi) só então submeter.

---

## Referências (provisórias — a conferir na edição original antes da submissão)

Lotka (1922); Odum & Pinkerton (1955); Odum (1996, *Environment, Power and
Society*); Onsager & Machlup (1953); Glansdorff & Prigogine (1971);
Freidlin & Wentzell (1984); Graham & Tél (1984); Ao (2004); Dewar (2003,
2005); Maes & Netočný (2008); Seifert (2012, *Rep. Prog. Phys.*); Esposito,
Lindenberg & Van den Broeck (2009); Curzon & Ahlborn (1975); Fisher (1930);
Price (1970); Dieckmann & Law (1996); Volterra (1931); Pfeiffer, Schuster &
Bonhoeffer (2001); Jørgensen & Mejer (1979); Jørgensen (1995); Ulanowicz
(1986, 1997); Finn (1976); Colleter et al. (2013, 2015); Dornelas et al.
(2025, BioTIME, *Global Ecol. Biogeogr.*). Base bibliográfica completa do
programa: 174 fontes rastreáveis em `docs/research/07-FONTES.md` (143 DOIs
únicos).

## Apêndice A — Arquivos-fonte deste artigo

P00_PROGRAMA-MESTRE.md; P01_COMPENDIO_EQUACOES.md;
P02_LINHAS_E_QUESTOES_DE_PESQUISA.md; P03_verificacao_compendio.py;
P04_saida_verificacao_compendio.txt; P05_DEFINICAO_PUSE_OPERACIONAL.md;
P06_DERIVACAO_H4.md; 01_formulacao_variacional_MPP.md;
02_verificacao_numerica.py; 03_saida_verificacao.txt; otra.md;
"Acoplamento não-linear com transformidade endógena em redes tróficas
ponderadas.md"; organistica fisiologica/ (dossiê ORE-F);
e1_puse.py; e5_q13.py; a5_puse_op.py; b3_replicador.py;
dados/ecobase/e2_saturacao_resultados.csv;
dados/ecobase/e3_tau_resultados.csv;
dados/ecobase/e4_lump_resultados.csv; dados/ecobase/fci_resultados.csv;
dados/ecobase/puse_resultados.csv; dados/ecobase/a6_protocolo.csv;
docs/ideas/08-RESULTADOS_E1_E5.md; docs/research/08-SINTESE_EXECUTIVA.md;
CONTINUIDADE.md; dados/README.md; dados/ecobase/README.md.

## Apêndice B — O que falta para submissão

- [ ] Reexecutar E3; regenerar `e3_tau_resultados.csv` ou corrigir o resumo.
- [ ] Investigar e corrigir as anomalias numéricas de E2/E4.
- [ ] Unificar a contagem de modelos (35 vs 46) e remover `mpp_odum (1).zip`.
- [ ] Verificar as referências na edição original; conferir $\beta_i$ na fonte primária.
- [ ] Revisão humana completa por Euzébio; decisão de veículo (sugestão:
      periódico de ecologia teórica/sistemas — *Ecological Modelling* ou
      equivalente — ou arXiv q-bio.PE como pré-print, após os itens acima).
- [ ] Conversão para LaTeX com figuras (cadeia de 2 níveis; fronteira
      $P_{use}$ vs $P_{liq}$; não-comutatividade de E5).
- [ ] Adicionar README na raiz do repositório (arquivo que acompanha este
      rascunho).
