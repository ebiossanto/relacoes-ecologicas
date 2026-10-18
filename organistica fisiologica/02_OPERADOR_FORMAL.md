# 2. Operador formal candidato: ORE-F

## 2.1 Espaço microscópico
Seja \(X_t\) um processo de Markov em espaço finito \(\mathcal X\), com distribuição de probabilidade \(\mu_t\) e gerador \(L\). Para uma função teste \(f:\mathcal X\to\mathbb R\),
\[
\frac{d}{dt}\mathbb E[f(X_t)]=\mathbb E[(Lf)(X_t)].
\]
Em espaço finito, \(L\) é uma matriz geradora: \(L_{xy}\ge 0\) para \(x\ne y\), e \(\sum_y L_{xy}=0\) (convenção de gerador atuando sobre funções).

Escolha uma aplicação de coarse-graining \(C:\mathcal X\to\mathcal Y\), com fibras \(C^{-1}(y)\). A distribuição macro exata é o pushforward
\[
\nu_t(y)=\sum_{x:C(x)=y}\mu_t(x).
\]
Esta transformação de distribuição é exata, mas não implica que \(Y_t=C(X_t)\) seja Markoviano.

## 2.2 Operador de projeção condicionado
Para uma distribuição de referência \(\rho\) com suporte adequado, defina a projeção sobre funções macro:
\[
(P_\rho f)(x)=\mathbb E_\rho[f(X)\mid C(X)=C(x)].
\]
Ela substitui os detalhes micro por uma média condicionada dentro da classe macro. Para distribuições dependentes do tempo, uma projeção condicionada à distribuição atual pode ser mais fiel, mas passa a depender do estado da inferência e exige especificação cuidadosa.

No espaço de distribuições, o mapa básico é \(C_\#\mu=\nu\). Para reconstruir uma distribuição micro a partir de \(\nu\), é necessária uma *lifting* \(R_\rho\):
\[
(R_\rho\nu)(x)=\nu(C(x))\,\rho(x\mid C(x)).
\]
Em geral \(C_\#R_\rho\nu=\nu\), mas \(R_\rho C_\#\mu=\mu\) somente se \(\mu\) tiver a distribuição condicional de referência dentro de cada fibra.

## 2.3 Definição do operador em uma escala
Defina a transformação de escala
\[
\boxed{\quad \mathcal R_{C,\rho,\Delta t}(L,\mu)
=\left(C,\;L_{\mathrm{eff}},\;\eta_{\mathrm{mem}},\;\mathcal B,\;\mathcal D\right)\quad}
\]
onde:
- \(L\): gerador microscópico;
- \(C\): mapa de agregação;
- \(L_{\mathrm{eff}}\): gerador macro exato quando existe; caso contrário, gerador efetivo aproximado, explicitamente rotulado;
- \(\eta_{\mathrm{mem}}\): termo de memória ou diagnóstico de não-Markovianidade;
- \(\mathcal B\): vetor de balanços de matéria/energia a preservar;
- \(\mathcal D\): diagnóstico de perda de informação/irreversibilidade.

**Aviso essencial:** \(\mathcal R\) não é um operador único sem escolhas. Depende da partição, da distribuição de referência, da janela temporal, das variáveis conservadas e da classe de aproximação. Uma teoria deve estudar a sensibilidade a essas escolhas.

## 2.4 Quando o gerador macro existe exatamente
Para cada par de estados macro \(a,b\), a condição forte de lumpability é que
\[
\sum_{z:C(z)=b}L_{xz}
\]
seja igual para todos os microestados \(x\) que satisfazem \(C(x)=a\). Nesse caso define-se
\[
(L_C)_{ab}=\sum_{z:C(z)=b}L_{xz},\quad C(x)=a,
\]
e o lado direito independe da escolha de \(x\). Então o processo agregado é Markoviano para toda distribuição inicial, e o gerador macro é exato.

Se a condição falha, em geral não existe um gerador macro homogêneo no tempo que reproduza todas as distribuições e trajetórias agregadas. Não se deve esconder essa falha por ajuste de parâmetros.

## 2.5 Dinâmica projetada com memória
Em formulações de projeção tipo Mori–Zwanzig, a dinâmica reduzida tem forma esquemática
\[
\frac{d}{dt}A_t = \text{termo instantâneo}+
\int_0^t K(t-s)A_s\,ds+F_t,
\]
onde \(A_t\) são observáveis macro, \(K\) é um núcleo de memória e \(F_t\) é uma força residual. A forma concreta depende do espaço de observáveis, da projeção e do gerador; a equação acima é uma estrutura, não uma fórmula universal pronta para qualquer ecossistema.

A proposta ORE-F é conservar três saídas separadas:
1. dinâmica fechada se a lumpability/fechamento for provada;
2. dinâmica com memória se houver dados/modelo para estimar o núcleo;
3. aproximação Markoviana com erro explicitamente quantificado, se a memória for truncada.

## 2.6 Restrição de balanços
Seja \(q(x)\in\mathbb R^k\) o vetor de quantidades contabilizadas (por exemplo, carbono, nitrogênio, energia química em unidades consistentes). Para cada evento microscópico \(x\to z\), associe um vetor de fluxo \(j(x,z)\) e um termo externo \(u(x)\). Um balanço microscópico pode ser escrito
\[
Lq(x)=\sum_z L_{xz}\,[q(z)-q(x)] = u(x)+s(x),
\]
onde \(s\) representa fontes/sumidouros internos conforme a convenção de contabilização. Para um sistema fechado, os fluxos internos devem cancelar no balanço total; para sistemas abertos, entradas e saídas precisam aparecer explicitamente.

No macro, exija:
\[
\frac{d}{dt}\mathbb E_\nu[Q(Y_t)]
=\text{entradas}-\text{saídas}+\text{fontes/sumidouros},
\]
para os totais escolhidos \(Q\). A conservação pode ser exata se \(q\) for constante em cada fibra macro ou se os fluxos forem retidos como variáveis macro adicionais. Se os detalhes dentro da fibra mudam as taxas futuras, conservar somente o total pode não fechar a dinâmica.

## 2.7 Auditoria termodinâmica
Para um processo de Markov contínuo em rede, com distribuição estacionária/instantânea \(p_x\) e taxas \(k_{xy}\), uma forma comum da taxa de produção de entropia estocástica é
\[
\dot S_{\mathrm{tot}}=k_B\sum_{x<y}
(p_xk_{xy}-p_yk_{yx})
\log\frac{p_xk_{xy}}{p_yk_{yx}},
\]
sob condições apropriadas de reversibilidade dos canais e convenções consistentes. Canais irreversíveis exigem tratamento de limites ou formulação mais cuidadosa.

Após coarse-graining, a produção de entropia calculada apenas na rede macro pode ser menor que a microscópica: correntes opostas e ciclos internos podem desaparecer ao agrupar estados. Por isso \(\mathcal D\) deve registrar pelo menos:
- produção de entropia micro no modelo de referência;
- produção inferida no modelo macro;
- diferença \(\Delta_{\mathrm{hid}}=\dot S_{\mathrm{micro}}-\dot S_{\mathrm{macro}}\), quando ambas são comparáveis e a desigualdade pertinente vale;
- incerteza/limite de inferência, se o micro não for observável.

Não se deve chamar \(\Delta_{\mathrm{hid}}\) de “entropia perdida” sem declarar a definição operacional e provar a não negatividade no modelo usado.

## 2.8 Critério de seleção da escala
Para cada partição \(C\), calcule um escore multiobjetivo:
\[
J(C)=\lambda_1 E_{\mathrm{pred}}(C)+
\lambda_2 E_{\mathrm{bal}}(C)+
\lambda_3 E_{\mathrm{thermo}}(C)+
\lambda_4 C_{\mathrm{model}}(C).
\]
Aqui \(E_{\mathrm{pred}}\) é erro preditivo fora da amostra; \(E_{\mathrm{bal}}\), violação dos balanços; \(E_{\mathrm{thermo}}\), discrepância na métrica termodinâmica escolhida; \(C_{\mathrm{model}}\), custo/complexidade. Os pesos e normalizações devem ser definidos antes da avaliação. Uma alternativa mais robusta é reportar uma fronteira de Pareto em vez de reduzir tudo a um número.

## 2.9 Renormalização iterada
Para uma sequência de partições \(\mathcal X\to\mathcal Y_1\to\mathcal Y_2\), compor os mapas de agregação e reaplicar a redução. Em geral,
\[
\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne \mathcal R_{C_2\circ C_1}
\]
se a primeira etapa descarta correlações, memória ou fluxos não retidos. A não comutatividade é uma hipótese de pesquisa mensurável, não uma falha automaticamente evitável. A arquitetura deve testar se variáveis-resumo adicionais tornam a composição aproximadamente consistente.

## 2.10 Versão mínima implementável
1. Construir \(L\) e uma distribuição inicial \(\mu_0\).
2. Especificar \(C\), variáveis conservadas e fluxos por transição.
3. Testar lumpability numericamente e, quando possível, simbolicamente.
4. Se exata, construir \(L_C\).
5. Se não, estimar transições macro a partir de trajetórias, testar dependência da história e comparar modelos Markovianos e com memória.
6. Calcular métricas de erro e produção de entropia no modelo simulado, identificando o que é observável.
7. Validar em condições iniciais e parâmetros não usados no ajuste.
