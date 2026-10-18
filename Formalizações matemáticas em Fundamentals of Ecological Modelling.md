# Formalizações matemáticas em *Fundamentals of Ecological Modelling*

**Sven Erik Jørgensen e Giuseppe Bendoricchio — Elsevier, 3ª edição, 2001.** A edição tem 530 páginas e foi concebida como uma introdução prática à construção de modelos ecológicos, com procedimentos de formulação, processos matemáticos, calibração, sensibilidade e validação. [2]

A página atual da Elsevier apresenta a **4ª edição, de 2011**, agora atribuída a S. E. Jørgensen, com capítulos adicionais sobre modelos individuais, modelos estruturalmente dinâmicos e modelos espaciais. [1] O levantamento abaixo usa a organização e o foco da **3ª edição de 2001**, complementando os capítulos técnicos recorrentes na 4ª edição.

O princípio central do livro é que um modelo ecológico deve transformar um problema ambiental em:

\[
\text{problema}\rightarrow\text{diagrama conceitual}\rightarrow\text{variáveis de estado}\rightarrow\text{equações}\rightarrow\text{parâmetros}\rightarrow\text{simulação}\rightarrow\text{verificação/calibração/validação}.
\]

## 1. Componentes básicos de um modelo

Uma formulação geral pode ser escrita como:

\[
\frac{d\mathbf x}{dt}=\mathbf f(\mathbf x,\mathbf u,\boldsymbol\theta,t)+\boldsymbol\varepsilon(t).
\]

### O que é cada componente

- **\(\mathbf x(t)\): vetor de variáveis de estado.** Contém as quantidades que descrevem o estado do ecossistema, como biomassa de algas, concentração de fósforo, oxigênio dissolvido, DBO, número de peixes ou concentração de um contaminante.
- **\(t\): tempo.** Pode ser medido em horas, dias, meses ou anos.
- **\(d\mathbf x/dt\): taxa de mudança.** Indica quanto cada variável de estado aumenta ou diminui por unidade de tempo.
- **\(\mathbf u(t)\): funções de forçamento.** São entradas externas conhecidas ou prescritas, como radiação, temperatura, vazão, carga de nutrientes, precipitação, pesca ou descarga de poluentes.
- **\(\boldsymbol\theta\): parâmetros.** Coeficientes que caracterizam processos, como taxa de crescimento, mortalidade, meia-saturação, reaeração, decomposição e eficiência de conversão.
- **\(\mathbf f\): estrutura/processos do modelo.** Reúne produção, consumo, respiração, advecção, sedimentação, reações químicas e transformações biogeoquímicas.
- **\(\boldsymbol\varepsilon(t)\): erro ou ruído.** Representa processos não observados, erro de medição e variabilidade não explicada. Em um modelo determinístico simples pode ser omitido.

O livro diferencia **variáveis de estado**, **forçantes**, **parâmetros**, **condições iniciais**, **condições de contorno**, **submodelos** e **saídas**. Confundir esses papéis produz modelos difíceis de calibrar e biologicamente ambíguos.

## 2. Balanços de massa e matéria

| Equação/conta | O que calcula | Significado de cada componente | Capítulo/seção |
|---|---|---|---|
| \(\dfrac{dm}{dt}=\text{entrada}-\text{saída}\) | Conservação da massa total. | \(m\): massa no sistema; entrada: massa que cruza a fronteira para dentro; saída: massa que deixa o sistema. | **Cap. 2.12 — Modelling Constraints** |
| \(V\dfrac{dc}{dt}=\text{entrada}-\text{saída}\) | Variação da concentração em um volume constante. | \(V\): volume; \(c\): concentração; os fluxos devem ter unidades de massa por tempo. | **Cap. 2.12** |
| \(V\dfrac{dc}{dt}=\text{entrada}-\text{saída}+\text{formação}-\text{transformação}\) | Balanço de uma substância que pode ser criada/produzida ou transformada internamente. | **formação**: produção da substância; **transformação**: consumo, reação, mineralização ou conversão para outra forma química. | **Cap. 2.12; Cap. 3A–3B** |
| \(A\dfrac{dm_A}{dt}=\text{entrada}-\text{saída}+\text{formação}-\text{transformação}\) | Balanço em ecossistemas terrestres por unidade de área. | \(A\): área; \(m_A\): massa por unidade de área. | **Cap. 2.12** |
| \(\dfrac{dX_i}{dt}=\sum_jF_{ji}-\sum_kF_{ik}+P_i-R_i\) | Balanço de um compartimento ecológico. | \(X_i\): estoque; \(F_{ji}\): fluxos que entram; \(F_{ik}\): fluxos que saem; \(P_i\): produção/formação; \(R_i\): remoção, respiração, degradação ou transformação. | **Cap. 3 — Mathematical Formulation of Processes; Cap. 7** |
| \(\sum\text{entradas}+\text{produção}=\sum\text{saídas}+\text{consumo}\) | Teste de conservação. | Os dois lados devem possuir as mesmas unidades e representar a mesma substância ou elemento. | **Cap. 2.4 — Verification** |

### Condição de unidades

Toda equação deve ser dimensionalmente consistente. Se \(X\) é medido em mg e \(t\) em dia, então:

\[
\left[\frac{dX}{dt}\right]=\text{mg\,dia}^{-1}.
\]

Uma falha frequente é somar concentração, massa e fluxo sem conversão de volume, área ou tempo. A verificação dimensional é uma etapa explícita do procedimento do livro.

## 3. Crescimento populacional

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(\dfrac{dx}{dt}=C\) | Crescimento linear simples. | \(x\): população; \(C\): aumento constante por unidade de tempo. | **Cap. 3C.6 — Single Population Growth** |
| \(\dfrac{dx}{dt}=rx\) | Crescimento exponencial. | \(r\): taxa específica de crescimento; \(x\): população atual; quanto maior a população, maior o incremento absoluto. | **Cap. 3C.6; Cap. 5 — Population Dynamics** |
| \(x(t)=x_0e^{rt}\) | Solução do crescimento exponencial. | \(x_0\): população inicial; \(e\): base dos logaritmos naturais; \(r\): taxa; \(t\): tempo. | **Cap. 3C.6** |
| \(\dfrac{dx}{dt}=rx\left(1-\dfrac{x}{K}\right)\) | Crescimento logístico com limitação ambiental. | \(K\): capacidade de suporte; \(x/K\): fração da capacidade ocupada; \(1-x/K\): redução do crescimento por competição/recursos limitados. | **Cap. 3C.6; Cap. 5.3** |
| \(x(t)=\dfrac{K}{1+\left(\frac{K-x_0}{x_0}\right)e^{-rt}}\) | Solução logística. | \(x_0\): condição inicial; \(K\): estado limite; \(r\): velocidade de crescimento. | **Cap. 3C.6** |
| \(\dfrac{dx}{dt}=rx^n-kx\) | Modelo de von Bertalanffy/Ursin. | \(rx^n\): processo anabólico; \(k x\): processo catabólico; \(n\): expoente de escala, geralmente entre 2/3 e 1 na formulação discutida. | **Cap. 3C.6** |
| \(\dfrac{dx}{dt}=rx(\ln K-\ln x)\) | Modelo de Gompertz. | \(r\): taxa; \(K\): limite superior; \(\ln K-\ln x\): redução do crescimento associada à senescência/ aproximação do limite. | **Cap. 3C.6** |
| \(\dfrac{dx}{dt}=rx(t)\left[1-\dfrac{x(t-\tau_M)}{K}\right]\) | Crescimento logístico com atraso de reprodução. | \(\tau_M\): tempo de maturação/atraso; o atraso pode gerar oscilações, ciclos-limite ou colapso. | **Cap. 3C.6** |

## 4. Interações entre populações

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(\dfrac{dx}{dt}=r_xx\left(1-\dfrac{x+\alpha y}{K_x}\right)\) | Competição entre duas populações. | \(x,y\): populações; \(r_x\): taxa de crescimento de \(x\); \(K_x\): capacidade de suporte; \(\alpha\): efeito de \(y\) equivalente em unidades de \(x\). | **Cap. 5.4 — Interaction Between Populations** |
| \(\dfrac{dy}{dt}=r_yy\left(1-\dfrac{y+\beta x}{K_y}\right)\) | Equação correspondente para a segunda população. | \(r_y,K_y\): taxa e suporte de \(y\); \(\beta\): efeito competitivo de \(x\) sobre \(y\). | **Cap. 5.4** |
| \(\dfrac{dx}{dt}=ax-bxy\) | Crescimento da presa com remoção por predação. | \(a x\): crescimento da presa; \(bxy\): encontros presa–predador; \(b\): taxa de ataque. | **Cap. 5.4; Cap. 5.3** |
| \(\dfrac{dy}{dt}=-cy+dxy\) | Crescimento do predador. | \(-cy\): mortalidade/decadência sem presa; \(dxy\): produção de predadores a partir do consumo; \(d\): eficiência de conversão. | **Cap. 5.4** |
| \(C(x)=\dfrac{C_{max}x}{K_x+x}\) | Consumo saturante de presa/recurso. | \(C_{max}\): consumo máximo; \(K_x\): concentração que produz metade do consumo máximo; \(x\): presa/recurso. | **Cap. 3C; Cap. 5.4** |
| \(\dfrac{dx_i}{dt}=r_ix_i\left(1-\dfrac{\sum_j\alpha_{ij}x_j}{K_i}\right)\) | Competição multiespecífica. | \(x_i\): espécie \(i\); \(r_i\): taxa; \(K_i\): suporte; \(\alpha_{ij}\): impacto de \(j\) em \(i\). | **Cap. 5.4–5.5** |

## 5. Modelos matriciais e metapopulações

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(\mathbf x_{t+1}=\mathbf A\mathbf x_t\) | Evolução de uma população estruturada em tempo discreto. | \(\mathbf x_t\): vetor por idade/tamanho/estágio; \(\mathbf A\): matriz de transição; \(\mathbf x_{t+1}\): estado seguinte. | **Cap. 5.5 — Matrix Models** |
| \(A_{ij}\) | Probabilidade/taxa de passagem do estágio \(j\) para o estágio \(i\). | Entradas de sobrevivência, crescimento, reprodução ou transição de classe. | **Cap. 5.5** |
| \(\lambda=\rho(\mathbf A)\) | Taxa assintótica de crescimento. | \(\rho(\mathbf A)\): raio espectral/autovalor dominante; \(\lambda>1\) indica crescimento discreto, \(<1\) declínio, \(=1\) estabilidade assintótica. | **Cap. 5.5** |
| \(\mathbf x_{t+1}=\mathbf S\mathbf x_t+\mathbf I\mathbf x_t-\mathbf E\mathbf x_t\) | Dinâmica de uma metapopulação. | \(\mathbf S\): sobrevivência/reprodução local; \(\mathbf I\): imigração; \(\mathbf E\): emigração; cada componente pode variar entre manchas. | **Cap. 5.7 — Metapopulation Models** |
| \(\dfrac{dI}{dt}=\beta SI-\gamma I\) | Modelo simples de infecção. | \(S\): suscetíveis; \(I\): infectados; \(\beta"): taxa de transmissão/encontro; \(\gamma\): recuperação ou remoção. | **Cap. 5.8 — Infection Models** |

## 6. Cinética de Monod e limitações de crescimento

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(f_N(C_N)=\dfrac{C_N}{K_N+C_N}\) | Limitação do crescimento por um nutriente. | \(C_N\): concentração externa do nutriente; \(K_N\): constante de meia-saturação; \(f_N\): fração do crescimento máximo, entre 0 e 1. | **Cap. 3C — Algal Growth** |
| \(\mu=\mu_{max}f_N(C_N)\) | Taxa de crescimento limitada por nutriente. | \(\mu_{max}\): taxa máxima; \(f_N"): redução causada pela disponibilidade de nitrogênio ou outro nutriente. | **Cap. 3C** |
| \(\mu=\mu_{max}f_I(I)f_N(N)f_P(P)\) | Limitação multiplicativa por luz e nutrientes. | Cada \(f\) varia de 0 a 1; a multiplicação pode limitar fortemente o crescimento quando vários fatores estão abaixo do ótimo. | **Cap. 3C** |
| \(f=\min[f_C,f_N,f_P,f_{Si}]\) | Lei do mínimo de Liebig. | O nutriente mais limitante determina o crescimento; \(C,N,P,Si\) podem representar carbono, nitrogênio, fósforo e silício. | **Cap. 3C** |
| \(f_q(q)=\dfrac{q-q_{min}}{q_{max}-q_{min}}\) | Limitação pela quota interna de nutriente. | \(q\): concentração interna; \(q_{min}"): mínimo fisiológico; \(q_{max}"): máximo; a função mede a disponibilidade interna efetiva. | **Cap. 3C** |
| \(\dfrac{dq}{dt}=\text{uptake}(C_N,q)-\text{diluição por crescimento}\) | Dinâmica da quota celular. | \(q"): nutriente por unidade de biomassa; uptake: absorção externa; diluição: divisão celular que reduz a quota. | **Cap. 3C** |
| \(f_I(I)=\dfrac{I}{K_I+I}\) | Limitação por luz de Michaelis–Menten. | \(I\): intensidade luminosa útil; \(K_I\): intensidade de meia-saturação. | **Cap. 3C** |
| \(I(z)=I_0e^{-kz}\) | Atenuação da luz com a profundidade. | \(I_0\): luz na superfície; \(z\): profundidade; \(k\): coeficiente de extinção. | **Cap. 3C** |

## 7. Modelos de estado estacionário e chemostato

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(\dfrac{dX}{dt}=\mu(S)X-DX\) | Crescimento de microrganismos/alga em um chemostato. | \(X\): biomassa; \(\mu(S)\): taxa de crescimento dependente do substrato; \(D"): taxa de diluição; \(DX\): saída de biomassa. | **Cap. 6.2 — Chemostat Model** |
| \(\dfrac{dS}{dt}=D(S_{in}-S)-\dfrac{1}{Y}\mu(S)X\) | Balanço do substrato. | \(S"): concentração interna; \(S_{in}"): concentração afluente; \(D(S_{in}-S)"): entrada líquida; \(Y"): rendimento biomassa/substrato; último termo: consumo. | **Cap. 6.2** |
| \(\mu(S)=\mu_{max}\dfrac{S}{K_S+S}\) | Crescimento limitado pelo substrato. | \(\mu_{max}"): taxa máxima; \(K_S"): meia-saturação; \(S"): substrato disponível. | **Cap. 6.2** |
| \(0=\mu(S^*)-D\) | Condição de equilíbrio não nulo do chemostato. | A taxa de crescimento iguala a taxa de lavagem; \(S^*"): substrato estacionário. | **Cap. 6.2** |
| \(\mathbf 0=\mathbf f(\mathbf x^*,\mathbf u,\boldsymbol\theta)\) | Estado estacionário de um modelo ecológico. | \(\mathbf x^*"): estado que não muda; \(\mathbf u"): entradas constantes; \(\boldsymbol\theta"): parâmetros. | **Cap. 6 — Steady-State Models** |

## 8. Modelo Streeter–Phelps para rio: DBO e oxigênio dissolvido

O livro apresenta o modelo clássico como balanço de matéria com cinética de primeira ordem. A variável de déficit de oxigênio é:

\[
D(t)=C_s-C(t).
\]

### O que é cada termo

- **\(D(t)\):** déficit de oxigênio no tempo/distância \(t\).
- **\(C_s\):** concentração de oxigênio na saturação, dependente principalmente da temperatura, pressão e salinidade.
- **\(C(t)\):** concentração real de oxigênio dissolvido.
- **\(t\):** tempo de viagem da água ou distância convertida em tempo.

A forma diferencial típica é:

\[
\frac{dD}{dt}+K_2D=K_1L_0e^{-K_1t}.
\]

### Componentes da equação

- **\(dD/dt\):** taxa de aumento/redução do déficit.
- **\(K_2D\):** reaeração atmosférica; quanto maior o déficit, mais oxigênio tende a entrar na água.
- **\(K_2\):** coeficiente de reaeração, influenciado por velocidade, profundidade, turbulência e temperatura.
- **\(K_1L_0e^{-K_1t}\):** consumo de oxigênio pela decomposição da matéria orgânica biodegradável.
- **\(K_1\):** constante de decomposição da DBO.
- **\(L_0"):** DBO última inicial.
- **\(e^{-K_1t}"):** fração de matéria biodegradável que permanece depois de \(t\).

A solução clássica pode ser escrita como:

\[
D(t)=\frac{K_1L_0}{K_2-K_1}\left(e^{-K_1t}-e^{-K_2t}\right)+D_0e^{-K_2t}.
\]

- **\(D_0\):** déficit inicial.
- O primeiro termo representa o efeito da decomposição.
- O segundo representa a persistência do déficit inicial, reduzida pela reaeração.
- O ponto de máximo déficit ocorre quando a derivada se anula; é uma saída importante para gestão de carga orgânica.

## 9. Modelos de eutrofização e ciclos biogeoquímicos

Uma forma genérica para nutrientes, algas e oxigênio é:

\[
\begin{aligned}
\frac{dN}{dt}&=L_N-R_N-U_N(N,A)+S_N,\\
\frac{dP}{dt}&=L_P-R_P-U_P(P,A)+S_P,\\
\frac{dA}{dt}&=\mu A-R_A-M_A,\\
\frac{dO}{dt}&=P_O-R_O+R_{reaer}-C_{sed}.
\end{aligned}
\]

### Elementos

- **\(N,P\):** estoques/concentrações de nitrogênio e fósforo.
- **\(L_N,L_P\):** cargas/entradas externas.
- **\(R_N,R_P\):** remoção, sedimentação, desnitrificação, exportação ou transformação.
- **\(U_N,U_P\):** assimilação pelas algas.
- **\(A\):** biomassa algal.
- **\(\mu A\):** produção algal.
- **\(R_A\):** respiração algal.
- **\(M_A\):** mortalidade, sedimentação ou perda.
- **\(O\):** oxigênio dissolvido.
- **\(P_O\):** produção de oxigênio pela fotossíntese.
- **\(R_O\):** consumo respiratório.
- **\(R_{reaer}\):** entrada de oxigênio da atmosfera.
- **\(C_{sed}\):** consumo associado ao sedimento.

O modelo deve escolher se os nutrientes estão em um único compartimento ou em água, sedimento, biomassa e detrito. Essa decisão estrutural pode mudar mais o resultado do que a precisão de um parâmetro isolado.

## 10. Modelos ecotoxicológicos e fugacidade

| Equação/conta | O que calcula | Significado de cada componente | Capítulo |
|---|---|---|---|
| \(\dfrac{dC}{dt}=k_1C_{in}-k_2C\) | Entrada e eliminação de um contaminante. | \(C"): concentração; \(k_1C_{in}"): entrada; \(k_2C"): remoção, degradação ou exportação. | **Cap. 3C.7; Cap. 8** |
| \(\dfrac{dC_i}{dt}=\text{advecção}+\text{difusão}+\text{reação}\) | Transporte ambiental de contaminante. | Advecção: transporte pela água/ar; difusão: espalhamento por gradiente; reação: degradação, sorção ou transformação química. | **Cap. 3A–3B; Cap. 8** |
| \(\dfrac{dC}{dt}=k_{uptake}C_{water}-k_{loss}C\) | Bioacumulação. | \(C_{water}"): concentração ambiental; \(k_{uptake}"): captação; \(k_{loss}"): depuração, metabolismo e excreção. | **Cap. 8** |
| \(\text{BCF}=C_{organism}/C_{water}\) | Fator de bioconcentração. | Razão entre concentração no organismo e na água; valores altos indicam retenção. | **Cap. 8** |
| \(C_{pred}=C_{prey}\times BMF\) | Biomagnificação trófica. | \(BMF"): fator de biomagnificação; a concentração no predador é influenciada pela ingestão e pela baixa biodegradabilidade. | **Cap. 2.12; Cap. 8** |
| \(\dfrac{dM}{dt}=input-output-degradation\) | Balanço de massa do poluente em compartimento. | \(M"): massa do contaminante; cada termo deve ser expresso na mesma unidade de massa por tempo. | **Cap. 8** |

## 11. Sensibilidade matemática

A análise de sensibilidade pergunta quanto uma saída muda quando se altera um parâmetro, uma entrada ou um submodelo.

### Sensibilidade local

\[
S_{y,p}(t)=\frac{\partial y(t)}{\partial p}
\]

- **\(y(t)\):** saída de interesse, por exemplo oxigênio dissolvido ou biomassa de algas.
- **\(p\):** parâmetro, por exemplo \(K_1\), \(K_2\), \(r\) ou \(K_N\).
- **\(\partial y/\partial p\):** mudança infinitesimal da saída por mudança infinitesimal no parâmetro.

Sensibilidade relativa adimensional:

\[
S^{rel}_{y,p}=\frac{p}{y}\frac{\partial y}{\partial p}.
\]

Uma aproximação por perturbação finita é:

\[
S^{rel}_{y,p}\approx
\frac{\Delta y/y}{\Delta p/p}.
\]

- **\(\Delta p/p\):** mudança percentual do parâmetro.
- **\(\Delta y/y\):** mudança percentual da saída.
- \(|S^{rel}|>1\): saída proporcionalmente mais sensível que o parâmetro.
- Sinal positivo: aumento de \(p\) aumenta \(y\).
- Sinal negativo: aumento de \(p\) reduz \(y\).

Para um sistema diferencial:

\[
\frac{d\mathbf x}{dt}=\mathbf f(\mathbf x,\mathbf p,t),
\]

as sensibilidades \(\mathbf s_p=\partial\mathbf x/\partial p\) podem ser calculadas por:

\[
\frac{d\mathbf s_p}{dt}
=\frac{\partial\mathbf f}{\partial\mathbf x}\mathbf s_p
+\frac{\partial\mathbf f}{\partial p}.
\]

O primeiro termo propaga a sensibilidade pela dinâmica; o segundo representa a influência direta do parâmetro.

## 12. Calibração e estimação de parâmetros

Na calibração, parâmetros são ajustados para aproximar saídas do modelo e observações.

\[
\hat{\boldsymbol\theta}
=\arg\min_{\boldsymbol\theta}J(\boldsymbol\theta)
\]

com função de custo de mínimos quadrados:

\[
J(\boldsymbol\theta)=
\sum_{i=1}^{n}w_i\left[y_i^{obs}-y_i^{mod}(\boldsymbol\theta)\right]^2.
\]

### Componentes

- **\(\hat{\boldsymbol\theta}\):** conjunto estimado de parâmetros.
- **\(\arg\min\):** escolha que minimiza o erro.
- **\(J\):** função objetivo/custo.
- **\(n\):** número de observações.
- **\(y_i^{obs}\):** observação no ponto \(i\).
- **\(y_i^{mod}\):** previsão do modelo com os parâmetros atuais.
- **\(w_i\):** peso da observação; pode ser maior para dados mais precisos ou importantes.
- **resíduo:** \(e_i=y_i^{obs}-y_i^{mod}\).

O livro ressalta que calibração não garante que os parâmetros sejam verdadeiros. Parâmetros diferentes podem produzir saídas semelhantes, fenômeno chamado **equifinalidade** ou não-identificabilidade prática.

## 13. Critérios de ajuste e seleção de modelos

| Equação/conta | O que calcula | Componentes |
|---|---|---|
| \(RSS=\sum_i(y_i^{obs}-y_i^{mod})^2\) | Soma dos quadrados dos resíduos. | Mede erro total na escala original; menor é melhor, mas favorece modelos com muitos parâmetros se usado isoladamente. | **Cap. 2.6–2.7** |
| \(RMSE=\sqrt{RSS/n}\) | Raiz do erro quadrático médio. | \(n"): observações; mesma unidade da variável modelada. | **Cap. 2.7** |
| \(MAE=\dfrac{1}{n}\sum_i|e_i|\) | Erro absoluto médio. | Penaliza desvios linearmente e é menos dominado por grandes erros que o RSS. | **Cap. 2.7** |
| \(AIC=n\ln(RSS/n)+2K\) | Critério de informação para comparar submodelos. | \(n"): número de observações; \(RSS"): soma dos quadrados dos resíduos; \(K"): número de parâmetros mais o termo de intercepto/constante conforme a convenção. Menor AIC é preferível. | **Cap. 2.6–2.7** |
| \(R^2=1-\dfrac{RSS}{TSS}\) | Fração da variação observada explicada pelo modelo. | \(TSS=\sum_i(y_i^{obs}-\bar y^{obs})^2\); não substitui validação dinâmica ou avaliação mecanística. | **Cap. 2.7** |
| \(e_i=y_i^{obs}-y_i^{mod}\) | Série de resíduos. | Média próxima de zero, baixa autocorrelação e ausência de estrutura sistemática são sinais desejáveis. | **Cap. 2.4; Cap. 2.7** |

## 14. Verificação, validação e incerteza

### Verificação

A pergunta é: **o modelo foi construído e implementado corretamente?**

Testes típicos:

- conservação de massa e energia;
- coerência de unidades;
- comportamento biologicamente esperado;
- estabilidade em longo prazo;
- ausência de valores impossíveis, como biomassa negativa;
- reprodução de soluções analíticas simples;
- teste com condições iniciais e forçantes controladas;
- inspeção dos fluxos e dos resíduos.

Formalmente, para uma variável não negativa:

\[
X_i(t)\geq0\quad\forall t.
\]

Para um modelo conservativo:

\[
\frac{d}{dt}\left(\sum_iX_i\right)
=\text{entradas}-\text{saídas}+\text{fontes}-\text{sumidouros}.
\]

### Validação

A pergunta é: **o modelo descreve adequadamente o sistema para o uso pretendido?**

Uma divisão recomendada é:

\[
\text{dados de calibração}\neq\text{dados de validação}.
\]

O modelo deve ser ajustado com um conjunto e testado com outro, preferencialmente sob condições ou períodos diferentes.

### Incerteza

Uma forma de propagação aproximada é:

\[
Var(y)\approx
\nabla_{\theta}y^T\,\Sigma_{\theta}\,\nabla_{\theta}y
+Var(\varepsilon).
\]

- **\(Var(y)\):** variância prevista da saída.
- **\(\nabla_\theta y\):** vetor de sensibilidades em relação aos parâmetros.
- **\(\Sigma_\theta\):** matriz de covariância dos parâmetros.
- **\(Var(\varepsilon)\):** incerteza residual/erro de observação.

## 15. Estrutura do procedimento de modelagem

A sequência recomendada em *Fundamentals of Ecological Modelling* é:

1. definir o problema ambiental e a finalidade do modelo;
2. delimitar espaço, tempo e fronteiras do sistema;
3. criar um diagrama conceitual;
4. escolher variáveis de estado e forçantes;
5. escolher processos e submodelos;
6. escrever os balanços e equações;
7. obter parâmetros por literatura, laboratório, campo ou calibração;
8. verificar unidades, conservação, estabilidade e comportamento;
9. realizar análise de sensibilidade;
10. calibrar parâmetros;
11. validar com dados independentes;
12. avaliar incerteza e adequação do modelo ao uso pretendido.

A ordem não é perfeitamente rígida. Verificação, sensibilidade e calibração são iterativas: uma sensibilidade alta pode exigir melhores dados; a calibração pode expor um erro estrutural; a validação pode exigir novo submodelo.

## 16. Como programar a equação diferencial

Para um modelo geral:

\[
\frac{d\mathbf x}{dt}=\mathbf f(\mathbf x,t),
\]

um integrador explícito de Euler usa:

\[
\mathbf x_{k+1}=\mathbf x_k+\Delta t\,\mathbf f(\mathbf x_k,t_k).
\]

### Componentes

- **\(\mathbf x_k\):** estado no passo \(k\).
- **\(\Delta t\):** tamanho do passo temporal.
- **\(\mathbf f(\mathbf x_k,t_k)\):** derivada avaliada no estado atual.
- **\(\mathbf x_{k+1}\):** novo estado.

A escolha de \(\Delta t\) deve ser compatível com as escalas mais rápidas do sistema. Passos grandes podem gerar instabilidade numérica, valores negativos ou distorção de ciclos. Métodos de Runge–Kutta e integradores adaptativos geralmente são preferíveis em modelos rígidos.

## 17. Relação com os modelos de Odum

Para programar modelos derivados da ecologia de sistemas de Odum, a estrutura pode ser organizada como uma rede de compartimentos:

\[
\frac{dX_i}{dt}
=\sum_jF_{ji}
-\sum_kF_{ik}
+P_i
-R_i.
\]

- **\(X_i\):** estoque do compartimento.
- **\(F_{ji}\):** fluxo do compartimento \(j\) para \(i\).
- **\(F_{ik}\):** fluxo de \(i\) para \(k\).
- **\(P_i\):** produção/entrada interna.
- **\(R_i\):** respiração, dissipação, mortalidade ou remoção.

Depois, cada fluxo recebe uma lei de processo, por exemplo:

\[
F_{ij}=a_{ij}X_i,
\qquad
F_{ij}=a_{ij}X_iX_j,
\qquad
F_{ij}=V_{max}\frac{X_i}{K+X_i}.
\]

Isso transforma o diagrama energético em um sistema computável. O primeiro formato é linear; o segundo representa interação entre estoques; o terceiro representa saturação.

## Observações de precisão

- A obra não é somente um catálogo de equações. Ela insiste que **estrutura do modelo, fronteiras, unidades, parâmetros e finalidade** são tão importantes quanto o integrador numérico.
- Calibração melhora o ajuste, mas não prova causalidade.
- Verificação é teste da lógica interna; validação é teste de adequação frente a observações e ao propósito do modelo.
- AIC é útil para comparar submodelos, mas não decide sozinho qual representação ecológica é verdadeira.
- Equações logísticas, Monod, Streeter–Phelps e Lotka–Volterra são blocos de construção; um modelo biogeoquímico completo combina vários blocos com balanços de massa.

## Referências

[1]: https://shop.elsevier.com/books/fundamentals-of-ecological-modelling/jorgensen/978-0-444-53567-2 "Elsevier — 4ª edição, sumário, tipos de modelo e capítulos de procedimento, sensibilidade, calibração e validação"

[2]: https://books.google.com/books?id=hd7aPFIdvTcC "Google Books — 3ª edição de 2001, autores, editora, 530 páginas e descrição do método"

[3]: https://kewi.go.ke/sites/default/files/Academic%20Affairs/Library/Biology/Fundamentals%20of%20Ecological%20Modelling%20(%20PDFDrive%20).pdf "Texto digital consultado — balanços de massa, Streeter–Phelps, crescimento populacional, Monod e procedimento de modelagem"

[4]: https://pure.knaw.nl/ws/files/2560265/marelac_lecture_notes.pdf "Notas de modelagem ecológica — calibração, validação e formulação de modelos dinâmicos"
