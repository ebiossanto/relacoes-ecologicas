# Formalizações matemáticas em *A New Ecology: Systems Perspective*

**Søren Nors Nielsen, Brian D. Fath, Simone Bastianoni, João C. Marques, Felix Müller, Bernard C. Patten, Robert E. Ulanowicz, Sven E. Jørgensen e Enzo Tiezzi.** A primeira edição foi publicada pela Elsevier em 2007, com 288 páginas. A segunda edição, publicada em 2020, reorganiza e amplia a teoria, com 259 páginas no registro da Universidade de Copenhague.

O livro não é uma continuação linear de um único modelo de Howard T. Odum. É uma síntese de ecologia de sistemas pós-Odum que combina termodinâmica, exergia, dinâmica não linear, hierarquia, teoria da informação, análise de redes ecológicas e teoria da ascendência de Ulanowicz.

## As seis propriedades unificadoras

Na formulação da primeira edição, os ecossistemas são caracterizados por:

1. **abertura física**;
2. **abertura ôntica**;
3. **direcionalidade**;
4. **conectividade**;
5. **dinâmica complexa de crescimento e desenvolvimento**;
6. **dinâmica complexa de resposta a distúrbios**.

A segunda edição explicita ainda mais a **organização hierárquica e auto-organizadora**, tratando-a como eixo transversal entre conectividade, direção e dinâmica. A abertura ôntica é uma tese conceitual sobre indeterminação, novidade e emergência; por isso, ela não se reduz a uma equação única do mesmo modo que um balanço de fluxo.

> As expressões abaixo estão em **notação matemática normalizada**. Em especial, as equações de análise de redes seguem a notação de Network Environ Analysis apresentada na obra; pequenas diferenças de índices e convenções aparecem entre a primeira e a segunda edição.

## Lista: equação/conta → o que é descrito/calculado → capítulo

| Equação ou cálculo | O que é descrito/calculado | Capítulo/seção |
|---|---|---|
| \(\dfrac{dE}{dt}=E_{in}-E_{out}+E_{stored}\) | **Balanço de energia** de um ecossistema aberto. A manutenção da organização exige entrada de energia/exergia e exportação de degradação/entropia. | **Cap. 2 — Ecosystems Have Thermodynamic Openness**; Cap. 7. |
| \(\dfrac{dS}{dt}=\Pi_S-\Phi_S\) | **Balanço de entropia em sistema aberto**: produção interna de entropia \(\Pi_S\) menos o fluxo de entropia exportado. | **Cap. 2 — Second Law of Thermodynamics Interpreted for Open Systems**. |
| \(\dfrac{dS}{dt}\geq0\) para sistema isolado | **Segunda lei**: um sistema ecológico isolado tenderia à degradação da exergia e ao máximo de entropia. A abertura não é detalhe, mas condição de persistência. | **Cap. 2.2 — An Isolated System Would Die**. |
| \(Ex=(H-H_0)-T_0(S-S_0)\) | **Exergia**: máximo trabalho útil que o sistema pode realizar ao passar do estado atual para o estado ambiental de referência. | **Cap. 2; Cap. 7.5 — Exergy, Ascendency, Gradients, and Ecosystem Development**. |
| \(Ex_{eco}=\sum_i\beta_iC_i\) | **Eco-exergia**: biomassa/concentração dos componentes ponderada pelos coeficientes \(\beta_i\), que representam a distância organizacional/informacional em relação ao ambiente de referência. | **Cap. 7.5; Cap. 10 — Applications of Eco-Exergy**. |
| \(Ex_{sp}=Ex_{eco}/B\) | **Eco-exergia específica**, isto é, exergia ecológica por unidade de biomassa; permite comparar sistemas de tamanhos diferentes. | **Cap. 7.5; Cap. 10.5**. |
| \(O=A/V\) | Medida geométrica de **abertura física**: razão entre área de fronteira e volume. Sistemas menores ou mais fragmentados tendem a apresentar maior área de contato proporcional. | **Cap. 2.3 e 2.6 — Physical Openness and Allometric Principles**. |
| \(Y=aM^b\) | **Relação alométrica** entre massa/tamanho \(M\) e fluxo, área, metabolismo ou outra propriedade. É usada para quantificar como a abertura e os fluxos mudam com a escala. | **Cap. 2.6**. |
| \(J_{in}\neq0,\;J_{out}\neq0\) | Critério de **sistema aberto**: matéria e energia atravessam a fronteira. O equilíbrio termodinâmico não é o estado normal de um ecossistema vivo. | **Cap. 2**. |
| \(\Delta I\sim\Delta\text{novidade}\) e \(\text{estado futuro}\not\equiv F(\text{estado passado})\) | Formalização conceitual da **abertura ôntica**: não se trata apenas de trocar matéria e energia, mas de permitir novidade, indeterminação, seleção criativa e emergência de propriedades não especificadas previamente. | **Cap. 3 — Ecosystems Have Ontic Openness**. |
| \(\mathbf X_{t+1}=F(\mathbf X_t,\mathbf u_t,\boldsymbol\xi_t)\) | Modelo geral de sistema com **incerteza, variação e agência**: estado ecológico, forçantes e perturbações aleatórias não determinam completamente o futuro. | **Cap. 3.5–3.10; Cap. 8**. |
| \(f_{ij}\) | **Fluxo interno** da unidade/compartimento \(j\) para \(i\); é a variável básica da rede trófica, metabólica ou de materiais. | **Cap. 4 — Ecosystems Have Connectivity; Network Environ Analysis Primer**. |
| \(z_j\), \(y_i\) | **Entrada de fronteira** em \(j\) e **saída de fronteira** em \(i\). Fecham a ligação entre o ecossistema e seu ambiente. | **Cap. 4.6**. |
| \(T_i= z_i+\sum_j f_{ij}=y_i+\sum_j f_{ji}\) | **Throughflow** do compartimento \(i\): fluxo total que entra ou sai dele em estado estacionário. | **Cap. 4.6 — Basic Notations for Network Environ Analysis**. |
| \(TST=\sum_iT_i\) | **Total System Throughflow**: soma dos throughflows de todos os compartimentos; quantifica a magnitude total de atividade da rede. | **Cap. 4.6; Cap. 7.5**. |
| \(g_{ij}=f_{ij}/T_j\) | **Intensidade de fluxo normalizada**: fração do throughflow de \(j\) que segue para \(i\). | **Cap. 4.6 — Flow Analysis**. |
| \(c_{ij}=f_{ij}/x_j\) | **Intensidade de armazenamento/fluxo** por estoque \(x_j\); relaciona taxa de passagem a armazenamento do compartimento. | **Cap. 4.6 — Storage Analysis**. |
| \(d_{ij}=(f_{ij}-f_{ji})/T_i\) | **Utilidade líquida** da ligação entre dois compartimentos; identifica direção e assimetria do intercâmbio. | **Cap. 4.6 — Utility Analysis**. |
| \(N=(I-G)^{-1}=I+G+G^2+G^3+\cdots\) | **Matriz integral de fluxos**. O termo \(I\) representa o caminho direto/de fronteira; \(G^m\) soma contribuições indiretas de caminhos de comprimento \(m\). | **Cap. 4.6 — Network Environ Analysis**. |
| \(Q=(I-P)^{-1}\) | **Matriz integral de armazenamento**, somando efeitos diretos e indiretos de retenção ao longo dos caminhos da rede. | **Cap. 4.6**. |
| \(U=(I-D)^{-1}\) | **Matriz integral de utilidade**: agrega influências líquidas diretas e indiretas entre os componentes. | **Cap. 4.6**. |
| \(a_{ij}\) | **Número de caminhos** entre compartimentos; mede proliferação de caminhos e não apenas a intensidade de um fluxo individual. | **Cap. 4.6 — Pathway Analysis**. |
| \(\text{conectância}=L/L_{max}\) | **Densidade de ligações** da rede, com \(L\) ligações presentes e \(L_{max}\) ligações possíveis. | **Cap. 4.5; Cap. 4.7**. |
| \(\text{link density}=L/S\) | **Densidade média de ligações por componente**, uma medida alternativa à conectância para comparar redes com diferentes números de nós. | **Cap. 4.7 — Cardinal Hypotheses**. |
| \(\text{Finn Cycling Index}=T_{cycled}/TST\) | **Índice de reciclagem**: fração do throughflow total que participa de ciclos internos antes de sair do sistema. | **Cap. 4; aplicações do Cap. 10**. |
| \(p_{ij}=f_{ij}/TST\) | Probabilidade normalizada de um fluxo na rede; base para entropia, diversidade de fluxos e informação mútua. | **Cap. 4; Cap. 7; Cap. 10**. |
| \(H=-\sum_{ij}p_{ij}\ln p_{ij}\) | **Entropia/diversidade de fluxos**: mede como o fluxo total se distribui por diferentes caminhos e ligações. | **Cap. 4; Cap. 10.4 — Ascendency, Redundancy, and Development Capacity**. |
| \(I=\sum_{ij}p_{ij}\ln\left(\dfrac{p_{ij}}{p_{i.}p_{.j}}\right)\) | **Informação mútua** entre origem e destino dos fluxos; mede o grau de organização/coordenação da rede. | **Cap. 4; Cap. 10.4**. |
| \(A=TST\,I\) | **Ascendência** de Ulanowicz: quantidade total de fluxo multiplicada pela informação mútua da rede. Mede atividade integrada e organização, não apenas quantidade de energia. | **Cap. 4; Cap. 7.5; Cap. 10.4 e 10.8**. |
| \(C=TST\,H\) | **Capacidade da rede**: limite potencial de organização dado o volume total e a diversidade de distribuição dos fluxos. | **Cap. 10.4**. |
| \(\Phi=C-A\) | **Capacidade de desenvolvimento** ou reserva de organização: diferença entre capacidade total e ascendência efetivamente realizada. | **Cap. 10.4**. |
| \(A/C\) | **Ascendência relativa**: fração da capacidade potencial da rede que está organizada em fluxos integrados. | **Cap. 10.4; Cap. 10.8**. |
| \(\dfrac{dA}{dt}>0\), sob desenvolvimento e sem perturbação dominante | Hipótese de **agregação/ascensão da rede**: crescimento pode aumentar throughflow, armazenamento, ascendência e organização, embora o livro ressalte tensões entre ordem e flexibilidade. | **Cap. 4.7; Cap. 7.5**. |
| \(\dfrac{dTST}{dt}>0\) | **Maximização de throughflow**: hipótese de crescimento da atividade sistêmica, relacionada ao princípio de potência máxima de Odum. | **Cap. 4.7 — CH-5 Network Throughflow Maximization**. |
| \(\dfrac{dX_{stored}}{dt}>0\) | **Maximização de armazenamento** em fases de desenvolvimento; conecta biomassa, matéria orgânica e reserva de energia/exergia. | **Cap. 4.7 — CH-6 Network Storage Maximization**. |
| \(\text{indirect flow}_{ij}=N_{ij}-G_{ij}\) | **Efeito indireto** de uma unidade sobre outra; quantifica por quantos caminhos uma alteração se propaga além da ligação imediata. | **Cap. 4.6–4.7**. |
| \(\dfrac{dX}{dt}=F(X,\theta)\) | **Dinâmica de crescimento/desenvolvimento** de estoques, espécies, fluxos ou estrutura ecológica. | **Cap. 7 — Ecosystems Have Complex Dynamics—Growth and Development**. |
| \(\dfrac{dX_i}{dt}=P_i(\mathbf X)-R_i(\mathbf X)+I_i-O_i\) | Balanço de **produção, respiração, entrada e saída** de cada componente durante sucessão ou desenvolvimento. | **Cap. 7.2; Cap. 7.6**. |
| \(P=J\,E\), \(\dfrac{dP}{d\theta}=0\) | **Princípio da potência máxima**: configuração selecionada tende a maximizar o processamento útil de energia, sob restrições do ambiente. | **Cap. 7.4 — The Maximum Power Principle**. |
| \(\text{orientor}=f(Ex,A,TST,\text{gradientes})\) | **Orientadores ecológicos**: variáveis usadas para descrever a direção de desenvolvimento, como exergia, ascendência, potência, gradiente e armazenamento. | **Cap. 7.3–7.5**. |
| \(\dfrac{dEx}{dt}>0\) e/ou \(\dfrac{dA}{dt}>0\) | Tendências quantitativas de **sucessão e aggradation**; o sistema pode aumentar exergia e organização, mantendo abertura e dissipação. | **Cap. 7.5–7.6**. |
| \(\dfrac{dp_i}{dt}=\alpha_i p_i(F_i-\bar F)\) | Forma normalizada de **modelo dinamicamente estrutural**: a participação de um componente aumenta quando seu desempenho supera a média da comunidade. | **Cap. 7.6 — Structurally Dynamic Modeling**. |
| \(\mathbf x_{t+1}=F(\mathbf x_t,\mathbf u_t)\) | Modelo de **distúrbio e recuperação**; acompanha estados antes, durante e depois de uma perturbação. | **Cap. 8 — Complex Dynamics—Disturbance and Decay**. |
| \(\mathbf x^*=F(\mathbf x^*)\) | **Estado de equilíbrio/atrator** usado para avaliar se o sistema retorna, muda para outro regime ou decai após uma perturbação. | **Cap. 8.3–8.5**. |
| \(J=\dfrac{\partial F}{\partial\mathbf x}\big|_{\mathbf x^*}\) | **Jacobiana local** da dinâmica; seus autovalores indicam crescimento, decaimento, oscilação ou instabilidade perto do estado de referência. | **Cap. 8 — Adaptability and Adaptive Cycles**. |
| \(\lambda_{max}<0\) | Critério local de **estabilidade assintótica** em tempo contínuo; perturbações pequenas decaem quando o maior autovalor tem parte real negativa. | **Cap. 8**. |
| \(\lambda_{max}>0\) | Indica **instabilidade/divergência local**; o sistema pode mudar de regime, entrar em dinâmica complexa ou não retornar ao estado anterior. | **Cap. 8**. |
| \(\text{resiliência}\sim1/\tau_{return}\) | Medida operacional de **velocidade de recuperação**: quanto menor o tempo de retorno \(\tau_{return}\), maior a resiliência de retorno, sem esgotar a noção mais ampla de adaptabilidade. | **Cap. 8.4–8.5**. |
| \(\text{distúrbio}=\int_0^T|u(t)-u_0|dt\) | **Magnitude acumulada do distúrbio**, combinando intensidade e duração da pressão. | **Cap. 8.3 — Characteristics of Disturbance**. |
| \(\text{resposta}=\Delta X/\Delta u\) | **Sensibilidade** do ecossistema à mudança de uma forçante; pode ser calculada por experimento, modelo ou série temporal. | **Cap. 8; Cap. 10 — Ecosystem Health**. |
| \(\text{diversidade}=H'=-\sum_i p_i\ln p_i\) | Índice de **diversidade de espécies/fluxos**, usado como indicador complementar de organização e capacidade de resposta. | **Cap. 9; Cap. 10**. |
| \(\text{integridade}=f(Ex_{eco},Ex_{sp},A,A/C,H,\text{reciclagem})\) | **Indicador combinado de saúde/integridade ecossistêmica**; a obra discute o uso de eco-exergia e ascendência como indicadores, não uma única função universal. | **Cap. 10 — Ecosystem Health and Management Applications**. |
| \(\text{destruição de exergia}=T_0S_{gen}\) | Conecta irreversibilidade, produção de entropia e perda de capacidade de realizar trabalho. | **Cap. 2; Cap. 7; Cap. 10.5**. |
| \(\text{emergia}=\sum_i E_iTr_i\) | Medida de energia disponível incorporada nas entradas; aparece como instrumento complementar à exergia e à ascendência. | **Cap. 7.5; Cap. 10.7 — Eco-Exergy to Empower Ratio**. |
| \(\text{exergia/emergia}\) | Razão comparativa entre organização/trabalho potencial atual e energia histórica incorporada; usada como indicador de eficiência/estado do ecossistema, dependendo da normalização. | **Cap. 10.7**. |

## A análise de redes em forma compacta

A parte matemática mais característica de *A New Ecology* é a transformação de uma rede de fluxos em três camadas de cálculo:

### 1. Fluxos diretos e throughflow

Para cada compartimento \(i\):

\[
T_i=z_i+\sum_j f_{ij}=y_i+\sum_j f_{ji}.
\]

O primeiro lado soma entradas externas e fluxos internos que chegam; o segundo soma fluxos internos que saem e a exportação. Em estado estacionário, as duas formas coincidem.

### 2. Caminhos indiretos

Se \(G\) contém as intensidades normalizadas de fluxo, então:

\[
N=I+G+G^2+G^3+\cdots=(I-G)^{-1}.
\]

O termo \(G\) descreve uma passagem; \(G^2\), duas passagens; \(G^3\), três; e assim por diante. A matriz integral inclui os efeitos diretos e indiretos. Essa é a formalização quantitativa da ideia de que, em um ecossistema, uma espécie pode afetar outra por vários caminhos intermediários.

### 3. Organização informacional

Com os fluxos normalizados, calcula-se a informação mútua:

\[
I=\sum_{ij}p_{ij}\ln\frac{p_{ij}}{p_{i.}p_{.j}},
\]

e então a ascendência:

\[
A=TST\times I.
\]

A capacidade total pode ser escrita como:

\[
C=TST\times H,
\qquad
H=-\sum_{ij}p_{ij}\ln p_{ij},
\]

e a capacidade de desenvolvimento como:

\[
\Phi=C-A.
\]

Isso formaliza a tensão ecológica entre **organização** e **flexibilidade**: redes muito desorganizadas têm baixa ascendência; redes excessivamente rígidas podem ter pouca capacidade residual para reorganização.

## Síntese da “teoria unificada”

A arquitetura matemática do livro pode ser resumida assim:

\[
\text{abertura}
\longrightarrow
\text{fluxos e gradientes}
\longrightarrow
\text{rede conectada}
\longrightarrow
\text{ascendência e informação}
\longrightarrow
\text{crescimento/organização}
\longrightarrow
\text{resposta a distúrbios}.
\]

Ou, em termos de grandezas:

\[
(Ex,\;TST,\;A,\;C,\;\Phi,\;H,\;\lambda,\;\tau_{return})
\]

formam um conjunto de indicadores para descrever **atividade, organização, diversidade, reserva de desenvolvimento, estabilidade e recuperação**. O livro não afirma que uma única dessas métricas substitua a observação ecológica; a proposta é que elas sejam calculadas conjuntamente dentro das fronteiras e escalas do sistema estudado.

## Observações críticas de precisão

- A **ascendência** é uma métrica específica da análise de redes de Ulanowicz; não deve ser confundida com exergia ou entropia.
- **Entropia de Shannon**, **entropia termodinâmica** e **entropia de fluxo** têm relações formais, mas não são automaticamente a mesma grandeza física.
- **Abertura ôntica** é parcialmente conceitual. A equação de estado estocástica acima é uma tradução operacional, não uma definição literal universal do conceito.
- O princípio \(dA/dt>0\), a maximização de throughflow e o aumento de exergia são **hipóteses/orientadores de desenvolvimento** dependentes de contexto, não leis monotônicas para todos os ecossistemas.
- A segunda edição amplia a noção de hierarquia e auto-organização. Para um estudo histórico da “teoria unificada” pós-Odum, é útil citar a primeira edição de 2007 e a reformulação de 2020 separadamente.

## Referências

[1]: https://people.clas.ufl.edu/ulan/publications/ecosystems/newecol/ "Robert E. Ulanowicz — descrição da primeira edição de *A New Ecology*, autores, seis propriedades e aplicações"

[2]: https://books.google.com/books?id=DmYqwdz6GkEC "Google Books — registro bibliográfico da obra, autores, editora e extensão"

[3]: https://researchprofiles.ku.dk/en/publications/a-new-ecology-systems-perspective-2/ "University of Copenhagen Research Portal — segunda edição de 2020, autores, páginas, ISBN e resumo"

[4]: https://dokumen.pub/a-new-ecology-systems-perspective-2nbsped-0444637575-9780444637574.html "Texto público da segunda edição — sumário, hipóteses de redes e fórmulas de Network Environ Analysis"

[5]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7517404/ "Thermodynamics in Ecology — revisão sobre leis termodinâmicas, exergia e aplicações ecológicas"
