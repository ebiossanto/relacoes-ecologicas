# Compêndio de Equações — Programa de Ecologia Teórica e Desenvolvimento de Sistemas Ecológicos

> **Documento P01** · versão 1.0 · 18/10/2026
> Cada equação traz **componentes** (símbolos + unidades), **contexto** (de onde vem e para que serve) e **exemplo** numérico trabalhado.
> **Todos os exemplos foram verificados numericamente** pelo script `P03_verificacao_compendio.py`; a saída está em `P04_saida_verificacao_compendio.txt` (zero falhas).

---

## 0. Como usar este compêndio

### 0.1 Legenda de status

| Marca | Significado |
|---|---|
| **[T]** | teorema ou identidade com demonstração disponível no corpus |
| **[D]** | definição operacional ou convenção (não é afirmação empírica) |
| **[H]** | hipótese explícita — o resultado só vale sob ela |
| **[C]** | conjectura de pesquisa — ainda sem demonstração |
| **[N]** | resultado numérico verificado |
| **[A]** | questão aberta |

### 0.2 Convenções gerais

- $k_B = 1$; temperatura em kelvin; logaritmo **natural** (unidade: *nat*).
- $x \in \mathbb{R}^n_{\ge 0}$: estoques (biomassa, energia, nutrientes).
- $\theta$: parâmetros de "projeto" (topologia, taxas, alocação).
- Unidades são **sempre** declaradas. Grandezas de intensividade e extensividade nunca são somadas.
- Aviso metodológico que atravessa todo o programa: **entropia de Shannon $\neq$ entropia física $\neq$ produção de entropia estocástica $\neq$ diversidade ecológica**. São quatro objetos distintos (Bloco 8 e Bloco 11).

### 0.3 Mapa dos blocos

| Bloco | Conteúdo | Linha de pesquisa |
|---|---|---|
| 1 | Balanços de massa e energia | base comum |
| 2 | Cinética e crescimento populacional | base comum |
| 3 | Interações, competição, cadeias tróficas | L1, L2 |
| 4 | Potência e acoplamento ótimo | L2 |
| 5 | Dinâmica estocástica: ação e Lyapunov | L1, L2 |
| 6 | Seleção, reinvestimento, dinâmica adaptativa | L1, L2 |
| 7 | Exergia, emergia, transformidade | L3, L5 |
| 8 | Informação e análise de redes ecológicas | L5 |
| 9 | Redes adaptativas: OTRA e transformidade endógena | L1, L3 |
| 10 | Potência viável × resiliência sob perturbação | L1 |
| 11 | Mudança de escala: lumpability e ORE-F | L4 |
| 12 | Engenharia ecológica: reatores, transporte, OD | L5 |
| 13 | Modelagem, calibração e validação | L4, L5 |

---

# Bloco 1 — Balanços de massa e energia

### E-1.1 Balanço genérico de um compartimento **[D]**

$$\frac{dX_i}{dt}=\sum_j T_{ji}X_j-\sum_j T_{ij}X_i+z_i-y_i+P_i-R_i$$

- **Componentes:** $X_i$ estoque do compartimento $i$ (g, J, mol); $T_{ij}$ taxa de transferência de $i$ para $j$ (tempo$^{-1}$); $z_i$ entrada de fronteira; $y_i$ exportação; $P_i$ produção interna; $R_i$ respiração/remoção.
- **Contexto:** bloco atômico da ecologia de sistemas (Odum, Jørgensen, Ulanowicz). É a "lei de conservação" que toda rede deve satisfazer. Os diagramas de energia de Odum e as tabelas input-output são a mesma equação em linguagens diferentes.
- **Verificação obrigatória:** $[dX_i/dt] = \mathrm{mg\,dia^{-1}}$. Se a unidade não fecha, o modelo está errado antes de qualquer simulação.
- **Exemplo:** ver E-8.1 (rede de 2 nós) para o fechamento numérico completo.

### E-1.2 Balanço total do sistema **[D]**

$$\frac{d}{dt}\Big(\sum_i X_i\Big)=\sum_i z_i-\sum_i y_i+\sum_i(P_i-R_i)$$

- **Componentes:** somatório dos estoques internos; somatórios de fronteira.
- **Contexto:** testa se a fronteira do modelo foi bem desenhada. Para um sistema fechado ($z=y=0$) e sem reações ($P=R$), o total é conservado — se a simulação drifta, o integrador está errado.
- **Critério de verificação de modelo:** $\text{entradas}+\text{produção} = \text{saídas}+\text{consumo}$ deve fechar dentro da tolerância numérica.

### E-1.3 Balanço energético **[D]**

$$\frac{dE}{dt}=E_{in}-E_{out}+E_{stored}-E_{dissipated}$$

- **Contexto:** 1ª lei da termodinâmica. $E_{dissipated} \ge 0$ é obrigatório — um modelo que cria energia livre é fisicamente inválido.

### E-1.4 Tempo de residência (turnover) **[D]**

$$\tau_i=\frac{M_i}{J_i}$$

- **Componentes:** $M_i$ estoque (g/m²); $J_i$ fluxo de passagem (g/m²/dia); $\tau_i$ tempo (dias).
- **Contexto:** a escala temporal natural do compartimento. Define o $\Delta t$ máximo aceitável da integração e a escala em que "lento" e "rápido" são separados na hipótese de separação de escalas (H5).
- **Exemplo:** lago com $M = 200$ g/m² de fósforo e $J = 0.4$ g/m²/dia → $\tau = 500$ dias. Modelos com $\Delta t \gg 500$ dias perdem o compartimento.

### E-1.5 Partição do balanço energético da superfície **[D]**

$$R_n = H + LE + G + \Delta S$$

- **Componentes:** $R_n$ radiação líquida; $H$ calor sensível; $LE$ calor latente (evapotranspiração); $G$ fluxo de calor no solo; $\Delta S$ armazenamento — todos em W/m².
- **Contexto:** é a ponte entre a ecologia de sistemas e a micrometeorologia. Permite que $\Delta Ex$ ecológico seja decomposto em um termo de radiação e um termo de biomassa (ver E-7.6).
- **Exemplo:** floresta com $R_n = 150$ W/m², $H = 30$, $G = 5$ → $LE + \Delta S = 115$ W/m², ou seja, 77% da radiação líquida sai como evapotranspiração.

---

# Bloco 2 — Cinética de processos e crescimento populacional

### E-2.1 Fluxo linear (lei de massa) **[D]**

$$J = kX,\qquad [k]=\text{tempo}^{-1}$$

- **Contexto:** primeira ordem. Válido para concentrações baixas relativas à constante de saturação ($X \ll K_m$).

### E-2.2 Interação bilinear (encontro) **[D]**

$$J = k\,X_1 X_2$$

- **Contexto:** dois indivíduos precisam se encontrar. É a forma de massa de ação de Lotka–Volterra e do termo de predação.

### E-2.3 Saturação (Michaelis–Menten / Monod / Holling II) **[D]**

$$J=\frac{V_{max}\,X}{K_m+X}$$

- **Componentes:** $V_{max}$ velocidade máxima (unid. de $J$); $K_m$ constante de meia-saturação (unid. de $X$, isto é, o $X$ em que $J = V_{max}/2$).
- **Contexto:** captura a limitação física por sítios enzimáticos, tempo de manuseio da presa ou tempo de consumo. **Nunca** deve ser usada quando $X \ll K_m$ sem necessidade — o custo computacional não compensa a complexidade.
- **Exemplo:** $\mu_{max} = 2{,}0\ \mathrm{dia^{-1}}$, $K_s = 5$ mg/L, $S = 5$ mg/L → $\mu = 1{,}0\ \mathrm{dia^{-1}} = \mu_{max}/2$. ✓ *(verificado)*

### E-2.4 Crescimento exponencial **[T]**

$$\frac{dX}{dt}=rX \;\Longrightarrow\; X(t)=X_0e^{rt}$$

- **Contexto:** $r$ taxa específica líquida (tempo$^{-1}$). Modelo válido só enquanto recursos não limitam.

### E-2.5 Crescimento logístico **[T]**

$$\frac{dX}{dt}=rX\Big(1-\frac{X}{K}\Big)\;\Longrightarrow\; X(t)=\frac{K}{1+\frac{K-X_0}{X_0}e^{-rt}}$$

- **Componentes:** $K$ capacidade de suporte (mesma unidade de $X$); $X^*=K$ equilíbrio estável; $X=K/2$ ponto de **crescimento máximo** ($d^2X/dt^2=0$).
- **Contexto:** a base da hipótese de rendimento máximo sustentável, que aparece como consequência do princípio de máxima potência no Bloco 5 (E-5.5).

### E-2.6 Produção líquida e ponto de rendimento máximo **[T]**

$$P(X)=rX-aX^2,\qquad K=\frac{r}{a},\qquad \frac{dP}{dX}=0\Rightarrow X^*=\frac{K}{2},\quad P_{max}=\frac{rK}{4}=\frac{r^2}{4a}$$

- **Componentes:** $P$ produção primária líquida (unid. de $X$/tempo); $a$ coeficiente de auto-limitação; $r$ taxa bruta.
- **Contexto:** **ponto-chave de todo o programa.** É aqui que "máxima potência" e "rendimento máximo sustentável" se identificam matematicamente.
- **Exemplo:** $r = 1{,}2\ \mathrm{dia^{-1}}$, $K = 5{,}0$ g/m² → $a = 0{,}24$; $X^* = 2{,}5$ g/m²; $P_{max} = 1{,}5$ g/m²/dia $= rK/4 = r^2/(4a)$. ✓ *(verificado)*

### E-2.7 Monod / limitação por nutriente **[D]**

$$\mu=\mu_{max}\frac{S}{K_S+S},\qquad \mu=\mu_{max}\,f_I(I)\,f_N(N)\,f_P(P)$$

- **Contexto:** $f_I(I)=I/(K_I+I)$ luz; $f_N(N)=N/(K_N+N)$ nutriente. A **forma multiplicativa** (não a soma) é a que preserva unidades e limites. Alternativa: **Liebig**, $f=\min[f_C,f_N,f_P,f_{Si}]$ — usar Liebig quando a limitação for dura, Monod quando for suave.

### E-2.8 Atenuação de luz na coluna **[D]**

$$I(z)=I_0e^{-kz}$$

- **Componentes:** $k$ coeficiente de extinção (m$^{-1}$); $z$ profundidade (m).
- **Contexto:** acopla a estrutura física (turbidez) ao crescimento algal; é o termo que gera estratificação vertical de produtividade.

### E-2.9 Quota interna (Droop) **[D]**

$$f_q(q)=\frac{q-q_{min}}{q_{max}-q_{min}},\qquad \frac{dq}{dt}=\text{uptake}(C_N,q)-\mu\,q$$

- **Contexto:** separa **taxa de aquisição** (rápida) de **taxa de crescimento** (lenta, limitada pelo estoque interno). É a forma correta de tratar nutrientes em fitoplâncton e é essencial quando a hipótese de separação de escalas for testada.

### E-2.10 Logístico com atraso, Gompertz, von Bertalanffy **[D]**

$$\text{atraso: }\frac{dX}{dt}=rX\Big[1-\frac{X(t-\tau_M)}{K}\Big];\quad
\text{Gompertz: }\frac{dX}{dt}=rX(\ln K-\ln X);\quad
\text{vB/Ursin: }\frac{dX}{dt}=rx^n-kX,\ n\in[2/3,1]$$

- **Contexto:** o atraso $\tau_M$ gera oscilações, ciclos-limite e colapso — é o mecanismo mínimo de instabilidade em ecologia de populações. Gompertz descreve crescimento com declínio da taxa específica; von Bertalanffy descreve crescimento somático (anabólico $rx^n$ contra catabólico $kX$).

### E-2.11 Chemostat **[D]**

$$\frac{dX}{dt}=\mu(S)X-DX,\qquad \frac{dS}{dt}=D(S_{in}-S)-\frac{1}{Y}\mu(S)X$$

- **Componentes:** $D$ taxa de diluição (tempo$^{-1}$); $Y$ rendimento biomassa/substrato.
- **Equilíbrio:** $0=\mu(S^*)-D\Rightarrow \mu_{max}\frac{S^*}{K_S+S^*}=D\Rightarrow S^*=\frac{K_S D}{\mu_{max}-D}$.
- **Condição de washout:** $D\ge\mu_{max}$ → $X^*=0$.
- **Exemplo:** $\mu_{max}=2{,}0$, $K_S=5{,}0$ mg/L, $D=0{,}5\ \mathrm{dia^{-1}}$ → $S^* = 5(0{,}5)/1{,}5 = 1{,}667$ mg/L e $\mu(S^*) = D = 0{,}5$. Washout ocorreria só para $D\ge 2{,}0$. ✓ *(verificado)*

---

# Bloco 3 — Interações, competição e cadeias tróficas

### E-3.1 Competição de Lotka–Volterra **[D]**

$$\frac{dx}{dt}=r_xx\Big(1-\frac{x+\alpha y}{K_x}\Big),\qquad \frac{dy}{dt}=r_yy\Big(1-\frac{y+\beta x}{K_y}\Big)$$

- **Componentes:** $\alpha,\beta$ coeficientes de competição (espécie $y$ medido em "equivalentes de $x$").
- **Contexto:** exclusão mútua para $\alpha\beta>1$; coexistência estável para $\alpha\beta<1$.

### E-3.2 Presa–predador (Lotka–Volterra clássico) **[D]**

$$\frac{dx_1}{dt}=x_1(r_1-a_{11}x_1-\alpha x_2),\qquad \frac{dx_2}{dt}=x_2(-r_2+e\,\alpha\,x_1)$$

- **Componentes:** $x_1$ presa/produtor; $x_2$ consumidor; $r_1$ taxa de crescimento da presa; $a_{11}$ auto-limitação; $\alpha$ **taxa de ataque** (parâmetro de projeto $\theta$); $e$ eficiência de conversão (fração de biomassa de presa convertida em consumidor); $r_2$ mortalidade do consumidor.
- **Ponto de equilíbrio interior:**
$$x_1^*=\frac{r_2}{e\alpha},\qquad x_2^*=\frac{r_1-a_{11}x_1^*}{\alpha}$$
- **Contexto:** este é o modelo exato do qual deriva o resultado central E-5.5. **Atenção:** as unidades de $\alpha$ ($x_2^{-1}\text{tempo}^{-1}$) e de $e$ (adimensional) devem ser fixadas antes de calibrar.

### E-3.3 Consumo saturante de presa **[D]**

$$C(x)=\frac{C_{max}\,x}{K_x+x}$$

- **Contexto:** substitui o bilinear E-2.2 quando a presa é abundante. **Cuidado:** com saturação, o equilíbrio interior muda e o máximo de potência pode deixar de ocorrer em $K/2$. Ver E-6.4.

### E-3.4 Cadeia trófica com $n$ níveis **[D]**

$$\frac{dX_1}{dt}=I_1-R_1-C_1,\qquad \frac{dX_i}{dt}=e_{i-1}C_{i-1}-R_i-C_i\ (1<i<n),\qquad \frac{dX_n}{dt}=e_{n-1}C_{n-1}-R_n$$

- **Componentes:** $I$ ingestão; $R$ respiração; $C$ consumo; $e_i$ eficiência de transferência trófica (fração adimensional).
- **Eficiência de transferência:** $\eta_i=e_iC_i/P_i$.
- **Contexto:** a regra empírica de ecologia — cerca de 10% da energia passa por nível — é um valor de $e_i$, **não** uma lei: é exatamente o que a linha L5 visa calibrar com dados.

### E-3.5 Competição multiespecífica **[D]**

$$\frac{dx_i}{dt}=r_ix_i\Big(1-\frac{\sum_j\alpha_{ij}x_j}{K_i}\Big)$$

- **Contexto:** a matriz $\boldsymbol\alpha$ é a generalização da interação para $n$ espécies. A estabilidade local do equilíbrio é decidida pelos autovalores da Jacobiana (E-4.5).

### E-3.6 Matriz de transição e raio espectral **[T]**

$$\mathbf x_{t+1}=\mathbf A\mathbf x_t,\qquad \lambda=\rho(\mathbf A)$$

- **Componentes:** $A_{ij}$ probabilidade de transição do estágio $j$ para $i$; $\rho(\mathbf A)$ raio espectral.
- **Regra:** $\lambda>1$ → crescimento; $\lambda<1$ → declínio; $\lambda=1$ → estabilidade marginal.
- **Contexto:** modelos de matriz de Leslie, metapopulações, estágios etários. O raio espectral é a taxa de crescimento assintótica — não é a taxa de uma espécie individual.

### E-3.7 Metapopulação **[D]**

$$\mathbf x_{t+1}=\mathbf S\mathbf x_t+\mathbf I\mathbf x_t-\mathbf E\mathbf x_t$$

- **Componentes:** $\mathbf S$ sobrevivência/reprodução local; $\mathbf I$ imigração; $\mathbf E$ emigração.
- **Contexto:** separa dinâmica local de dinâmica de rede de manchas. A conectividade (E-8.6) é o parâmetro que governa $\mathbf I$ e $\mathbf E$.

### E-3.8 Dinâmica de infecção (SIR) **[D]**

$$\frac{dI}{dt}=\beta SI-\gamma I$$

- **Contexto:** incluído por ser o modelo canônico de "perturbação biológica" de um estoque, usado na linha L1 para introduzir perdas abruptas controladas.

---

# Bloco 4 — Potência, acoplamento ótimo e a dissolução do conflito Prigogine

### E-4.1 Potência **[D]**

$$P = J\,E$$

- **Componentes:** $J$ fluxo (J/dia); $E$ potencial ou qualidade energética (J); $P$ potência (J/dia = W).
- **Contexto:** definição operacional de Odum. **Distinção obrigatória:** potência **não** é eficiência. Maximizar $\eta = E_{out}/E_{in}$ maximiza a fração aproveitada, não a quantidade aproveitada por unidade de tempo. Um sistema de altíssima eficiência e fluxo minúsculo perde na seleção para um de eficiência mediana e fluxo enorme.

### E-4.2 Condição de potência máxima **[D]**

$$P(\theta)=J(\theta)E(\theta),\qquad \frac{dP}{d\theta}=0$$

- **Contexto:** $\theta$ é o parâmetro de projeto (taxa de ataque, alocação, condutância). Esta condição é a **estrutura** do princípio; o que varia entre as formulações é *quais* $\theta$, *quais* restrições e *em que escala temporal*.

### E-4.3 Dois fluxos acoplados — regime linear **[T] (Teorema 1)**

$$J_i=\sum_j L_{ij}X_j,\qquad L_{12}=L_{21},\quad L\succ0$$

Potência de saída e seu máximo:

$$P(X_2)=-X_2(L_{21}X_1+L_{22}X_2),\qquad \frac{dP}{dX_2}=0\Rightarrow X_2^*=-\frac{L_{21}X_1}{2L_{22}},\qquad P^*=\frac{L_{21}^2X_1^2}{4L_{22}}$$

Eficiência no máximo, com $q^2=\dfrac{L_{12}^2}{L_{11}L_{22}}\in[0,1]$:

$$\eta_{MP}=\frac{P^*}{J_1X_1}=\frac{q^2/4}{1-q^2/2}\;\xrightarrow[q\to1]{}\;\frac12$$

- **Componentes:** $L_{ij}$ coeficientes de Onsager (simetrizados pela relação de recíprocos de Onsager); $X_1>0$ força motriz da fonte (fixa); $X_2<0$ força da carga; $q^2$ grau de acoplamento.
- **Contexto:** este é o **único** nível em que o princípio de máxima potência é um teorema sem hipóteses ecológicas adicionais. É um resultado de **regime próximo ao equilíbrio**. Equivale ao casamento de impedâncias $R_{carga}=r_{int}$ da analogia elétrica de Odum.
- **Exemplo verificado:** $L_{11}=2{,}0$, $L_{22}=1{,}5$, $L_{12}=1{,}2$, $X_1=1{,}0$ → $q^2=0{,}48$; $X_2^*=-0{,}4$; $P^*=0{,}24$; $\eta_{MP}=0{,}157895$. Note que $\eta$ fica **muito** abaixo de $1/2$ porque $q^2$ está longe de 1: a eficiência de 1/2 é o **limite de acoplamento forte**, não um valor típico.

### E-4.4 Mínima produção de entropia de Prigogine **[T] (Proposição 2)**

$$\sigma=L_{11}X_1^2+2L_{12}X_1X_2+L_{22}X_2^2,\qquad \frac{d\sigma}{dX_2}=0\Rightarrow X_2^{\sigma}=-\frac{L_{12}X_1}{L_{22}}\iff J_2=0$$

Relação exata entre os dois extremos:

$$\boxed{X_2^*=\tfrac12\,X_2^{\sigma}}$$

- **Contexto:** **resolve o aparente conflito entre Odum e Prigogine.** Prigogine responde "o que o sistema faz com uma carga *livre*, à qual não se extrai trabalho"; Odum responde "qual carga *é selecionada* quando o que se paga é a potência útil". São perguntas diferentes, com respostas diferentes — e a resposta de Odum é exatamente metade da de Prigogine.
- **Longe do equilíbrio:** o critério de Glansdorff–Prigogine só garante $\delta_X P\le0$ (produção de entropia em excesso), **não** um extremo de $\sigma$. Por isso é preciso o nível estocástico (Bloco 5).
- **Exemplo verificado:** $X_2^\sigma = -0{,}8$; $X_2^*=-0{,}4$; razão $=0{,}499998$. Com $\sigma(X_2^*)=1{,}28$ contra $\sigma_{min}=1{,}04$. ✓

### E-4.5 Estabilidade local **[D]**

$$\dot{\mathbf x}=\mathbf f(\mathbf x),\qquad J=\frac{\partial\mathbf f}{\partial\mathbf x}\Big|_{\mathbf x^*},\qquad \operatorname{Re}(\lambda_i)<0\ \forall i$$

- **Contexto:** o Jacobiano é avaliado **no equilíbrio**, não ao longo da trajetória. $\max_i\operatorname{Re}\lambda_i$ é o eigenvalor dominante e define o tempo de retorno $\tau_{ret}=-1/\max\operatorname{Re}\lambda_i$ — a medida de resiliência local usada na linha L1 (E-10.7).

---

# Bloco 5 — Dinâmica estocástica: ação, quase-potencial e Lyapunov

### E-5.1 Equação diferencial estocástica **[D]**

$$dx=b(x)\,dt+\sqrt{2\varepsilon}\,B(x)\,dW,\qquad D=BB^{\!\top}\succ0$$

- **Componentes:** $b(x)$ drift determinístico; $D(x)$ matriz de difusão; $\varepsilon$ intensidade do ruído (demográfico quando $D=\mathrm{diag}(x_i)$); $dW$ movimento browniano (formulação de Stratonovich).
- **Contexto:** nível E2 da formulação do MPP. $D=\mathrm{diag}(x)$ preserva a positividade mas é **singular na fronteira** $x_i=0$ — é exatamente onde as extinções acontecem, e é aí que a linha L1 precisa de cuidado (questão aberta [A]).

### E-5.2 Ação de Onsager–Machlup / Freidlin–Wentzell **[D]**

$$\mathbb P[x]\asymp e^{-I[x]/\varepsilon},\qquad I[x]=\frac14\int_0^T(\dot x-b)^{\!\top}D^{-1}(\dot x-b)\,dt$$

- **Contexto:** a probabilidade de uma trajetória decai exponencialmente com a ação. O caminho mais provável é o de ação mínima — **dentro da classe de trajetórias comparadas**.

### E-5.3 Decomposição da ação **[T] (Teorema 3)**

Se $\tilde x(t)=x(T-t)$ é o caminho revertido, então $I[\tilde x]-I[x]=\displaystyle\int_0^T\dot x^{\!\top}D^{-1}b\,dt=:W[x]$, e portanto

$$\boxed{\,I[x]=\mathcal A[x]-\tfrac12 W[x],\qquad \mathcal A[x]=\frac14\int_0^T\!\big(\dot x^{\!\top}D^{-1}\dot x+b^{\!\top}D^{-1}b\big)dt\,}$$

- **Demonstração:** $\tfrac14[(\dot x+b)^{\!\top}D^{-1}(\dot x+b)-(\dot x-b)^{\!\top}D^{-1}(\dot x-b)]=\dot x^{\!\top}D^{-1}b$; expandir $I$ dá a segunda identidade. $\square$
- **Corolário [T]:** entre caminhos de mesmos extremos e **mesma atividade $\mathcal A$**, minimizar $I$ ⇔ maximizar $W$. Este é o conteúdo exato — e as condições — da argumentação MaxEnt de Dewar. **Se $\mathcal A$ variar entre os candidatos, a equivalência falha.** Isso explica as controvérsias sobre "máxima produção de entropia universal".
- **Exemplo verificado:** trajetória $x=(\sin 2t+0{,}3t,\;t\cos 3t)$, $t\in[0,1]$, $b(x)=(-x_1+0{,}5x_2,\;-2x_2-0{,}3x_1)$, $D=\begin{pmatrix}1&0{,}2\\0{,}2&0{,}7\end{pmatrix}$ → $I[\tilde x]-I[x] = -1{,}9463503 = W$ ✓; $\mathcal A[x]=2{,}106965$; $\mathcal A - W/2 = 3{,}08013994 = I[x]$ ✓.

### E-5.4 Quase-potencial como função de Lyapunov generalizada **[T] (Teorema 4)**

$$V(x)=\inf_{\gamma:\,x^*\to x}I[\gamma],\qquad b\cdot\nabla V+\nabla V^{\!\top}D\nabla V=0,\qquad \dot V=\nabla V\cdot b=-\nabla V^{\!\top}D\,\nabla V\le0$$

- **Componentes:** $V$ quase-potencial de Freidlin–Wentzell; $x^*$ atrator estável.
- **Contexto:** $V$ é o análogo **dinâmico** da energia livre e é função de Lyapunov do fluxo determinístico. $\Phi=\nabla V^{\!\top}D\nabla V$ é a taxa de dissipação do potencial — **mas não é a potência útil $P_u$**. A ponte entre os dois é o nível E3 (Bloco 6).
- **Decomposição de Ao/Graham:** $b=-(D+Q)\nabla\phi$, $Q^{\!\top}=-Q$. A parte $D\nabla\phi$ é gradiente (reversível); $Q\nabla\phi$ é a **circulação dissipativa** — é aí que reside a potência que mantém o ecossistema longe do equilíbrio.
- **Restrição de validade [A]:** com múltiplos atratores, $V$ pode não ser diferenciável em separatrizes e pode ser multivalorada. A relação de Hamilton–Jacobi deve ser enunciada no sentido de viscosidade ou localmente onde $V$ for diferenciável.

### E-5.5 Lyapunov de Volterra e o resultado central **[T]**

Para a cadeia de dois níveis (E-3.2), com equilíbrio interior:

$$V=e\Big(x_1-x_1^*-x_1^*\ln\tfrac{x_1}{x_1^*}\Big)+\Big(x_2-x_2^*-x_2^*\ln\tfrac{x_2}{x_2^*}\Big)\;\Longrightarrow\;\dot V=-e\,a_{11}(x_1-x_1^*)^2\le0$$

Potência do nível 2 e maximização sobre a taxa de ataque $\alpha$ (com $s=1/\alpha$):

$$P_2(s)=r_1r_2\,s-\frac{a_{11}r_2^2}{e}\,s^2\;\Longrightarrow\; s^*=\frac{e\,r_1}{2a_{11}r_2},\quad P_2^*=\frac{e\,r_1^2}{4a_{11}},\quad x_1^*=\frac{K}{2}$$

- **Contexto:** **o resultado mais importante do corpus.** O projeto de máxima potência estabiliza a presa exatamente em $K/2$ — o ponto de rendimento máximo sustentável de E-2.6. Aqui o MPP deixa de ser metáfora: é um teorema do modelo, composto por Volterra (estabilidade) + otimização de $\alpha$ (projeto).
- **Exemplo verificado:** $r_1=1{,}0$, $r_2=0{,}4$, $a_{11}=0{,}5$, $e=0{,}3$, $K=r_1/a_{11}=2{,}0$ → $\alpha^*=1{,}333333$; $P_2^*=0{,}15$; $x_1^*=1{,}0=K/2$; $x_2^*=0{,}375$. A verificação do Lyapunov em um ponto arbitrário $(1{,}3;\,0{,}2)$ dá $\dot V=-1{,}6666667\times10^{-4}=-e\,a_{11}(x_1-x_1^*)^2$. ✓

### E-5.6 Versão contínua e distribuição estacionária **[T/H]**

$$\dot\theta=\Gamma\nabla_\theta P_u(\theta)\ \Rightarrow\ \dot P_u=\nabla P_u^{\!\top}\Gamma\nabla P_u\ge0;\qquad \rho_{ss}(\theta)\propto e^{P_u(\theta)/\mu}$$

- **Componentes:** $\Gamma\succ0$ matriz de mobilidade adaptativa; $\mu$ intensidade da mutação difusiva.
- **Contexto:** esta é a **formulação precisa** de "sistemas que maximizam potência prevalecem": o projeto mais provável é $\arg\max P_u$, e concentra-se nele quando $\mu\to0$.
- **Restrição [H]:** a forma exponencial de $\rho_{ss}$ só surge com mutação isotrópica, drift exatamente gradiente e condições de fronteira adequadas. Em dinâmica adaptativa geral a corrente estacionária pode ser não nula e a distribuição **não** tem essa forma.

### E-5.7 Versão não-gaussiana (processos de saltos) **[T]**

$$H(x,p)=\sum_\rho\big[k^+_\rho(e^{p\cdot S_\rho}-1)+k^-_\rho(e^{-p\cdot S_\rho}-1)\big],\qquad H(x,p)=H(x,-p-\mathbf a)\ \text{se } S^{\!\top}\mathbf a=A$$

- **Contexto:** simetria de Gallavotti–Cohen. **Conceito-chave:** as afinidades que *não* estão na imagem de $S^{\!\top}$ são as **afinidades de ciclo** — a parte não-conservativa que sustenta a circulação nas teias tróficas. É o objeto exato que conecta termodinâmica estocástica com a ciclagem de Finn (E-8.5).

### E-5.8 Limite de validade do MPP **[T]**

| Situação | Consequência |
|---|---|
| Ambiente espacialmente estruturado ou limitado por **rendimento** (não por taxa) | estratégias de alto rendimento e baixa taxa vencem; H4 falha |
| Ruído demográfico $D=\mathrm{diag}(x)$ singular na fronteira | extinções alteram a classe de trajetórias comparadas |
| Múltiplos atratores | $\bar P$ pode ficar presa em máximos locais |
| Fora do regime linear | a eficiência deixa de ser $1/2$ (Curzon–Ahlborn $1-\sqrt{T_c/T_h}$) |

---

# Bloco 6 — Seleção, reinvestimento e dinâmica adaptativa

### E-6.1 Dinâmica de replicador **[T] (Teorema 5, Fisher–Odum)**

$$\dot n_k=n_k(\gamma P_k-\delta(N)),\qquad p_k=\frac{n_k}{N}\;\Longrightarrow\;\dot p_k=\gamma p_k(P_k-\bar P),\qquad \bar P=\sum p_kP_k$$

Derivada da potência média:

$$\boxed{\;\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ \ge 0\;}$$

- **Demonstração:** $\dot{\bar P}=\sum\dot p_kP_k=\gamma\sum p_k(P_k-\bar P)P_k=\gamma\,\mathrm{Var}_p(P)$. $\square$
- **Se o máximo $P_{k^*}$ for único e $p_{k^*}(0)>0$, então $p_{k^*}\to1$.**
- **Exemplo verificado:** $P=(0{,}5;\,1{,}0;\,1{,}4;\,0{,}9)$, $p_0=(0{,}4;\,0{,}3;\,0{,}05;\,0{,}25)$ → $\bar P_0=0{,}795$, $\bar P_\infty=1{,}400000=\max P_k$; monotonicidade verificada ponto a ponto; e a identidade integral $\int_0^T\gamma\,\mathrm{Var}_p(P)\,dt = \bar P(T)-\bar P(0) = 0{,}6049997$. ✓

### E-6.2 Derivação de H4 a partir de balanços **[T] — fecha a lacuna do programa anterior**

Seja $z_k$ a abundância do projeto $k$ e $P_k$ sua potência útil por unidade. Se produzir biomassa exige energia específica $c_k>0$:

$$\dot z_k=z_k\Big(\frac{\eta_kP_k}{c_k}-m_k-C(Z)\Big),\qquad Z=\sum_kz_k$$

Com $f_k=\dfrac{\eta_kP_k}{c_k}-m_k$ e $p_k=\dfrac{z_k}{Z}$:

$$\dot p_k=p_k(f_k-\bar f),\qquad \bar f=\sum_jp_jf_j$$

- **Resultado:** **o replicador não precisa ser postulado.** Ele emerge de (i) balanço energético, (ii) conversão de potência em biomassa, (iii) competição comum. Se $\eta_k/c_k$ e $m_k$ forem iguais entre projetos, $f_k=\gamma P_k-m$ e recupera-se exatamente o Teorema 5.
- **Condição de falha do MPP [T]:** $\dfrac{\eta_iP_i}{c_i}<\dfrac{\eta_jP_j}{c_j}$ pode ocorrer mesmo com $P_i>P_j$. Logo **a seleção maximiza potência reprodutivamente convertida, não potência bruta.** Este é o enunciado correto e defensável do princípio.

### E-6.3 Dinâmica dos acoplamentos (protótipo OTRA original) **[H]**

$$\frac{da_{ij}}{dt}=\kappa\,\frac{\partial\Pi_{total}}{\partial a_{ij}}-\lambda\,a_{ij}$$

- **Componentes:** $a_{ij}$ coeficiente de transferência de $j$ para $i$; $\Pi_{total}$ potência dissipativa total; $\kappa$ taxa de adaptação; $\lambda$ decaimento basal.
- **Estado crítico [do documento `otra.md` §3.2]:** o protótipo implementa na verdade $\dot a_{12}=0{,}01(0{,}5X_2-0{,}05a_{12})$, que **não** é o gradiente de $\Pi_{total}$. É uma regra heurística. Corrigir isto é a tarefa central da linha L1 (ver E-10.3).

### E-6.4 Balanço operacional da potência **[D]**

$$P_{cap}=P_{use}+P_{maint}+P_{adapt}+D$$

- **Componentes:** $P_{cap}$ potência capturada; $P_{use}$ convertida em crescimento/reprodução/reparação/exportação útil; $P_{maint}$ custo de manutenção; $P_{adapt}$ custo de modificar a rede; $D$ dissipação.
- **Consequência central:** $\max D \not\Rightarrow \max P_{use}$. Toda formulação posterior do programa deve usar $P_{use}$, **nunca** a dissipação total.

### E-6.5 Sistemas matriciais e efeitos indiretos **[T]**

$$\mathbf x=A\mathbf x+\mathbf y\;\Longrightarrow\;\mathbf x=(I-A)^{-1}\mathbf y=I\mathbf y+A\mathbf y+A^2\mathbf y+\cdots$$

- **Contexto:** a série de Neumann é a ponte exata entre a tabela input-output de Leontief, os circuitos de energia de Odum e o modelo de compartimentos. O termo $A^m\mathbf y$ é a influência que passa por exatamente $m$ intermediários — é o "efeito indireto" quantificado.

---

# Bloco 7 — Exergia, emergia e transformidade

### E-7.1 Exergia **[D]**

$$Ex=(H-H_0)-T_0(S-S_0),\qquad E=Ex+An$$

- **Componentes:** $H$ entalpia; $S$ entropia; subscrito $0$ = estado de referência do ambiente (mesma $T_0$, mesmas concentrações de referência); $An$ anergia.
- **Contexto:** trabalho útil máximo extraível. **Restrição crítica:** comparações de exergia só são válidas **com o mesmo ambiente de referência**. A sensibilidade explícita é $\partial Ex/\partial T_0=-(S-S_0)$.

### E-7.2 Exergia química **[D]**

$$Ex_{chem}=\sum_i n_i(\mu_i-\mu_{i,0}),\qquad \mu_i=\mu_i^\circ+RT\ln a_i$$

### E-7.3 Exergia de composição (forma logarítmica) **[D]**

$$Ex_{eco}=RT\sum_i C_i\ln\Big(\frac{C_i}{C_{i,0}}\Big)$$

- **Contexto:** forma idealizada. Para misturas reais usar E-7.4.

### E-7.4 Eco-exergia e exergia específica **[D]**

$$Ex_{eco}=\sum_i\beta_iC_i,\qquad Ex_{sp}=\frac{Ex_{eco}}{B}$$

- **Componentes:** $C_i$ biomassa/concentração do compartimento $i$; $\beta_i$ **fator de informação** (adimensional, relativo ao detrito). Valores típicos da literatura: detrito $\beta=1$; procariontes e fitoplâncton $\beta\sim10^2$; invertebrados $\beta\sim10^2$–$10^3$; vertebrados $\beta\sim10^3$–$10^4$. **[A] — conferir a tabela exata na fonte primária (Jørgensen & Mejer 1979; Jørgensen 1995) antes de calibrar.** Os valores de $\beta$ são o maior ponto de arbitrariedade do índice.
- **Contexto:** $Ex_{sp}$ é o indicador de "quanto de informação termodinâmica por grama de biomassa" — sube durante a sucessão ecológica.
- **Exemplo verificado (lago):** detrito $C=500$ g/m², $\beta=1$; fitoplâncton $C=5$, $\beta=200$; zooplâncton $C=1$, $\beta=1000$; peixe $C=0{,}05$, $\beta=8000$ → contribuições $(500;\ 1000;\ 1000;\ 400)$; $Ex_{eco}=2900$; $B=506{,}05$ g/m²; $Ex_{sp}=5{,}730659$. Note que **0,01% da biomassa (peixes) responde por 14% da eco-exergia**.

### E-7.5 Destruição de exergia **[D]**

$$Ex_{destroyed}=T_0S_{gen}$$

- **Contexto:** identidade exata da 2ª lei. A quantidade de exergia destruída é proporcional à entropia gerada, com constante $T_0$ — é o que torna $Ex$ um "saldo contábil" e não uma metáfora.

### E-7.6 Exergia da radiação solar **[D]**

$$Ex_{rad}=Q\Big[1-\frac{4}{3}\frac{T_0}{T_s}+\frac{1}{3}\Big(\frac{T_0}{T_s}\Big)^4\Big]$$

- **Componentes:** $Q$ fluxo de radiação absorvida; $T_s$ temperatura da fonte solar; $T_0$ temperatura do ambiente receptor.
- **Contexto:** a biosfera opera entre dois gradientes. Com $T_s=5778$ K e $T_0=293$ K → $\psi = 0{,}932389$: **93,2% da radiação solar é exergia** e apenas 6,8% é anergia. Compare com radiação infravermelha emitida a ~255 K vista a partir de 293 K, cuja exergia é perto de zero. Essa assimetria é a fonte termodinâmica de toda a organização ecológica. ✓ *(verificado)*

### E-7.7 Balanço radiativo planetário **[D]**

$$(1-\alpha)\frac{S_0}{4}=\sigma_B T_e^4$$

- **Componentes:** $\alpha$ albedo planetário; $S_0$ constante solar (W/m²); $\sigma_B=5{,}670374419\times10^{-8}$ W m$^{-2}$ K$^{-4}$; $T_e$ temperatura efetiva.
- **Exemplo verificado:** $S_0=1361$ W/m², $\alpha=0{,}30$ → emissão exigida $=238{,}175$ W/m² → $T_e=254{,}578$ K. A diferença entre $T_e\approx255$ K e os $288$ K observados é o efeito estufa — a quantidade $288-255=33$ K é a "carga de manutenção" da atmosfera. ✓

### E-7.8 Emergia e transformidade (Leontief–Odum) **[T]**

Rede com $n$ compartimentos. Seja $Q_i$ o fluxo de energia do produto do compartimento $i$ (J/dia), $e_j$ a emergia de entrada livre (sej/dia), $b_{ji}$ a fração do produto de $i$ que chega a $j$:

$$Y_j=e_j+\sum_i b_{ji}Y_i\;\Longrightarrow\; Y=(I-B)^{-1}e=Le,\qquad \tau=D_Q^{-1}Y$$

- **Componentes:** $Y_j$ fluxo de emergia total do compartimento $j$ (sej/dia); $\tau_j$ transformidade (sej/J); $L=(I-B)^{-1}$ matriz de Leontief, bem definida quando $\rho(B)<1$.
- **Contexto:** a transformidade **mede a qualidade** do fluxo: quantas unidades de energia solar foram necessárias para produzir uma unidade deste fluxo. Ela **sobe** a cadeia trófica — é a "moeda" da contabilidade de emergia de Odum.
- **Exemplo verificado:** $Q=(1000;\ 10)$ J/dia, $e=(5\times10^6;\ 0)$ sej/dia, $b_{21}=0{,}10$ → $Y=(5\times10^6;\ 5\times10^5)$ sej/dia; $\tau_1=5000$ sej/J (referência solar), $\tau_2=50\,000$ sej/J. **Razão trofica exatamente 10×** — a regra empírica de 10% por nível surge aqui como consequência de $b_{21}=0{,}1$ e eficiência energética de 1%. ✓

### E-7.9 Balanço de exergia do ecossistema **[D]**

$$\frac{dEx}{dt}=Ex_{in}-Ex_{out}-Ex_{destroyed}+Ex_{stored}$$

- **Contexto:** combina E-1.3 e E-7.5. É a equação que permite testar a hipótese de aumento de eco-exergia na sucessão ecológica — **como tendência, não como monotonia garantida**.

---

# Bloco 8 — Teoria da informação e análise de redes ecológicas

> **Aviso ontológico que vale para todo o bloco:** Shannon $\neq$ entropia termodinâmica $\neq$ produção de entropia estocástica. Os índices abaixo medem **informação no fluxo**, não energia. Ascendência não é exergia, nem entropia, nem eficiência, nem resiliência.

### E-8.1 Fluxo e throughflow **[D]**

$$T_i=z_i+\sum_j f_{ij}=y_i+\sum_j f_{ji},\qquad TST=\sum_iT_i$$

- **Componentes:** $f_{ij}$ fluxo de $j$ para $i$; $z_i$ entrada de fronteira; $y_i$ saída de fronteira; $T_i$ throughflow do compartimento $i$; $TST$ throughflow total.
- **Exemplo (rede de 2 nós usada abaixo):** $z_1=100$, $f_{12}=60$, $y_2=60$ (exportação + respiração do consumidor), respiração do produtor $=40$. → $T_1=100$, $T_2=60$, $TST=160$ interno; contando fronteiras o total de fluxos é $260$.

### E-8.2 Normalização e diversidade de fluxos **[D]**

$$p_{ij}=\frac{f_{ij}}{TST},\qquad H=-\sum_{ij}p_{ij}\ln p_{ij}$$

- **Exemplo verificado:** $p=(0{,}3846;\ 0{,}2308;\ 0{,}1538;\ 0{,}2308)$ → $H=1{,}332245$ nats.

### E-8.3 Informação mútua e ascendência **[T] (Ulanowicz)**

$$I=\sum_{ij}p_{ij}\ln\Big(\frac{p_{ij}}{p_{i.}p_{.j}}\Big),\qquad \boxed{A=TST\cdot I},\qquad C=TST\cdot H,\qquad \Phi=C-A,\qquad \frac{A}{C}\in[0,1]$$

- **Componentes:** $A$ **ascendência** (organização do fluxo); $C$ **capacidade** da rede (seu espaço total de organização possível); $\Phi$ **capacidade de desenvolvimento** (margem de indeterminação / reserva estrutural); $p_{i.}$, $p_{.j}$ margens de origem e destino.
- **Contexto:** a tensão $A\times\Phi$ é o eixo central da ecologia de Ulanowicz. $A$ alto = organização eficiente e concentrada; $\Phi$ alto = redundância e flexibilidade. **Redes muito organizadas são frágeis** — é o balanço que a linha L1 formaliza como fronteira de Pareto (E-10.11).
- **Exemplo verificado:** $TST=260$, $H=1{,}332245$, $I=0{,}814544$ → $A=211{,}7814$, $C=346{,}3837$, $\Phi=134{,}6023$, $A/C=0{,}611407$. ✓

### E-8.4 Matriz integral de caminhos **[T]**

$$G_{ij}=\frac{f_{ij}}{T_j},\qquad N=(I-G)^{-1}=I+G+G^2+G^3+\cdots$$

- **Componentes:** $G$ matriz de intensidades normalizadas; $N$ matriz integral; $N_{ij}$ = influência total (direta + indireta) de $j$ sobre $i$; $N_{ij}-G_{ij}$ = **efeito indireto**.
- **Validade:** a série converge se e só se $\rho(G)<1$ — a mesma condição $\rho(B)<1$ de E-7.8 e do critério espectral de E-9.3.
- **Exemplo verificado (cadeia):** $T=(100;\ 60)$, $f_{12}=60$ → $G_{21}=0{,}6$, $N=\begin{pmatrix}1&0\\0{,}6&1\end{pmatrix}$.
- **Exemplo verificado (ciclo):** $T=(130;\ 60)$, $f_{12}=60$, $f_{21}=30$ → $N=\begin{pmatrix}1{,}3&0{,}65\\0{,}6&1{,}3\end{pmatrix}$. O caminho $2\to1\to2$ contribui $0{,}138462$ de efeito indireto.

### E-8.5 Índice de ciclagem de Finn **[T]**

$$\mathrm{FCI}=\frac{\operatorname{tr}(N)-n}{\operatorname{tr}(N)}=\frac{\sum_i(N_{ii}-1)}{\sum_iN_{ii}}=\frac{T_{cycled}}{TST}$$

- **Contexto:** fração do throughflow que retorna ao ponto de partida. **Uso diagnóstico:** cadeia linear → $\mathrm{FCI}=0$ (verificado); ciclo bidirecional → $\mathrm{FCI}=0{,}230769$, ou seja $43{,}85$ de $TST=190$ é fluxo reciclado. Este índice é o candidato natural a variável de estado na linha L3, ao lado do raio espectral $\rho(W)$.

### E-8.6 Conectância e densidade de ligações **[D]**

$$C_{net}=\frac{L}{S^2}\ \ \text{ou}\ \ \frac{L}{L_{max}},\qquad \text{link density}=\frac{L}{S}$$

- **Contexto:** $L$ ligações, $S$ nós. Conectância baixa em redes grandes = arquitetura modular.

### E-8.7 Diversidade de Shannon e número efetivo de espécies **[D]**

$$H'=-\sum_ip_i\ln p_i,\qquad D=\exp(H')$$

- **Contexto:** $D$ é o número de espécies **equivalentes** — o valor efetivo, não a riqueza observada.
- **Exemplo verificado:** $p=(0{,}5;\ 0{,}3;\ 0{,}15;\ 0{,}05)$ → $H'=1{,}142121$ nats; $D=\exp(H')=3{,}1334043$. Ou seja: **4 espécies observadas se comportam como 3,13 espécies equivalentes.** ✓

### E-8.8 Alometria e abertura **[D]**

$$Y=aM^b\ (b\approx3/4),\qquad O=\frac{J_{in}}{B}\ \text{ou}\ \frac{A}{V}$$

- **Contexto:** $Y$ taxa ou fluxo; $M$ massa; $O$ grau de abertura. O expoente $3/4$ é empírico e sujeito a debate — usar como hipótese, não como lei.

---

# Bloco 9 — Redes cuja estrutura é estado: OTRA e transformidade endógena

> Este bloco é o coração da contribuição original do programa. Duas construções distintas mas unificáveis: **(A)** a transformidade endógena (o coeficiente passa a depender da qualidade do próprio fluxo) e **(B)** o OTRA-V (o acoplamento passa a depender de um funcional com restrições).

## 9A — Transformidade endógena

### E-9.1 Operador de acoplamento endógeno **[H — proposta de modelagem]**

$$b_{ji}(\tau;C)=b_{ji}^{0}\cdot\exp\Big(\sum_kK_{jik}\,\theta_k\Big)\cdot\exp\big(-\gamma[C(W)-C_0]\big),\qquad \theta_k=\ln\frac{\tau_k}{\tau_k^0}$$

- **Componentes:** $b_{ji}^0$ coeficiente de referência; $K\in\mathbb R^{n\times n\times n}$ **tensor de acoplamento** ($K_{jik}$ = sensibilidade logarítmica da transferência $i\to j$ à qualidade do compartimento $k$); $\theta_k$ desvio logarítmico da transformidade; $C(W)$ complexidade estrutural da rede; $\gamma$ sinal da modulação (γ<0 facilita, γ>0 penaliza).
- **Por que a forma exponencial:** garante $b_{ji}\ge0$ (matriz não-negativa, apta a Perron–Frobenius) e torna $K$ diretamente interpretável como **elasticidade**. Se $K_{jik}=0$ recupera-se o modelo linear de E-7.8.
- **Hipótese de estrutura (identificabilidade) [H]:** $K$ de posto baixo, $K_{jik}=\sum_r\lambda_ra_j^rb_i^rc_k^r$, reduzindo $O(n^3)$ parâmetros a $O(rn)$.
- **Exemplo verificado:** $b_{21}^0=0{,}10$, $K_{211}=0{,}5$, $\theta_1=\ln(1{,}2)=0{,}182322$ (transformidade +20%), $\gamma=0{,}30$, $C-C_0=0{,}50$ → fator de qualidade $=1{,}095445$; fator de complexidade $=0{,}860708$; $b_{21}=0{,}094285835$. **Desvio de $-5{,}71\%$ em relação ao modelo linear** — grande o suficiente para ser detectável em dados. ✓

### E-9.2 Sistema fechado e dinâmica **[H]**

Estado estacionário e dinâmica:

$$Y=e+B(Y)Y,\qquad \tau=D_Q^{-1}Y;\qquad \frac{dY}{dt}=F(Y)=e+B(Y)Y-Y$$

### E-9.3 Jacobiano e critério espectral **[T]**

Matriz de realimentação de transformidade $\mathcal D_{jk}=\dfrac{1}{Y_k}\sum_i f_{ji}K_{jik}$, com $f_{ji}=b_{ji}Y_i$:

$$DF=-(I-B-\mathcal D),\qquad \boxed{\text{estabilidade local} \iff \rho(B+\mathcal D)<1}$$

- **Contexto:** o termo $\mathcal D$ é a contribuição **endógena**, ausente no modelo linear. Ele desloca o limiar de instabilidade.
- **Correção espectral de primeira ordem:** com $u,v$ autovetores de Perron à esquerda e à direita de $B$,
$$\rho(B+\mathcal D)\approx\rho(B)+\frac{u^{\!\top}\mathcal Dv}{u^{\!\top}v}$$
O **sinal** de $u^{\!\top}\mathcal Dv$ diz se a endogenia aproxima ou afasta o sistema do colapso.
- **Exemplo verificado:** $B+\mathcal D=\begin{pmatrix}0&0{,}15\\0{,}50&0\end{pmatrix}$ → $\lambda=\pm0{,}273861$, $\rho=0{,}273861<1$. Ponto fixo localmente assintoticamente estável. ✓

### E-9.4 Amplificador em série de Neumann **[T]**

$$\mathcal A=\frac{dY^*}{de}=(I-B-\mathcal D)^{-1}=(I-B)^{-1}(I-L\mathcal D)^{-1}=L\sum_m(\mathcal DL)^m$$

- **Interpretação:** $L$ é a ordem zero (Leontief); cada $(\mathcal DL)^m$ é um ciclo de correção de qualidade de ordem $m$. Permite decompor a resposta do sistema em contribuições por número de voltas na rede.

### E-9.5 Existência, unicidade e multiestabilidade **[T]**

Com $G(Y)=(I-B(Y))^{-1}e$ e $DG=L\mathcal D$: se existe conjunto compacto convexo $\Omega$ invariante por $G$ com $\|L\mathcal D\|<1$ em $\Omega$, o ponto fixo é **único** (Banach). Sem a contração, a existência segue de Brouwer mas a unicidade pode falhar — interpretable como **multiestabilidade de regimes de qualidade**.

### E-9.6 Complexidade como correção de posto 1 **[T] (Sherman–Morrison)**

O termo $\exp(-\gamma[C-C_0])$ acrescenta a $\mathcal D$ o termo de posto 1 $-\gamma(BY)(\nabla C)^{\!\top}$. Com $M=I-B-\mathcal D$:

$$(M+\gamma(BY)(\nabla C)^{\!\top})^{-1}=M^{-1}-\frac{\gamma\,M^{-1}(BY)(\nabla C)^{\!\top}M^{-1}}{1+\gamma(\nabla C)^{\!\top}M^{-1}(BY)}$$

**Condição explícita de bifurcação induzida pela complexidade:**

$$\boxed{1+\gamma(\nabla C)^{\!\top}M^{-1}(BY)=0}$$

- **Contexto:** este é o resultado mais útil do bloco — diz, em forma fechada, quando a complexidade estrutural da própria rede destrói o regime estacionário.

## 9B — OTRA-V (redes adaptativas com restrições)

### E-9.7 Espaço admissível dos acoplamentos **[D]**

$$\mathcal A=\Big\{A:\ a_{ij}\ge0,\ \sum_ia_{ij}\le B_j\Big\}$$

- **Componentes:** $B_j$ orçamento máximo de alocação do compartimento doador $j$.
- **Contexto:** sem esta restrição, o gradiente irrestrito gera coeficientes negativos, transferências maiores que a energia disponível, criação aparente de biomassa e especialização extrema seguida de colapso.

### E-9.8 Funcional ecoenergético **[C]**

$$\boxed{\ \mathcal J(x,A)=P_{use}(x,A)-C_{maint}(x,A)-C_{adapt}(A)-\mu\,R_{bal}(x,A)+\rho\,\mathcal R(A,x)\ }$$

com

$$C_{adapt}(A)=\frac{\lambda}{2}\|A\|_F^2,\qquad R_{bal}(x,A)=\frac12\big\|S\,v(x,A)+u-\ell\big\|^2$$

- **Componentes:** $P_{use}$ potência útil; $C_{maint}$ custo de manutenção; $C_{adapt}$ custo de modificar a rede (Frobenius); $R_{bal}$ violação do balanço estequiométrico ($S$ matriz estequiométrica, $v$ fluxos internos, $u$ entradas, $\ell$ perdas); $\mathcal R$ termo de resiliência; $\mu,\rho$ pesos.
- **Contexto:** substitui a "maximização de dissipação" por algo dimensionalmente definido, dependente de restrições, mensurável e falsificável.

### E-9.9 Dinâmica projetada **[C]**

$$\varepsilon\dot A=\Pi_{T_{\mathcal A}(A)}\big[M(A,x)\,\nabla_A\mathcal J(x,A)\big]$$

- **Componentes:** $\varepsilon>0$ escala adaptativa (pequena ⟺ separação de escalas); $M\succeq0$ matriz de mobilidade; $T_{\mathcal A}(A)$ cone tangente ao conjunto admissível; $\Pi_{T_{\mathcal A}}$ projeção no cone tangente.
- **Correção central:** transforma o operador heurístico E-6.3 em **fluxo de gradiente restrito**. É isto que garante $a_{ij}\ge0$ e $\sum_ia_{ij}\le B_j$ automaticamente.

### E-9.10 Monotonicidade condicionada **[C — teorema-alvo]**

Se $x^*(A)$ é equilíbrio estável diferenciável, a adaptação é lenta (H5), $M\succeq0$ e $\widehat{\mathcal J}(A)=\mathcal J(x^*(A),A)$:

$$\frac{d\widehat{\mathcal J}}{dt}=\frac1\varepsilon\nabla_A\widehat{\mathcal J}^{\!\top}\Pi_{T_{\mathcal A}(A)}M\,\nabla_A\widehat{\mathcal J}\ \ge\ 0$$

Se $\mathcal A$ for compacto, $\widehat{\mathcal J}$ limitada superiormente e as soluções existirem globalmente, então $\widehat{\mathcal J}(A(t))\to\mathcal J_\infty$ e, pelo princípio de invariância de LaSalle para sistemas projetados, os pontos-limite satisfazem o estacionário de Karush–Kuhn–Tucker:

$$0\in-\nabla_A\widehat{\mathcal J}(A)+N_{\mathcal A}(A)$$

onde $N_{\mathcal A}(A)$ é o cone normal.
**Consequência:** o sistema **não** maximiza a dissipação — ele executa uma subida restrita de uma quantidade ecoenergética definida operacionalmente. Isto fornece a noção de **ótimo ecológico sob restrições** que faltava.

### E-9.11 Estimação do gradiente por perturbação local **[D]**

$$\widehat{\nabla}_{a_{ij}}\mathcal J=\frac{\widehat{\mathcal J}(A+\delta E_{ij})-\widehat{\mathcal J}(A-\delta E_{ij})}{2\delta}$$

- **Contexto biológico:** cada ligação não precisa conhecer o estado global da rede — basta comparar desempenhos de pequenas alterações locais. Torna o modelo mecanisticamente plausível.

---

# Bloco 10 — Potência viável × resiliência sob perturbação ambiental

### E-10.1 Dinâmica ecológica estocástica **[D]**

$$dx_t=f(x_t,A_t,\xi_t)\,dt+\sigma G(x_t,A_t)\,dW_t+H(x_{t^-},Z_t)\,dN_t$$

- **Componentes:** $f$ crescimento/consumo/mortalidade/reciclagem; $\sigma\ge0$ intensidade do ruído; $G$ quais componentes são afetados; $\xi_t$ variáveis ambientais explícitas; $N_t$ processo de contagem (choques); $H$ perda do choque.

### E-10.2 Ruído multiplicativo e correlação ambiental **[D]**

$$dx_i=f_i(x,A,\xi)\,dt+\sigma_ix_i\,dW_i;\qquad dx=f\,dt+\operatorname{diag}(x)\Sigma\,dW,\quad Q=\Sigma\Sigma^{\!\top}$$

- **Contexto:** o ruído multiplicativo preserva a positividade das populações — o ruído aditivo não. Em $Q$: $Q_{ij}>0$ respostas semelhantes; $Q_{ij}<0$ respostas compensatórias; $Q_{ij}=0$ independentes. **Duas redes com a mesma variância ambiental mas correlação diferente têm resiliências muito diferentes** — é por isso que $Q$ é parâmetro central da linha L1.

### E-10.3 Perturbação "colorida" (Ornstein–Uhlenbeck) **[D]**

$$d\xi_t=-\frac{1}{\tau_\xi}\xi_t\,dt+\sqrt{\frac{2\sigma^2}{\tau_\xi}}\,dW_t$$

- **Componentes:** $\sigma^2$ **intensidade**; $\tau_\xi$ **persistência** (tempo de correlação); $1/\tau_\xi$ taxa de retorno do ambiente à média.
- **Contexto:** eventos reais têm duração e memória. **Uma perturbação moderada mas persistente pode ser mais perigosa que uma forte e breve.** A hipótese passa a ser $\rho^\star=\rho^\star(\sigma,\tau_\xi,Q)$.

### E-10.4 Escolha do ruído para populações **[D]**

| Forma | Quando usar |
|---|---|
| $dx_i=f_i\,dt+\sigma_ix_i\,dW_i$ | ruído proporcional ao estoque (demográfico); preserva $x_i>0$ |
| $dx=f\,dt+\operatorname{diag}(x)\Sigma\,dW$ | quando a **correlação** entre espécies importa |
| $d\xi=-\xi\,dt/\tau_\xi+\ldots$ | quando o ambiente tem memória |
| $+\,H\,dN_t$ | secas, incêndios, inundações, introduções súbitas |

Escolher errado invalida a interpretação ecológica mesmo que a matemática feche.

### E-10.5 Perfil de perturbação **[D]**

$$\mathcal E=\big(\sigma,\ \tau_\xi,\ \lambda_J,\ \mathbb E[Z],\ \operatorname{Var}(Z),\ Q\big)$$

com salto $x_i(t^+)=(1-Z_i)x_i(t^-)$, $0\le Z_i\le1$. A persistência depende de **todo o perfil**, não de $\sigma$ isolado.

### E-10.6 Funcional robusto **[C]**

$$\boxed{\ \mathcal J_{rob}(A;\sigma)=\mathbb E[\overline P_{net}]-\frac{\gamma}{2}\operatorname{Var}(\overline P_{net})-\chi\,p_{ext}(A;\sigma)+\rho\,\mathbb E[\mathcal R]\ }$$

$$P_{net}=P_{use}-C_{maint}-C_{adapt},\qquad p_{ext}(A;\sigma)=\mathbb P_A\big[\min_ix_i(t)<x_{i,crit}\ \text{para algum }t\le T\big]$$

- **Parâmetros:** $\gamma$ aversão à variabilidade energética; $\chi$ custo da extinção; $\rho$ valor da capacidade de recuperação.
- **Contexto:** maximizar só a média permite soluções de alta potência que colapsam ocasionalmente. Este funcional obriga a rede a evitar variância excessiva, extinções e recuperação lenta.

### E-10.7 Quatro medidas de resiliência (não usar uma só) **[D]**

$$\mathcal R_{loc}=-\max_k\operatorname{Re}\lambda_k\big(D_xf(x^*,A)\big)$$
$$T_{rec}=\inf\Big\{t>t_0:\frac{\|x(t)-x^*\|}{\|x^*\|}\le\delta\Big\},\qquad \mathcal R_{rec}=\frac{1}{1+\mathbb E[T_{rec}]}$$
$$\mathcal R_{res}=1-\frac{\|x(t_0^+)-x(t_0^-)\|}{\|x(t_0^-)\|+\varepsilon_0}$$
$$\mathcal R_{pers}=\mathbb P\big[x_i(t)>x_{i,crit}\ \forall i,\ 0\le t\le T\big]$$

Composto: $\mathcal R=w_1\widehat{\mathcal R}_{loc}+w_2\mathcal R_{rec}+w_3\mathcal R_{res}+w_4\mathcal R_{pers}$, $w_k\ge0$, $\sum_kw_k=1$.
**Protocolo:** fixar normalizações e pesos **antes** dos experimentos, para evitar escolher os pesos depois de ver os resultados.

### E-10.8 Resposta a perturbações fracas — correção em $\sigma^2$ **[C — teorema-alvo]**

Para $\mathbb E[P_{net}(A,\sigma)]=P_0(A)+\frac{\sigma^2}{2}P_2(A)+o(\sigma^2)$ e o funcional análogo para $\mathcal R$, com $A_0^\star$ máximo estrito e $H_0=\nabla_A^2J_0(A_0^\star)$ não singular:

$$\boxed{\ A^\star(\sigma)=A_0^\star-\frac{\sigma^2}{2}H_0^{-1}\nabla_AJ_2(A_0^\star)+o(\sigma^2)\ }$$

- **Previsão quantitativa:** a primeira correção da organização ótima sob perturbação Gaussiana simétrica fraca é de ordem $\sigma^2$, **não** de ordem $\sigma$ — porque perturbações centradas têm média nula e o efeito de primeira ordem desaparece.
- **Exemplo verificado (modelo brinquedo):** $\mathcal J(A;\sigma)=-A^2+\frac{\sigma^2}{2}(-A)$, cujo ótimo exato é $A^\star=-\sigma^2/4$. A fórmula acima reproduz $-0{,}000625$ ($\sigma=0{,}05$), $-0{,}0025$ ($0{,}10$), $-0{,}01$ ($0{,}20$), $-0{,}04$ ($0{,}40$) — **erro exatamente zero** em todos os pontos. ✓

### E-10.9 Peso ótimo da resiliência **[C]**

$$A^\star(\rho,\sigma)=\arg\max_{A\in\mathcal A}\Big\{\mathbb E[P_{net}]+\rho\,\mathbb E[\mathcal R]-\chi p_{ext}\Big\},\qquad \rho^\star(\sigma)=\arg\max_{\rho\ge0}\mathcal V\big(A^\star(\rho,\sigma);\sigma\big)$$

com desempenho **fora da amostra** $\mathcal V=\mathbb E[P_{net}]-\chi p_{ext}-\zeta\mathbb E[T_{rec}]$.

- **Distinção importante:** $\rho$ organiza a adaptação **interna**; $\rho^\star$ é escolhida pelo desempenho final sob ambientes **não** usados na calibração.
- **Hipóteses testáveis:** $H_1: d\rho^\star/d\sigma>0$ em faixa intermediária; $H_0: d\rho^\star/d\sigma=0$; $H_2: \rho^\star(\sigma)$ tem máximo antes de $\sigma_c$ (perto do colapso, investir em redundância já não basta).

### E-10.10 Limiar crítico **[C]**

$$\tau_{\partial\mathcal S}=\inf\{t\ge0:x_t\notin\mathcal S\},\quad \mathcal S=\{x:x_i\ge x_{i,crit}\},\quad p_{safe}(A,\sigma,T)=\mathbb P_A[\tau_{\partial\mathcal S}>T]$$

$$\sigma_c(A)=\sup\{\sigma:p_{safe}(A,\sigma,T)\ge1-\alpha\},\qquad \boxed{\ \sigma_c^\star=\sup_{A\in\mathcal A}\sigma_c(A)\ }$$

- **Interpretação:** $\sigma_c^\star$ responde "qual a maior intensidade de perturbação que **alguma** configuração admissível consegue suportar com probabilidade mínima de persistência?".
- **Exemplo verificado (modelo brinquedo):** $p_{safe}(\sigma)=\exp\!\big(-\sigma^2/2s_0^2\big)$ com $s_0=0{,}30$. Para $1-\alpha=0{,}90$ → $\sigma_c=0{,}30\sqrt{-2\ln(0{,}90)}=0{,}137713$. Acima disso nenhuma configuração garante 90% de persistência. ✓

### E-10.11 Fronteira de Pareto potência–resiliência **[C]**

$$\mathcal P_\sigma=\{A\in\mathcal A:\ A\text{ não é dominada}\},\qquad A_1\succ A_2\iff \overline P(A_1)\ge\overline P(A_2)\ \wedge\ \mathcal R(A_1)\ge\mathcal R(A_2)$$

Separar explicitamente os extremos:

$$A_P^\star=\arg\max_A\mathbb E[P_{net}],\qquad A_R^\star=\arg\max_A\sigma_c(A)$$

- **Previsão:** à medida que $\sigma$ aumenta, o ponto selecionado desloca-se ao longo da fronteira: *alta potência $\to$ maior redundância $\to$ maior persistência*. Mas a própria fronteira pode se contrair perto do limiar — nesse caso **toda** configuração perde simultaneamente potência e resiliência.

### E-10.12 Teorema-alvo: adaptação robusta local **[C]**

Sob (i) medida invariante única $\pi_{A,\sigma}$ vizinha de $A_0^\star$; (ii) dependência suave de $A$ e $\sigma^2$; (iii) ergodicidade exponencial; (iv) funcional instantâneo suave e integrável; (v) $A_0^\star$ máximo estrito do funcional médio determinístico; (vi) Hessiana negativa definida no cone tangente:

$$\overline{\mathcal J}(A,\sigma)=\int j(x,A)\,\pi_{A,\sigma}(dx)\ \Longrightarrow\ A^\star(\sigma)=A_0^\star+O(\sigma^2)$$

E, **se o termo de segunda ordem favorecer maior resiliência estrutural**, $\mathcal R(A^\star(\sigma))\ge\mathcal R(A_0^\star)$ para $\sigma$ pequeno.
**Transição estabelecida:** *ótimo determinístico de potência $\to$ ótimo estocástico potência-resiliência.*

### E-10.13 Indicadores de alerta precoce **[D]**

| Indicador | Sinal de aproximação do colapso |
|---|---|
| $\mathcal R_{loc}=-\max\operatorname{Re}\lambda(J_x)$ | $\to 0$ (retorno cada vez mais lento) |
| $\operatorname{Var}(x_i)$ | $\uparrow$ |
| $\operatorname{Corr}\big(x_i(t),x_i(t+\Delta t)\big)$ | $\uparrow$ (memória crescente) |
| $T_{rec}$ | $\uparrow$ |
| $\operatorname{Skew}(x_i)$ | muda de sinal na fronteira da bacia |

**Regra de interpretação:** nenhum indicador isolado prova transição. O diagnóstico exige **concordância** entre estabilidade local, permanência, distribuição dos tempos de saída e estrutura da rede.

### E-10.14 Objetos matemáticos novos que a linha L1 deve produzir **[C]**

| Objeto | Definição | Significado |
|---|---|---|
| $\rho^\star(\sigma)$ | E-10.9 | curva de investimento ótimo em resiliência |
| $\sigma_c(A)$ | E-10.10 | capacidade ambiental crítica de uma arquitetura |
| $\mathcal P_\sigma$ | E-10.11 | fronteira potência-resiliência dependente do ambiente |
| $A^\star(\sigma)$ | E-10.12 | arquitetura ecoenergética ótima sob perturbação |

### E-10.15 Conjectura central refinada **[C]**

$$\boxed{\ \text{A adaptação ecológica não maximiza potência isoladamente;}\atop\text{ela se desloca sobre uma fronteira potência-resiliência determinada pelo regime ambiental.}\ }$$

- Ambientes estáveis: $A^\star\approx\arg\max_A P_{net}$ (domina a eficiência).
- Ambientes variáveis: $A^\star\approx\arg\max_A\big[\mathbb E(P_{net})-\frac{\gamma}{2}\operatorname{Var}(P_{net})-\chi p_{ext}+\rho\mathcal R\big]$.

---

# Bloco 11 — Mudança de escala: lumpability, coarse-graining e ORE-F

### E-11.1 Gerador microscópico **[D]**

$$\frac{d}{dt}\mathbb E[f(X_t)]=\mathbb E[(Lf)(X_t)],\qquad L_{xy}\ge0\ (x\ne y),\ \ \sum_yL_{xy}=0$$

### E-11.2 Pushforward (agregação exata da distribuição) **[T] (Proposição 1)**

$$\nu_t(y)=\sum_{x:C(x)=y}\mu_t(x)=C_\#\mu_t,\qquad \mathbb E_{\nu_t}[g]=\mathbb E_{\mu_t}[g\circ C]$$

- **Atenção crucial:** isto é **exato para a distribuição instantânea**, mas **não** implica que $Y_t=C(X_t)$ seja Markoviano.

### E-11.3 Projeção condicionada e lifting **[D]**

$$(P_\rho f)(x)=\mathbb E_\rho[f(X)\mid C(X)=C(x)],\qquad (R_\rho\nu)(x)=\nu(C(x))\,\rho(x\mid C(x))$$

- **Propriedades:** $C_\#R_\rho\nu=\nu$ sempre; mas $R_\rho C_\#\mu=\mu$ **somente se** $\mu$ tiver a distribuição condicional de referência dentro de cada fibra.

### E-11.4 O operador ORE-F **[D]**

$$\boxed{\ \mathcal R_{C,\rho,\Delta t}(L,\mu)=\big(C,\ L_{eff},\ \eta_{mem},\ \mathcal B,\ \mathcal D\big)\ }$$

- **Componentes:** $C$ mapa de agregação; $L_{eff}$ gerador macro exato (quando existe) ou efetivo aproximado **explicitamente rotulado**; $\eta_{mem}$ termo de memória ou diagnóstico de não-Markovianidade; $\mathcal B$ vetor de balanços de matéria/energia a preservar; $\mathcal D$ diagnóstico de perda de informação/irreversibilidade.
- **Aviso essencial:** $\mathcal R$ **não é um operador único sem escolhas**. Depende da partição, da distribuição de referência, da janela temporal, das variáveis conservadas e da classe de aproximação. Uma teoria deve estudar a **sensibilidade a essas escolhas**.

### E-11.5 Condição de lumpability forte **[T] (Proposição 2)**

$$\sum_{z:C(z)=b}L_{xz}=\text{constante}\quad\forall\,x\text{ com }C(x)=a\ \ \forall\,a,b\ \Longrightarrow\ (L_C)_{ab}=\sum_{z:C(z)=b}L_{xz}$$

- **Contexto:** só então o processo agregado é Markoviano para **toda** distribuição inicial, e o gerador macro é exato. Se falhar, **não** se deve esconder o problema ajustando parâmetros.

### E-11.6 Contraexemplo de não-fechamento **[T] (teorema negativo) — verificado**

Microestados $x_0,x_1\in A$; $x_2,x_3\in B$. Gerador:

$$L=\begin{pmatrix}-1&0&1&0\\0&-4&0&4\\1&0&-1&0\\0&1&0&-1\end{pmatrix}$$

Taxas de saída de $A$ para $B$: $x_0\to1{,}0$; $x_1\to4{,}0$. **Spread $=3\ne0$ ⟹ lumpability forte violada.**

- **Consequência:** se o sistema acabou de entrar em $A$ por um caminho que favorece $x_0$, a probabilidade de sair difere daquela após uma história que favorece $x_1$. **O macroestado $A$, sozinho, não contém informação suficiente para prever a próxima transição.**
- **Correções possíveis:** (i) refinar a partição; (ii) adicionar variável auxiliar que estime a composição condicional; (iii) usar modelo com memória; (iv) aceitar aproximação Markoviana **quantificando o erro**.
- Verificado: geradora válida (linhas somam zero, fora da diagonal não negativa) e lumpability efetivamente violada. ✓

### E-11.7 Dinâmica projetada com memória (Mori–Zwanzig) **[D]**

$$\frac{d}{dt}A_t=\text{termo instantâneo}+\int_0^TK(t-s)A_s\,ds+F_t$$

- **Componentes:** $A_t$ observáveis macro; $K$ núcleo de memória; $F_t$ força residual.
- **Aviso:** isto é uma **estrutura**, não uma fórmula universal pronta para qualquer ecossistema. A forma concreta depende do espaço de observáveis, da projeção e do gerador.

### E-11.8 Auditoria termodinâmica **[T]**

Produção de entropia estocástica para processo de Markov contínuo em rede:

$$\dot S_{tot}=k_B\sum_{x<y}\big(p_xk_{xy}-p_yk_{yx}\big)\log\frac{p_xk_{xy}}{p_yk_{yx}}$$

Diagnóstico obrigatório do coarse-graining:

$$\Delta_{hid}=\dot S_{micro}-\dot S_{macro}$$

- **Regra:** o $\mathcal D$ do ORE-F deve registrar (i) $\dot S_{micro}$ no modelo de referência; (ii) $\dot S_{macro}$ inferida; (iii) $\Delta_{hid}$; (iv) incerteza de inferência. **Não** chamar $\Delta_{hid}$ de "entropia perdida" sem declarar a definição operacional e provar a não-negatividade no modelo usado.
- **Mecanismo:** correntes opostas e ciclos internos podem desaparecer ao agrupar estados — ver E-5.7 (afinidades de ciclo) e E-8.5 (FCI). **Uma teoria que reporta apenas transições macro não pode presumir que contabilizou toda a irreversibilidade microscópica.**

### E-11.9 Proposição de perda de irreversibilidade **[T] (Proposição 3)**

Sob hipóteses adequadas de coarse-graining, a informação relativa entre distribuições de trajetórias diretas e reversas **não aumenta** sob mapa determinístico de observação (desigualdade de processamento de dados). Logo a irreversibilidade inferida da trajetória agregada não excede a da trajetória completa.
**Cuidado:** traduzir isto em taxa de produção de entropia exige definir processo estacionário, reversão temporal, observação e limites de tempo.

### E-11.10 Preservação de balanços **[T] (Proposição 4)**

Se $q(x)=Q(C(x))$ — a quantidade é função apenas do macroestado — então seu valor instantâneo é recuperável exatamente do macro. **Mas** isto isoladamente não garante que sua derivada seja determinada por $Y_t$: é necessário que o **fluxo líquido condicionado** ao macroestado seja função macro, ou que as variáveis de fluxo sejam adicionadas ao macroestado.

### E-11.11 Não-comutatividade da renormalização **[C]**

$$\mathcal R_{C_2}\circ\mathcal R_{C_1}\ \ne\ \mathcal R_{C_2\circ C_1}$$

- **Contexto:** se a primeira etapa descarta correlações, memória ou fluxos não retidos, as duas rotas de agregação divergem. **Isto é hipótese de pesquisa mensurável, não falha automaticamente evitável.** A Conjectura B afirma que variáveis-resumo suficientes tornam a composição aproximadamente consistente: $d\big(\mathcal R_{C_2}(\mathcal R_{C_1}(L)),\mathcal R_{C_2\circ C_1}(L)\big)\le\epsilon$ — a métrica $d$ e as condições de $\epsilon$ ainda precisam ser definidas.

### E-11.12 Critério de seleção da escala **[D]**

$$J(C)=\lambda_1E_{pred}(C)+\lambda_2E_{bal}(C)+\lambda_3E_{thermo}(C)+\lambda_4C_{model}(C)$$

- **Componentes:** $E_{pred}$ erro preditivo fora da amostra; $E_{bal}$ violação dos balanços; $E_{thermo}$ discrepância termodinâmica; $C_{model}$ custo/complexidade.
- **Recomendação:** pesos e normalizações **antes** da avaliação. Alternativa mais robusta: reportar a **fronteira de Pareto** (análoga à E-10.11) em vez de reduzir tudo a um número.

---

# Bloco 12 — Engenharia ecológica: reatores, transporte e oxigênio

### E-12.1 Reator de mistura completa (CSTR) **[D]**

$$\frac{dC}{dt}=\frac{Q}{V}(C_{in}-C)-kC+S,\qquad \tau=\frac{V}{Q}\ \Longrightarrow\ C_{out}=\frac{C_{in}}{1+k\tau}$$

### E-12.2 Reator plug-flow **[D]**

$$C_{out}=C_{in}e^{-k\tau}$$

- **Contexto comparativo:** para a mesma constante $k$ e o mesmo $\tau$, o plug-flow remove **mais** que o CSTR ($e^{-k\tau}<1/(1+k\tau)$). Esta é a razão de projeto dos wetlands de tratamento lineares.

### E-12.3 Eficiência de remoção e carga **[D]**

$$\eta=\frac{C_{in}-C_{out}}{C_{in}}\times100\%,\qquad L=QC,\qquad L_A=\frac{QC}{A}$$

### E-12.4 Balanço de oxigênio dissolvido e Streeter–Phelps **[T]**

$$\frac{dDO}{dt}=k_2(DO_s-DO)-k_dBOD+P-R;\qquad \frac{dD}{dt}+K_2D=K_1L_0e^{-K_1t}$$

$$\boxed{\ D(t)=\frac{K_1L_0}{K_2-K_1}\big(e^{-K_1t}-e^{-K_2t}\big)+D_0e^{-K_2t}\ }$$

Ponto crítico (sag):

$$t_c=\frac{\ln(K_2/K_1)}{K_2-K_1}$$

- **Componentes:** $D$ déficit de oxigênio ($DO_s-DO$); $K_1$ taxa de decomposição da DBO; $K_2$ taxa de reaeração; $L_0$ DBO última inicial.
- **Exemplo verificado:** $K_1=0{,}23\,\mathrm{dia^{-1}}$, $K_2=0{,}45\,\mathrm{dia^{-1}}$, $L_0=50$ mg/L → $t_c=3{,}050765$ dias, $D_{max}=12{,}669263$ mg/L. Ou seja: a água leva ~3 dias para atingir o pior ponto, e ali perde 12,7 mg/L de oxigênio. ✓

### E-12.5 Sedimentação de Stokes **[D]**

$$v_s=\frac{g(\rho_s-\rho)d^2}{18\mu}$$

- **Contexto:** a razão $d^2$ é decisiva — dobrar o grão de sedimento **quadruplica** a velocidade de sedimentação, e portanto a remoção de fósforo particulado.

### E-12.6 Advecção–dispersão–reação **[D]**

$$\frac{\partial C}{\partial t}+u\frac{\partial C}{\partial x}=D\frac{\partial^2C}{\partial x^2}-kC+S$$

### E-12.7 Leis de Darcy e de Manning **[D]**

$$Q=K\,i\,A\qquad(\text{Darcy});\qquad Q=\frac1nAR^{2/3}S^{1/2}\qquad(\text{Manning})$$

- **Componentes:** $K$ condutividade hidráulica; $i$ gradiente hidráulico; $n$ coeficiente de rugosidade; $R$ raio hidráulico; $S$ declive.
- **Contexto:** definem a **escala física** do projeto — e o princípio de design exige que a escala do projeto $\ge$ a escala do processo dominante.

### E-12.8 Balanço hídrico da bacia **[D]**

$$P+Q_{in}-Q_{out}-ET=\Delta S$$

### E-12.9 Índice de restauração normalizado **[D]**

$$IR=\frac{X_{restaurado}-X_{degradado}}{X_{referência}-X_{degradado}}$$

- **Contexto:** $IR=0$ = estado degradado; $IR=1$ = referência. Sucesso de restauração é **multidimensional** (estrutura + função + resiliência + serviços) — nenhum índice escalar substitui os quatro.

### E-12.10 Otimização de projeto **[D]**

$$\min_{\mathbf u}C(\mathbf u)\quad\text{sujeito a}\quad \mathbf g(\mathbf X,\mathbf u)\le0,\qquad \mathbf x_{t+1}=F(\mathbf x_t,\mathbf u_t),\ \ \mathbf x^\star=F(\mathbf x^\star,\mathbf u)$$

- **Princípios de design traduzidos:** $E_{in}\le E_{available}$; $\tau_{recycling}\approx\tau_{processing}$; pulso $J(t)=\bar J+A\sin(\omega t)$ (marés, cheias/secas); auto-design $\dot{\mathbf p}=g(\mathbf X,\mathbf p)$.

---

# Bloco 13 — Modelagem, calibração e validação

### E-13.1 Modelo geral **[D]**

$$\frac{d\mathbf x}{dt}=\mathbf f(\mathbf x,\mathbf u,\boldsymbol\theta,t)+\boldsymbol\varepsilon(t)$$

- **Componentes:** $\mathbf x$ variáveis de estado; $\mathbf u$ forçantes; $\boldsymbol\theta$ parâmetros; $\mathbf f$ processos; $\boldsymbol\varepsilon$ erro/ruído.
- **Primeiro teste, sempre:** $[dX/dt]=\mathrm{mg\,dia^{-1}}$.

### E-13.2 Fluxos de interação **[D]**

$$F_{ij}=a_{ij}X_i\ (\text{linear});\qquad F_{ij}=a_{ij}X_iX_j\ (\text{interação});\qquad F_{ij}=V_{max}\frac{X_i}{K+X_i}\ (\text{saturação})$$

### E-13.3 Integração numérica (Euler) **[D]**

$$\mathbf x_{k+1}=\mathbf x_k+\Delta t\,\mathbf f(\mathbf x_k,t_k)$$

- **Regra:** $\Delta t$ deve ser compatível com a menor escala temporal do modelo ($\tau_i$ de E-1.4). Para modelos rígidos, usar Runge–Kutta. **Verificação obrigatória:** não-negatividade $\forall t$ e conservação do balanço.

### E-13.4 Equação de sensibilidade **[D]**

$$S_{y,p}=\frac{\partial y}{\partial p},\qquad S^{rel}_{y,p}=\frac{p}{y}\frac{\partial y}{\partial p}\approx\frac{\Delta y/y}{\Delta p/p};\qquad \frac{d\mathbf s_p}{dt}=\frac{\partial\mathbf f}{\partial\mathbf x}\mathbf s_p+\frac{\partial\mathbf f}{\partial p}$$

- **Regra de leitura:** $|S^{rel}|>1$ → parâmetro sensível. A equação de sensibilidade propaga a incerteza pela dinâmica — é o que permite priorizar medições de campo.

### E-13.5 Calibração e critérios **[D]**

$$\hat{\boldsymbol\theta}=\arg\min_{\boldsymbol\theta}J(\boldsymbol\theta),\qquad J(\boldsymbol\theta)=\sum_{i=1}^{n}w_i\big[y_i^{obs}-y_i^{mod}(\boldsymbol\theta)\big]^2$$

$$RSS=\sum_ie_i^2,\quad RMSE=\sqrt{RSS/n},\quad MAE=\frac1n\sum_i|e_i|,\quad AIC=n\ln(RSS/n)+2K,\quad R^2=1-\frac{RSS}{TSS}$$

### E-13.6 Propagação de incerteza **[D]**

$$\operatorname{Var}(y)\approx\nabla_{\theta}y^{\!\top}\Sigma_\theta\nabla_{\theta}y+\operatorname{Var}(\varepsilon)$$

### E-13.7 Equifinalidade e o que a calibração **não** prova **[A]**

- Calibração **melhora o ajuste, mas não prova causalidade.** Parâmetros diferentes podem gerar saídas semelhantes (não-identificabilidade prática).
- $AIC$ **não decide sozinho** qual representação é verdadeira.
- A **estrutura** do modelo (fronteiras, compartimentos, unidades) pode alterar o resultado mais que a precisão de um parâmetro.
- **Verificação** = lógica interna; **validação** = adequação ao propósito; dados de calibração $\neq$ dados de validação.

---

# Apêndice A — Vocabulário de status do programa

| Objeto | Rótulo obrigatório |
|---|---|
| Demonstrado sem hipóteses ecológicas | **teorema** |
| Demonstrado sob hipóteses declaradas | **proposição sob hipóteses** |
| Verificado apenas computacionalmente | **resultado numérico** |
| Afirmação sem demonstração | **conjectura** |
| Leitura conceitual de um resultado | **interpretação** |
| Comparação didática | **metáfora** |

**Regra de ouro:** nenhum resultado numérico deve ser descrito como prova geral.

# Apêndice B — Erros de categoria a evitar

1. Tratar **emergia**, **exergia** e **eco-exergia** como sinônimos. São definições distintas: energia incorporada histórica; trabalho útil máximo; extensão ecológica por composição.
2. Tratar $H'=-\sum p_i\ln p_i$ como entropia física.
3. Assumir que $\Phi=C-A$ (ascendência) é resiliência. Resiliência exige resposta temporal observada (E-10.7).
4. Assumir que eficiência isolada é critério de seleção (E-4.1).
5. Assumir que a Quarta Lei ecológica ($\max Ex_{eco}$ sob restrições) é uma lei física consensual — é **tentativa**.
6. Extrapoliar o regime linear de Onsager (E-4.3) para longe do equilíbrio.
7. Maximizar a dissipação total em vez da potência útil (E-6.4).
8. Somar grandezas de unidades incompatíveis num índice composto sem declarar a normalização.
