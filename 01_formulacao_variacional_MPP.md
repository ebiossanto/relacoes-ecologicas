# 2.1 Formulação Dinâmica e Variacional do Princípio da Máxima Potência (MPP)

> Convenções: $k_B=1$; $x\in\mathbb{R}^n_{\ge0}$ = estoques de energia/biomassa dos compartimentos da rede trófica; $\theta$ = parâmetros de "projeto" (topologia, taxas, alocação). Resultados marcados **[T]** são teoremas/identidades demonstradas aqui; **[H]** são hipóteses; **[A]** são pontos abertos.

---

## 0. Organização da ideia

O "MPP" de Odum mistura **três enunciados diferentes**. A lacuna se fecha quando cada um recebe uma formulação própria:

| Nível | Enunciado | Ferramenta | Resultado |
|---|---|---|---|
| **E1 – Estático** | Dado um fluxo de entrada, a potência útil é máxima quando o acoplamento à carga é "casado" | Termodinâmica linear (Onsager) | Teorema 1: $\eta_{MP}=1/2$ (acoplamento forte) |
| **E2 – Dinâmico-estocástico** | A trajetória mais provável minimiza uma ação; ação = (parte simétrica) − ½(irreversibilidade) | SDE, Onsager–Machlup, Freidlin–Wentzell | Teoremas 3 e 4: função de Lyapunov $V$ e decomposição da ação |
| **E3 – Evolutivo/seletivo** | Sistemas que reinvestem mais potência útil prevalecem | Replicador, Price, dinâmica adaptativa | Teorema 5: potência útil média é função de Lyapunov da dinâmica lenta |

**Tese:** o MPP não é um princípio extremal único e universal. Ele é a composição de (i) uma otimização local de acoplamento (E1), (ii) um princípio de mínima ação que *só* equivale a "máxima produção de entropia" sob uma condição explícita (E2), e (iii) um argumento de seleção que exige a hipótese de **reinvestimento** (E3). Tornar essas hipóteses explícitas é o que transforma a heurística em teorema.

**Hipóteses do modelo**

- **H1** (balanço detalhado local): $J^+_\rho/J^-_\rho=e^{A_\rho}$, afinidades $A_\rho$ em unidades de $k_BT$.
- **H2** (ruído de pequena amplitude, $\varepsilon\to0$): grande desvio / Freidlin–Wentzell.
- **H3** (atividade fixa): a parte simétrica $\mathcal A$ da ação (§3) é a mesma na classe de trajetórias comparadas.
- **H4** (reinvestimento): a taxa de crescimento de um design é proporcional à potência útil reinvestida.
- **H5** (separação de escalas): $\theta$ varia muito mais devagar que $x$.

---

## 1. Modelo de rede trófica

Processos $\rho=1,\dots,m$, matriz estequiométrica $S\in\mathbb{R}^{n\times m}$, fluxos líquidos $J_\rho=J_\rho^+-J_\rho^-$:

$$\dot x = S\,J(x,\theta)=: b(x,\theta).$$

Sob **H1**, a produção de entropia é

$$\sigma=\sum_\rho J_\rho A_\rho=\sum_\rho (J^+_\rho-J^-_\rho)\ln\frac{J^+_\rho}{J^-_\rho}\;\ge 0,$$

(cada termo é da forma $(a-b)\ln(a/b)\ge0$). Particione os processos em entrada $\mathcal I$, trabalho útil/reinvestido $\mathcal U$ e dissipação interna $\mathcal D$. Em regime estacionário:

$$P_{in}=P_u+T\sigma_{int},\qquad \eta=\frac{P_u}{P_{in}},$$

onde $P_u$ é a taxa de energia livre armazenada/exportada em produtos que realimentam o sistema (definição operacional da **potência** de Odum, distinta da dissipação total $T\sigma$).

---

## 2. Nível E1 — Acoplamento ótimo e conflito aparente com Prigogine

### Teorema 1 (potência máxima, regime linear) **[T]**

Dois fluxos acoplados, $J_i=\sum_j L_{ij}X_j$, $L_{12}=L_{21}$, $L$ definida positiva. $X_1>0$ fixo (fonte); $X_2<0$ é a força da carga (o fluxo 2 vai *contra* $X_2$). Potência de saída $P=-J_2X_2$:

$$P(X_2)=-X_2(L_{21}X_1+L_{22}X_2),\qquad \frac{dP}{dX_2}=0\Rightarrow X_2^*=-\frac{L_{21}X_1}{2L_{22}},\qquad P^*=\frac{L_{21}^2X_1^2}{4L_{22}}.$$

Com $q^2=L_{12}^2/(L_{11}L_{22})\in[0,1]$:

$$\eta_{MP}=\frac{P^*}{J_1X_1}=\frac{q^2/4}{1-q^2/2}\;\xrightarrow{q\to1}\;\frac12 .$$

Equivale ao casamento de impedâncias $R_{carga}=r_{int}$ (analogia elétrica de Odum: $P_L=E^2R/(R+r)^2$, máximo em $R=r$, $\eta=1/2$).

### Proposição 2 (MPP × mínima produção de entropia de Prigogine) **[T]**

A produção de entropia é $\sigma=L_{11}X_1^2+2L_{12}X_1X_2+L_{22}X_2^2$. Seu mínimo em $X_2$ ocorre em

$$X_2^{\sigma}=-\frac{L_{12}X_1}{L_{22}}\;\Longleftrightarrow\;J_2=0,$$

isto é, o estado estacionário "livre" de Prigogine (carga que não realiza trabalho). Já $X_2^*=\tfrac12X_2^{\sigma}$. **Não há contradição:** Prigogine responde "o que o sistema faz com uma carga *livre* e forças fixas"; Odum responde "qual carga *é selecionada* quando a potência útil é o que se paga". Longe do equilíbrio o critério de Glansdorff–Prigogine só garante $\delta_X P\le0$ (produção de entropia em excesso), **não** um extremo de $\sigma$ — por isso é preciso o nível E2.

---

## 3. Nível E2 — Ação estocástica, decomposição e função de Lyapunov

### 3.1 Modelo

$$dx=b(x)\,dt+\sqrt{2\varepsilon}\,B(x)\,dW,\qquad D=BB^{\!\top}\succ0 \ (\text{Stratonovich}).$$

A densidade de caminhos satisfaz $\mathbb P[x]\asymp e^{-I[x]/\varepsilon}$ com a ação de Onsager–Machlup / Freidlin–Wentzell

$$I[x]=\frac14\int_0^T(\dot x-b)^{\!\top}D^{-1}(\dot x-b)\,dt .$$

### Teorema 3 (decomposição da ação) **[T]**

Seja $\tilde x(t)=x(T-t)$ o caminho revertido. Então

$$I[\tilde x]-I[x]=\int_0^T\dot x^{\!\top}D^{-1}b\,dt=:W[x],$$

e portanto

$$\boxed{\,I[x]=\mathcal A[x]-\tfrac12 W[x],\qquad \mathcal A[x]=\frac14\int_0^T\!\big(\dot x^{\!\top}D^{-1}\dot x+b^{\!\top}D^{-1}b\big)dt\,}$$

*Demonstração.* $\tfrac14\big[(\dot x+b)^{\!\top}D^{-1}(\dot x+b)-(\dot x-b)^{\!\top}D^{-1}(\dot x-b)\big]=\dot x^{\!\top}D^{-1}b$. Expandir $I$ dá a segunda identidade. $\square$

Pela relação $\ln(\mathbb P[x]/\mathbb P[\tilde x])=W/\varepsilon$ e sob **H1**, $W/\varepsilon$ é a produção de entropia total do caminho (teorema de flutuação; Seifert 2012, Maes–Netočný 2008).

**Corolário (quando "mínima ação" = "máxima produção de entropia")** **[T]**: entre caminhos com mesmos extremos e mesma atividade $\mathcal A$ (**H3**), minimizar $I$ ⇔ maximizar $W$. Este é o conteúdo exato (e as condições) da argumentação MaxEnt de Dewar. Se $\mathcal A$ varia entre os candidatos, a equivalência *falha* — o que explica as controvérsias sobre "MEP".

*Observação (versão exata, não-gaussiana)* **[T]**: para processos de saltos (Gillespie), $H(x,p)=\sum_\rho[k^+_\rho(e^{p\cdot S_\rho}-1)+k^-_\rho(e^{-p\cdot S_\rho}-1)]$ satisfaz $H(x,p)=H(x,-p-\mathbf a)$ quando $S^{\!\top}\mathbf a=A$ (simetria de Gallavotti–Cohen). Afinidades que *não* estão na imagem de $S^{\!\top}$ são as **afinidades de ciclo**: a parte não-conservativa que sustenta circulação nas teias tróficas.

### Teorema 4 (quase-potencial como Lyapunov generalizado) **[T]**

Seja $x^*$ um atrator estável e

$$V(x)=\inf_{\gamma:\,x^*\to x}I[\gamma].$$

Então $V$ resolve Hamilton–Jacobi $\;b\cdot\nabla V+\nabla V^{\!\top}D\nabla V=0$ e, ao longo do fluxo determinístico,

$$\dot V=\nabla V\cdot b=-\nabla V^{\!\top}D\,\nabla V\;\le0,$$

com igualdade só onde $\nabla V=0$. *(Hamiltoniano: $p=\tfrac12D^{-1}(\dot x-b)$, $H=p\cdot b+p^{\!\top}Dp$; $V$ é a solução com $p=\nabla V$.)* O caminho de flutuação "morro acima" é $\dot x=b+2D\nabla V$ (reverso do relaxamento no caso reversível $b=-D\nabla V$).

Decomposição de Ao/Graham: $b=-(D+Q)\nabla\phi$, $Q^{\!\top}=-Q$. A parte $D\nabla\phi$ é gradiente (reversível, sem produção de entropia líquida em ciclos) e $Q\nabla\phi$ é a circulação dissipativa — é aí que reside a "potência" que mantém o ecossistema longe do equilíbrio.

**Importante:** $V$ é o análogo *dinâmico* da energia livre; $\Phi=\nabla V^{\!\top}D\nabla V$ é a taxa de dissipação do potencial. **Não** é igual à potência útil $P_u$; a ponte entre os dois é o nível E3.

---

## 4. Nível E3 — Seleção entre projetos: o MPP como Lyapunov lenta

### Teorema 5 (Fisher–Odum) **[T]**

Sejam $K$ projetos com potência útil estacionária $P_k=P_u(x_k^*(\theta_k))$ e abundâncias $n_k$. Sob **H4**,

$$\dot n_k=n_k\big(\gamma P_k-\delta(N)\big),\qquad N=\sum n_k,$$

onde a perda $\delta$ é comum (recurso compartilhado). As frações $p_k=n_k/N$ obedecem $\dot p_k=\gamma p_k(P_k-\bar P)$, $\bar P=\sum p_kP_k$, logo

$$\boxed{\;\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ \ge 0\;}$$

*Demonstração.* $\dot{\bar P}=\sum\dot p_kP_k=\gamma\sum p_k(P_k-\bar P)P_k=\gamma\,\mathrm{Var}_p(P)$. $\square$

Se o máximo $P_{k^*}$ é único e $p_{k^*}(0)>0$, então $p_{k^*}\to1$.

### Versão contínua **[T/H]**

Com $\theta\in\mathbb{R}^d$ evoluindo por dinâmica adaptativa (H5), $\dot\theta=\Gamma\nabla_\theta P_u(\theta)$, $\Gamma\succ0$:

$$\dot P_u=\nabla P_u^{\!\top}\Gamma\nabla P_u\ge0 .$$

Com mutações difusivas, $d\theta=\Gamma\nabla P_u\,dt+\sqrt{2\mu}\,dW$ tem densidade estacionária $\rho_{ss}(\theta)\propto e^{P_u(\theta)/\mu}$ (se $\Gamma=I$): o projeto mais provável é $\arg\max P_u$, e concentra-se nele quando $\mu\to0$. **Esta é a formulação precisa de "sistemas que maximizam potência prevalecem".**

### Critério de potência **sob restrição** **[T]**

Como $P_u=P_{in}-T\sigma_{int}$, maximizar $P_u$ **não** é maximizar a dissipação total: há um *trade-off* (Teorema 1). Em termos de $\theta$ (ex.: carga $X_2$), $\partial_\theta P_u=0$ dá casamento de carga; o Hamiltoniano de controle $\mathcal H=P_u(x,u)+\lambda\cdot b(x,u)$ (Pontryagin) estende isso a trajetórias: $\partial_u\mathcal H=0$, $\dot\lambda=-\partial_x\mathcal H$.

---

## 5. Exemplo analítico completo: cadeia trófica de dois níveis

$$\dot x_1=x_1(r_1-a_{11}x_1-\alpha x_2),\qquad \dot x_2=x_2(-r_2+e\,\alpha\,x_1).$$

($x_1$ = presa/produtor, $x_2$ = consumidor, $e$ = eficiência de conversão, $\alpha$ = taxa de ataque = parâmetro de projeto $\theta$.)

**Lyapunov (Volterra)** **[T]**: com $x^*$ interior,

$$V=e\Big(x_1-x_1^*-x_1^*\ln\tfrac{x_1}{x_1^*}\Big)+\Big(x_2-x_2^*-x_2^*\ln\tfrac{x_2}{x_2^*}\Big)\Rightarrow\dot V=-e\,a_{11}(x_1-x_1^*)^2\le0 .$$

**Potência do nível 2** (fluxo energético que sustenta o consumidor): $P_2=e\alpha x_1^*x_2^*=r_2x_2^*$, com $x_1^*=r_2/(e\alpha)$, $x_2^*=(r_1-a_{11}x_1^*)/\alpha$. Com $s=1/\alpha$:

$$P_2(s)=r_1r_2\,s-\frac{a_{11}r_2^2}{e}\,s^2\;\Rightarrow\; s^*=\frac{e\,r_1}{2a_{11}r_2},\qquad P_2^*=\frac{e\,r_1^2}{4a_{11}},\qquad x_1^*=\frac{K}{2},\ K=\frac{r_1}{a_{11}}.$$

**Resultado:** o projeto de máxima potência estabiliza a presa em $K/2$ — o ponto de **rendimento máximo sustentável** da logística, onde a produção $r_1x_1-a_{11}x_1^2$ é máxima. Aqui o MPP deixa de ser metáfora: é um teorema do modelo, composto por Volterra (E2) + otimização de $\alpha$ (E1/E3).

---

## 6. Limites de validade e contraexemplos

1. **Seleção por eficiência**: em ambientes estruturados/espaciais ou limitados por *rendimento* (não por taxa), estratégias de alto rendimento e baixa taxa vencem (ex.: Pfeiffer, Schuster & Bonhoeffer 2001). H4 falha nesses casos — o MPP vale para ambientes bem misturados e limitados por taxa.
2. **MEP universal é falso**: o Corolário do Teorema 3 mostra a condição $\mathcal A=$ const.
3. **Sem unicidade do atrator** ($V$ vira função multivalorada; há várias bacias): $\bar P$ pode ficar presa em máximos locais.
4. **Eficiência $1/2$** é do regime linear e acoplamento forte; fora dele (Curzon–Ahlborn $1-\sqrt{T_c/T_h}$ em motor endorreversível; Esposito et al. 2009) o valor muda.

## 7. Pontos abertos **[A]**

- Derivar **H4** a partir de balanços explícitos de massa-energia com competição (em vez de postulá-la).
- Unificar $V(x;\theta)$ (rápida) e $P_u(\theta)$ (lenta) numa única função $\Phi(x,\theta)$ com $\dot\Phi\le0$ sob H5 (média estocástica / homogeneização).
- Condições sob as quais $\mathcal A$ é aproximadamente constante em redes tróficas reais.
- Calibração com redes empíricas (Ecopath, matrizes de fluxo de Ulanowicz).
- Versão com ruído demográfico $D=\mathrm{diag}(x_i)$ (singular na fronteira) e extinções.

## Referências sugeridas (verificar edições)

Lotka (1922); Odum & Pinkerton (1955); Odum (1996, *Environment, Power and Society*); Onsager & Machlup (1953); Glansdorff & Prigogine (1971); Freidlin & Wentzell (1984); Graham & Tél (1984); Ao (2004); Dewar (2003, 2005); Maes & Netočný (2008); Seifert (2012, *Rep. Prog. Phys.*); Esposito, Lindenberg & Van den Broeck (2009); Curzon & Ahlborn (1975); Fisher (1930); Price (1970); Dieckmann & Law (1996); Volterra (1931); Pfeiffer, Schuster & Bonhoeffer (2001).
