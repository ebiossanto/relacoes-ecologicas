# Formalizações matemáticas em *Towards a Thermodynamic Theory for Ecological Systems*

**Sven Erik Jørgensen e Yuri M. Svirezhev — Elsevier, 2004, 380 páginas.** O livro desenvolve uma teoria termodinâmica de ecossistemas com base em sistemas abertos, termodinâmica fora do equilíbrio, teoria de Prigogine–Glansdorff, exergia, informação, estabilidade e modelagem dinâmica.

A proposta da obra é explicar ecossistemas como sistemas que:

- trocam matéria, energia e informação com o ambiente;
- operam longe do equilíbrio termodinâmico;
- produzem e exportam entropia;
- armazenam exergia em biomassa e organização;
- desenvolvem cadeias tróficas e redes;
- respondem a perturbações por mudanças em fluxos, estabilidade e estrutura.

> **Nota importante sobre a “Quarta Lei”:** no livro, ela é apresentada como uma formulação **tentativa** de uma lei ecológica/termodinâmica, associada ao princípio de que ecossistemas em desenvolvimento tendem a aumentar a exergia armazenada/eco-exergia ou a maximizar uma função de organização sob restrições. Ela não é uma quarta lei universal estabelecida pela física, como as leis zero, primeira, segunda e terceira.

> **Nota sobre as fórmulas:** as expressões abaixo seguem a forma publicada quando recuperável e, em outros casos, apresentam a forma matemática padrão usada para operacionalizar o conceito. Cada símbolo é explicado imediatamente após a conta.

## 1. Fundamentos: energia, entropia e equilíbrio

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(dU=\delta Q-\delta W\) | Primeira lei da termodinâmica. | \(U\): energia interna; \(\delta Q\): calor recebido; \(\delta W\): trabalho realizado pelo sistema. Em um ecossistema, inclui energia química, térmica e potencial armazenada. | **Cap. 2 — The Laws of Classical Thermodynamics** |
| \(dU=TdS-pdV+\sum_i\mu_i dn_i\) | **Equação fundamental de Gibbs** para um sistema com matéria. | \(T\): temperatura; \(S\): entropia; \(p\): pressão; \(V\): volume; \(\mu_i\): potencial químico da espécie \(i\); \(n_i\): quantidade de matéria de \(i\). | **Cap. 2.2 — Fundamental Gibbs Equation** |
| \(dG=-S\,dT+V\,dp+\sum_i\mu_i dn_i\) | Mudança da **energia livre de Gibbs**. | \(G\): potencial termodinâmico útil em temperatura e pressão constantes; os demais termos representam mudanças térmicas, mecânicas e químicas. | **Cap. 2.2; Cap. 2.5** |
| \(\mu_i=\mu_i^\circ+RT\ln a_i\) | Potencial químico de uma substância. | \(\mu_i^\circ\): potencial padrão; \(R\): constante dos gases; \(T\): temperatura absoluta; \(a_i\): atividade/concentração efetiva. | **Cap. 2.5 — Chemical Equilibrium and Chemical Affinity** |
| \(\Delta_rG=\Delta_rG^\circ+RT\ln Q_r\) | Energia livre de uma reação bioquímica. | \(\Delta_rG\): mudança real de Gibbs; \(\Delta_rG^\circ\): mudança padrão; \(Q_r\): quociente de reação; \(R,T\): constante dos gases e temperatura. | **Cap. 2.5** |
| \(\mathcal A=-\Delta_rG\) | **Afinidade química** da reação. | \(\mathcal A>0\): reação termodinamicamente favorecida na direção considerada; \(\mathcal A=0\): equilíbrio; \(\mathcal A<0\): direção não favorecida sem acoplamento. | **Cap. 2.5** |
| \(\dfrac{dS}{dt}=\Pi_S+\Phi_S\) | Balanço de entropia em um sistema aberto. | \(S\): entropia do sistema; \(\Pi_S\geq0\): produção interna de entropia por processos irreversíveis; \(\Phi_S\): fluxo líquido de entropia através da fronteira, podendo ser entrada ou saída conforme a convenção de sinal. | **Cap. 3 — Second and Third Law in Open Systems** |
| \(\sigma=\dfrac{d_iS}{dt}=\sum_kJ_kX_k\geq0\) | **Produção de entropia** fora do equilíbrio. | \(\sigma\): taxa de produção; \(J_k\): fluxo termodinâmico; \(X_k\): força conjugada, como gradiente de temperatura, potencial químico ou pressão. | **Cap. 3.2–3.3 — Prigogine and Glansdorff–Prigogine** |
| \(\dfrac{d\sigma}{dt}\leq0\) próximo do estado estacionário | Critério de evolução de Glansdorff–Prigogine em condições próximas do equilíbrio. | \(\sigma\): produção de entropia; a desigualdade indica tendência de redução da produção ao aproximar-se de um estado estacionário estável, sob hipóteses específicas de linearidade e proximidade do equilíbrio. | **Cap. 3.3** |
| \(\dfrac{dS}{dt}=0\) em estado estacionário | Equilíbrio dinâmico de entropia do ecossistema. | A entropia interna continua sendo produzida, mas a produção é compensada por exportação líquida; não significa equilíbrio termodinâmico estático. | **Cap. 3.2; Cap. 10–11** |

## 2. Sistemas abertos e escala ecológica

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(\dfrac{dE}{dt}=E_{in}-E_{out}+E_{stored}\) | Balanço energético de um ecossistema aberto. | \(E_{in}\): energia importada; \(E_{out}\): energia exportada; \(E_{stored}\): variação da energia armazenada em biomassa, solo, água ou estrutura. | **Cap. 3.1 — Open Systems and Their Energy Balance** |
| \(\dfrac{dM_i}{dt}=J_{i,in}-J_{i,out}+R_i\) | Balanço da matéria do componente \(i\). | \(M_i\): estoque de matéria; \(J_{i,in/out}\): fluxos que entram/saem; \(R_i\): produção, consumo, transformação ou reação interna. | **Cap. 2.7; Cap. 3.1** |
| \(O=A/V\) | Quantificação geométrica da **abertura**. | \(A\): área da fronteira; \(V\): volume. Quanto maior a razão, maior a fronteira proporcional para trocas com o ambiente. | **Cap. 3.6 — Quantification of Openness and Allometric Principles** |
| \(Y=aM^b\) | Relação alométrica entre tamanho e fluxo/propriedade. | \(Y\): variável ecológica, como metabolismo ou fluxo; \(M\): massa; \(a\): coeficiente; \(b\): expoente de escala. | **Cap. 3.6** |
| \(\dfrac{dX_i}{dt}=f_i(\mathbf X,\mathbf u,t)\) | Modelo dinâmico de um ecossistema aberto. | \(X_i\): estado/estoque da espécie ou compartimento; \(\mathbf u\): forçantes externas; \(f_i\): conjunto de processos de produção, consumo, transferência e perda. | **Cap. 6; Cap. 7; Cap. 9** |

## 3. Exergia: trabalho útil e distância do equilíbrio

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(Ex=(H-H_0)-T_0(S-S_0)\) | **Exergia física** em relação ao ambiente de referência. | \(Ex\): trabalho máximo útil; \(H,S\): entalpia e entropia do sistema; \(H_0,S_0\): valores no ambiente de referência; \(T_0\): temperatura ambiental de referência. | **Cap. 5 — Work, Exergy and Information** |
| \(E=Ex+An\) | Decomposição em exergia e anergia. | \(E\): energia total; \(Ex\): parcela convertível em trabalho útil; \(An\): anergia, parcela que não pode ser convertida em trabalho sob as condições dadas. | **Cap. 5.2** |
| \(Ex_{chemical}=\sum_i n_i\left[\mu_i-\mu_{i,0}\right]\) | Exergia química de uma mistura/organismo. | \(n_i\): quantidade da substância \(i\); \(\mu_i\): potencial químico atual; \(\mu_{i,0}\): potencial químico no estado ambiental de referência. | **Cap. 5.4; Cap. 5.7–5.8** |
| \(Ex_{eco}=RT\sum_i C_i\ln\left(\dfrac{C_i}{C_{i,0}}\right)\) | Forma idealizada da **exergia de composição**. | \(C_i\): concentração atual do componente; \(C_{i,0}\): concentração de referência; \(R,T\): constante e temperatura. A forma completa pode incluir termos de mistura e estequiometria. | **Cap. 5.4; Cap. 5.7** |
| \(Ex_{eco}=\sum_i\beta_iC_i\) | **Eco-exergia de organismos/ecossistemas**. | \(C_i\): concentração ou biomassa do componente \(i\); \(\beta_i\): coeficiente que pondera complexidade/informação e afastamento do ambiente de referência. | **Cap. 5.7–5.8; Cap. 13** |
| \(Ex_{sp}=Ex_{eco}/B\) | **Exergia específica**. | \(B\): biomassa total ou matéria seca; o quociente permite comparar sistemas de tamanhos diferentes. | **Cap. 5.7; Cap. 13.2** |
| \(Ex_{destroyed}=T_0S_{gen}\) | Destruição de exergia por irreversibilidade. | \(T_0\): temperatura de referência; \(S_{gen}\): entropia gerada. Quanto maior a geração irreversível, maior a exergia perdida. | **Cap. 3; Cap. 5** |
| \(\eta_{ex}=Ex_{out}/Ex_{in}\) | Eficiência exergética. | \(Ex_{in}\): exergia fornecida; \(Ex_{out}\): exergia que permanece disponível na saída/produto. | **Cap. 5.3; Cap. 10.3** |

## 4. Balanço global de radiação e energia solar

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(R_n=S_{abs}-L_{out}\) | **Radiação líquida** da superfície/vegetação. | \(R_n\): energia radiativa líquida; \(S_{abs}\): radiação solar absorvida; \(L_{out}\): radiação térmica emitida. | **Cap. 10 — Thermodynamics of Vegetation** |
| \(S_{abs}=(1-\alpha)S_{in}\) | Radiação solar absorvida. | \(\alpha\): albedo/refletividade; \(S_{in}\): radiação solar incidente; \(1-\alpha\): fração absorvida. | **Cap. 10.2–10.3** |
| \(S_{in}=S_0/4\) | Fluxo solar médio global no topo da atmosfera. | \(S_0\): constante solar incidente perpendicularmente; divisão por 4 distribui a energia sobre a área esférica da Terra em relação à seção transversal iluminada. | **Cap. 10; Cap. 11 — Biosphere** |
| \((1-\alpha)S_0/4=\sigma T_e^4\) | **Balanço radiativo planetário simplificado**. | \(\alpha\): albedo planetário; \(S_0/4\): entrada solar média; \(\sigma\): constante de Stefan–Boltzmann; \(T_e\): temperatura efetiva de emissão para o espaço. | **Cap. 10.5–10.6; Cap. 11.6** |
| \(L_{out}=\varepsilon\sigma T^4\) | Radiação de onda longa emitida por uma superfície. | \(\varepsilon\): emissividade; \(\sigma\): constante de Stefan–Boltzmann; \(T\): temperatura absoluta da superfície. | **Cap. 10.2–10.5** |
| \(R_n=H+LE+G+S\) | Partição do balanço de energia da vegetação. | \(H\): calor sensível; \(LE\): calor latente de evapotranspiração; \(G\): fluxo de calor no solo/substrato; \(S\): armazenamento térmico. | **Cap. 10.2–10.4** |
| \(\Delta S_{rad}=S_{in}/T_{sun}-L_{out}/T_{earth}\) | Forma simplificada da **troca de entropia radiativa**. | Fluxos radiativos divididos pelas temperaturas efetivas das fontes/emissores; a diferença indica geração/exportação de entropia na transformação solar–terrestre. | **Cap. 10.5 — Entropy of Solar Energy** |
| \(Ex_{solar}=Q\left[1-\dfrac{4}{3}\dfrac{T_0}{T_s}+\dfrac{1}{3}\left(\dfrac{T_0}{T_s}\right)^4\right]\) | Exergia idealizada da **radiação solar** segundo a aproximação de radiação de corpo negro. | \(Q\): energia radiativa incidente; \(T_s\): temperatura efetiva do Sol; \(T_0\): temperatura do ambiente receptor. A expressão mede a parcela capaz de realizar trabalho em relação ao ambiente. | **Cap. 5.6; Cap. 10.6; Cap. 11.6** |
| \(\eta_{energy}=P_{useful}/S_{in}\) | Eficiência de uso da radiação pela vegetação/ecossistema. | \(P_{useful}\): energia armazenada como produção/biomassa; \(S_{in}\): radiação incidente; a eficiência não captura sozinha a qualidade/exergia. | **Cap. 10.3** |

## 5. Cadeias tróficas e modelos dinâmicos

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(\dfrac{dX_1}{dt}=I_1-R_1-C_1\) | Balanço do **produtor** em uma cadeia trófica. | \(X_1\): biomassa do produtor; \(I_1\): assimilação/produção primária; \(R_1\): respiração; \(C_1\): consumo pelo nível seguinte. | **Cap. 7 — Models of Ecosystems I: Trophic Chains** |
| \(\dfrac{dX_i}{dt}=e_{i-1}C_{i-1}-R_i-C_i\) | Balanço do nível trófico intermediário \(i\). | \(X_i\): biomassa; \(C_{i-1}\): consumo do nível anterior; \(e_{i-1}\): eficiência de conversão em nova biomassa; \(R_i\): respiração; \(C_i\): consumo pelo predador seguinte. | **Cap. 7.3–7.4** |
| \(\dfrac{dX_n}{dt}=e_{n-1}C_{n-1}-R_n\) | Balanço do predador de topo. | Não há nível predador seguinte no modelo; a biomassa cresce pela conversão do consumo anterior e diminui pela respiração/mortalidade. | **Cap. 7.4** |
| \(C_i=a_iX_iX_{i+1}\) | Consumo predador–presa proporcional ao encontro dos dois níveis. | \(a_i\): coeficiente de ataque/transferência; \(X_i\): biomassa do consumidor; \(X_{i+1}\): biomassa do recurso/presa. | **Cap. 7.4** |
| \(C_i=\dfrac{C_{max,i}X_i}{K_i+X_i}\) | Consumo saturante. | \(C_{max,i}\): consumo máximo; \(K_i\): concentração que produz metade do máximo; \(X_i\): recurso ou presa disponível. | **Cap. 7.4** |
| \(\eta_i=e_iC_i/P_i\) | Eficiência de transferência trófica. | \(e_iC_i\): produção incorporada ao nível seguinte; \(P_i\): produção/energia disponível no nível de origem. | **Cap. 7.3–7.5** |
| \(Ex_{chain}=\sum_iEx_i\) | Exergia total armazenada na cadeia trófica. | \(Ex_i\): exergia da biomassa em cada nível; a soma mede o potencial total de trabalho armazenado na cadeia. | **Cap. 7.5–7.8** |
| \(\dfrac{dEx}{dt}=Ex_{in}-Ex_{out}-Ex_{destroyed}+Ex_{stored}\) | Dinâmica de exergia da cadeia sob enriquecimento, poluição térmica ou outras perturbações. | Cada termo registra entrada, exportação, destruição por irreversibilidade e armazenamento em biomassa/estrutura. | **Cap. 7.8** |
| \(\dfrac{d\mathbf X}{dt}=\mathbf f(\mathbf X,\mathbf p)\) | Modelo geral de uma cadeia/ecossistema. | \(\mathbf X\): vetor de biomassa/estoques; \(\mathbf p\): parâmetros; \(\mathbf f\): produção, predação, respiração, mortalidade e reciclagem. | **Cap. 7; Cap. 8** |
| \(\mathbf x^*=\mathbf f(\mathbf x^*)=0\) | Equilíbrio estacionário da cadeia. | \(\mathbf x^*\): biomassa em que todos os balanços se anulam; pode ser zero, não trivial ou instável. | **Cap. 6; Cap. 7.4; Cap. 8.4** |
| \(J=\left.\dfrac{\partial\mathbf f}{\partial\mathbf X}\right|_{\mathbf X^*}\) | Jacobiana no equilíbrio. | \(J\): matriz de sensibilidades entre níveis; seus autovalores determinam estabilidade local. | **Cap. 6 — Stability in Mathematics, Thermodynamics and Ecology** |
| \(V(\mathbf X)\geq0,\quad \dfrac{dV}{dt}\leq0\) | **Função de Lyapunov** para provar estabilidade. | \(V\): medida de distância ao equilíbrio; se não aumenta ao longo da trajetória, o estado pode ser estável; se diminui estritamente, há estabilidade assintótica. | **Cap. 6.5–6.10** |
| \(V(\mathbf X)=Ex(\mathbf X)-Ex(\mathbf X^*)\) ou função relacionada | Interpretação termodinâmica de uma função de Lyapunov. | A forma exata depende do modelo; a ideia é usar exergia/potencial como medida de afastamento ou aproximação ao estado estacionário. | **Cap. 6.7–6.10** |
| \(\dfrac{dX_i}{dt}=\sum_jT_{ji}-\sum_kT_{ik}+z_i-y_i\) | Modelo compartimental de **rede trófica/metabólica**. | Transferências internas, entradas \(z_i\) e saídas \(y_i\) determinam a dinâmica de cada compartimento. | **Cap. 9 — Thermodynamics of Ecological Networks** |

## 6. Competição e comunidades

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(\dfrac{dX_i}{dt}=X_i r_i\left(1-\dfrac{\sum_j\alpha_{ij}X_j}{K_i}\right)\) | **Competição entre espécies**. | \(X_i\): abundância; \(r_i\): taxa intrínseca; \(K_i\): capacidade de suporte; \(\alpha_{ij}\): efeito competitivo de \(j\) sobre \(i\). | **Cap. 8 — Competition and Trophic Level** |
| \(\dfrac{dX_i}{dt}=X_i m_i(\mathbf X)\) | Crescimento de uma comunidade com parâmetros de Malthus variáveis. | \(m_i\): taxa per capita de crescimento, dependente de recursos, competição e ambiente aleatório. | **Cap. 8.6–8.7** |
| \(\dot{\mathbf X}=M\nabla W(\mathbf X)\) | **Trajetória de ascensão mais íngreme** em uma função potencial ecológica \(W\). | \(W\): potencial/função de organização ou adequação; \(\nabla W\): direção de maior aumento; \(M\): matriz de mobilidade/coeficientes dinâmicos. | **Cap. 8.3–8.4** |
| \(\dfrac{dW}{dt}=\nabla W\cdot\dot{\mathbf X}\) | Taxa de mudança do potencial da comunidade. | Produto entre gradiente do potencial e velocidade da trajetória; testa se o sistema sobe ou desce no espaço de estados. | **Cap. 8.3–8.4** |
| \(\sigma=\sum_kJ_kX_k\) | Produção de entropia em uma comunidade em competição. | \(J_k\): fluxos ecológicos; \(X_k\): forças conjugadas; o somatório mede dissipação irreversível. | **Cap. 8.4** |

## 7. Redes ecológicas, diversidade e ascendência

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(H'=-\sum_ip_i\ln p_i\) | Diversidade de espécies ou distribuição de fluxos. | \(p_i\): proporção do componente/fluxo \(i\); \(H'\): incerteza/diversidade. | **Cap. 4; Cap. 9.5** |
| \(A=T\,I\) | Ascendência da rede. | \(T\): throughflow total; \(I\): informação mútua entre entradas e saídas/compartimentos. | **Cap. 9.5; Cap. 7.5** |
| \(C=T\,H\) | Capacidade máxima de organização informacional. | \(H\): entropia total da distribuição de fluxos; \(C\): teto de ascendência para aquele tamanho de sistema. | **Cap. 9.5** |
| \(\Phi=C-A\) | Capacidade de desenvolvimento/reserva organizacional. | Diferença entre potencial de organização e organização realizada; pode representar flexibilidade, mas não é automaticamente resiliência. | **Cap. 9.5; Cap. 13** |
| \(\text{ascendência relativa}=A/C\) | Fração de capacidade organizacional já realizada. | Valores maiores indicam mais organização relativa; valores próximos de 1 podem indicar pouca margem de reorganização. | **Cap. 9.5; Cap. 13** |
| \(\text{diversidade trófica}=-\sum_iq_i\ln q_i\) | Diversidade da distribuição entre níveis/caminhos tróficos. | \(q_i\): fração de fluxo no nível ou ligação \(i\). | **Cap. 9.5** |
| \(\text{conectância}=L/L_{max}\) | Densidade de conexões da rede. | \(L\): ligações observadas; \(L_{max}\): ligações possíveis. | **Cap. 9.2–9.5** |
| \(\text{throughflow total}=\sum_iT_i\) | Escala de atividade da rede. | Soma dos fluxos que atravessam os compartimentos. | **Cap. 9.3–9.7** |

## 8. Vegetação e biosfera

| Equação/conta | O que é calculado | Significado de cada elemento | Capítulo |
|---|---|---|---|
| \(P_{net}=P_{gross}-R\) | Produção primária líquida. | \(P_{gross}\): fotossíntese/produção bruta; \(R\): respiração; \(P_{net}\): biomassa/energia acumulada. | **Cap. 10 — Thermodynamics of Vegetation** |
| \(R_n=H+LE+G+S\) | Balanço de energia da camada vegetal. | Radiação líquida é distribuída entre calor sensível, evapotranspiração, solo e armazenamento. | **Cap. 10.2–10.4** |
| \(\sigma_{veg}=\int_V\sum_kJ_kX_k\,dV\) | Produção interna de entropia na vegetação. | Integral no volume da camada; contabiliza fluxos dissipativos de calor, água, gases e reações bioquímicas. | **Cap. 10.4** |
| \(Ex_{rad}=Q\,\psi(T_s,T_0)\) | Exergia da radiação solar. | \(Q\): fluxo radiativo; \(\psi\): fator de qualidade termodinâmica determinado pelas temperaturas solar e terrestre. | **Cap. 10.5–10.6** |
| \(\text{entropia excedente}=\sigma_{observada}-\sigma_{referência}\) | **Sobreprodução de entropia** como indicador de degradação sob pressão antropogênica. | Compara um ecossistema observado com uma referência natural; aumento relativo pode indicar perda de integridade. | **Cap. 10.8** |
| \(E_{in}^{solar}+E_{in}^{anthro}=E_{out}+E_{stored}+E_{diss}\) | Balanço energético de um ecossistema sob pressão humana. | Separa energia solar, energia artificial, exportações, armazenamento e dissipação. | **Cap. 10; Cap. 11** |
| \(\dfrac{dS_{bio}}{dt}=S_{prod}-S_{export}\) | Balanço anual de entropia da biosfera. | \(S_{prod}\): entropia produzida por metabolismo e degradação; \(S_{export}\): entropia removida para o ambiente/espaço. | **Cap. 11.4–11.5** |
| \(\Delta S_{annual}=\int_{year}\sigma(t)dt-\int_{year}\Phi_S(t)dt\) | Incremento anual de entropia da biosfera. | Integra produção e exportação durante um ciclo anual; em estado estacionário, o saldo médio tende a zero na fronteira escolhida. | **Cap. 11.5** |
| \(Ex_{biosphere}=Ex_{organic}+Ex_{chemical}+Ex_{structure}\) | Exergia total da biosfera. | Soma da exergia de matéria orgânica, gradientes químicos e organização estrutural/informacional. | **Cap. 11.7–11.8** |

## 9. A formulação da Quarta Lei ecológica

A formulação do livro é uma hipótese de **otimização termodinâmica ecológica**. Em forma compacta:

\[
\boxed{\max\;Ex_{eco}(\mathbf X)}
\]

sujeita a:

\[
\begin{aligned}
&\dot{\mathbf X}=\mathbf f(\mathbf X,\mathbf u),\\
&\text{balanços de energia e matéria},\\
&\sigma\geq0,\\
&\text{recursos, temperatura, espaço e fronteiras limitantes}.
\end{aligned}
\]

### Significado de cada elemento

- **\(Ex_{eco}(\mathbf X)\):** eco-exergia do estado ecológico, uma medida do trabalho útil potencial associado à biomassa, composição, informação e organização do sistema.
- **\(\max\):** hipótese de que, durante desenvolvimento e seleção, configurações que acumulam/retêm mais exergia tendem a ser favorecidas.
- **\(\mathbf X\):** vetor de estados: biomassa, nutrientes, espécies, estoques, energia e estrutura da rede.
- **\(\dot{\mathbf X}=\mathbf f(\mathbf X,\mathbf u)\):** dinâmica ecológica; os estados mudam conforme processos internos e forçantes externas.
- **\(\mathbf u\):** entradas/forçantes: radiação, água, nutrientes, temperatura, perturbação ou energia antropogênica.
- **balanços:** impedem que o modelo crie ou destrua matéria/energia sem contabilização.
- **\(\sigma\geq0\):** produção de entropia não negativa, exigida pela segunda lei.
- **restrições:** limites físicos, químicos, biológicos e espaciais que impedem uma maximização ilimitada.

Uma forma alternativa, quando a variável escolhida é armazenamento de exergia, é:

\[
\frac{dEx_{stored}}{dt}>0
\]

durante uma fase de desenvolvimento não perturbada, até que o sistema encontre um estado limitado por recursos, ambiente ou estrutura.

Outra forma, ligada a Jørgensen e à tradição de Odum, é:

\[
\frac{d}{dt}\left(Ex_{eco},\;Ex_{sp},\;A\right)
\quad\text{tende a valores positivos durante desenvolvimento,}
\]

mas essa relação é uma tendência/hipótese dependente das condições, não uma monotonicidade universal.

## 10. Cadeia de derivação termodinâmica

O livro articula os níveis da teoria da seguinte forma:

\[
\text{primeira lei}
\rightarrow
\text{balanço de energia e matéria}
\]

\[
\text{segunda lei}
\rightarrow
\text{produção de entropia e irreversibilidade}
\]

\[
\text{Prigogine}
\rightarrow
\text{sistemas abertos longe do equilíbrio}
\]

\[
\text{exergia}
\rightarrow
\text{trabalho útil e distância do equilíbrio}
\]

\[
\text{dinâmica ecológica}
\rightarrow
\text{cadeias, competição e redes}
\]

\[
\text{otimização ecológica}
\rightarrow
\text{hipótese de quarta lei/eco-exergia máxima}.
\]

## 11. O que é realmente “global” no balanço de radiação

O balanço global não significa que a Terra seja tratada como uma caixa homogênea sem regiões. É uma média planetária que equilibra:

1. radiação solar incidente;
2. reflexão por nuvens, atmosfera e superfície;
3. absorção pela superfície/atmosfera;
4. emissão de radiação infravermelha;
5. conversão parcial em calor, evapotranspiração, circulação e produção biológica;
6. exportação de entropia para o espaço.

No modelo mais simples:

\[
\underbrace{(1-\alpha)\frac{S_0}{4}}_{\text{energia solar absorvida}}
=
\underbrace{\sigma T_e^4}_{\text{radiação térmica emitida}}.
\]

O termo esquerdo é uma **entrada de energia**; o termo direito é uma **saída radiativa**. Para a termodinâmica ecológica, importa também que a entrada solar é radiação de alta qualidade e a saída terrestre é radiação de menor temperatura e maior entropia específica. Essa diferença permite a existência de trabalho ecológico, circulação e vida.

## Observações de precisão

- A obra apresenta a Quarta Lei como **tentativa**, não como lei física consensual.
- Maximização de exergia, máxima potência, máxima produção de entropia e ascendência são propostas diferentes; podem ser complementares, mas não são matematicamente equivalentes em todos os modelos.
- A forma numérica da exergia depende do estado de referência, das concentrações, da temperatura e das espécies incluídas.
- Em sistemas ecológicos longe do equilíbrio, potenciais de equilíbrio e funções termodinâmicas devem ser interpretados com cuidado; a própria obra discute os limites dessa transposição.
- A equação global de radiação é uma média planetária e não substitui balanços locais de superfície, vegetação, atmosfera, oceano e solo.

## Referências

[1]: https://shop.elsevier.com/books/towards-a-thermodynamic-theory-for-ecological-systems/jorgensen/978-0-08-044166-5 "Elsevier — descrição oficial, sumário completo, capítulos sobre exergia, radiação, cadeias tróficas e quarta lei"

[2]: https://books.google.com/books?id=5j7TMmhQbPoC "Google Books — registro bibliográfico, autores, editora, ano e extensão da obra"

[3]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7517404/ "Thermodynamics in Ecology — revisão de leis termodinâmicas, exergia e princípios de otimização ecológica"

[4]: http://users.df.uba.ar/solari/Docencia/Complejos-07/termo2.pdf "Svirezhev — artigo com balanço de entropia de ecossistemas, produção primária, respiração e hipótese do bombeamento de entropia"

[5]: https://www.sciopen.com/article/10.3934/environsci.2023029 "Revisão sobre eco-exergia em ciências ambientais"
