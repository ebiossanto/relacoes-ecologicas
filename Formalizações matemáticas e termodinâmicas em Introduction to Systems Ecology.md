# Formalizações matemáticas e termodinâmicas em *Introduction to Systems Ecology*

**Sven Erik Jørgensen — CRC Press, 2012, 311 páginas na versão catalogada / 360 páginas na página da editora.** A obra apresenta a ecologia de sistemas como uma integração de termodinâmica, bioquímica, organização hierárquica, teoria de redes e modelagem ecológica. Ela retoma temas associados a Howard T. Odum — fluxo de energia, potência máxima, energia incorporada/emergia e redes —, mas desloca o centro matemático para **exergia, eco-exergia, informação, estabilidade, modelos dinamicamente estruturais e propriedades emergentes**.

> As expressões abaixo estão em **notação matemática normalizada**. Jørgensen nem sempre apresenta cada relação como uma única equação isolada: algumas aparecem como balanços, definições termodinâmicas, índices, modelos diferenciais, tabelas ou procedimentos de cálculo. Onde a fórmula é uma forma geral da teoria, isso é indicado explicitamente.

## Lista por capítulo

| Equação ou cálculo | O que é descrito/calculado | Capítulo |
|---|---|---|
| \(\dfrac{dM}{dt}=\sum J_{M,in}-\sum J_{M,out}+R_M\) | **Balanço de matéria** em um ecossistema: entradas, saídas, armazenamento e produção/consumo interno do elemento ou composto \(M\). | **Cap. 2 — Conservation of Energy and Matter** |
| \(\dfrac{dE}{dt}=P_{in}-P_{out}+P_{stored}\) | **Balanço de energia** do ecossistema ou de um compartimento. A energia não desaparece, mas muda de forma, é armazenada ou deixa o sistema. | **Cap. 2** |
| \(\Delta E=Q-W\) | Forma termodinâmica da **primeira lei**: variação de energia interna como calor recebido menos trabalho realizado pelo sistema. | **Cap. 2 — The Conservation Laws** |
| \(G=H-TS\) | **Energia livre de Gibbs**: potencial para realizar trabalho não expansivo sob condições apropriadas de temperatura e pressão. Em ecologia, ajuda a avaliar reações bioquímicas e afastamento do equilíbrio. | **Cap. 2 — Other Thermodynamic Functions** |
| \(A=U-TS\) ou \(F=U-TS\) | **Energia livre de Helmholtz**, usada para expressar o trabalho máximo disponível em condições de volume e temperatura constantes. | **Cap. 2** |
| \(\Delta G=\Delta G^\circ+RT\ln Q\) | **Afinidade/reação química** em função do quociente de reação \(Q\). Indica a direção termodinâmica de processos bioquímicos no ecossistema. | **Cap. 2 — Other Thermodynamic Functions; Biochemistry of Ecosystems** |
| \(\mu_i=\mu_i^\circ+RT\ln a_i\) | **Potencial químico** de um componente, relacionado à atividade/concentração e ao transporte de matéria entre compartimentos. | **Cap. 2** |
| \(J_{lim}=\min(J_1,J_2,\ldots,J_n)\) | Formalização da **Lei do Mínimo de Liebig**: a taxa de crescimento ou produção fica limitada pelo recurso/condição que apresenta a menor disponibilidade relativa. | **Cap. 2 — Liebig’s Law of Minimum** |
| \(\text{BCF}=C_{organismo}/C_{água}\) | **Fator de bioconcentração**: relação entre a concentração de um contaminante no organismo e no meio. | **Cap. 2 — Bioaccumulation and Biomagnification** |
| \(\text{BMF}=C_{predador}/C_{presa}\) | **Fator de biomagnificação** entre níveis tróficos. Valores acima de 1 indicam aumento da concentração ao longo da cadeia alimentar. | **Cap. 2** |
| \(\dfrac{dC_i}{dt}=\sum_j J_{ji}-\sum_j J_{ij}+S_i-L_i\) | **Modelo de compartimentos** para ciclos de nutrientes e contaminantes; fecha o balanço de cada compartimento do ecossistema. | **Cap. 2 — Cycling in Ecosystems and in the Ecosphere** |
| \(\tau_i=M_i/J_i\) | **Tempo de residência/turnover** de um estoque: quantidade armazenada dividida pelo fluxo que o atravessa. | **Cap. 2 — Cycling** |
| \(E_{net}=E_{gross}-R\) | **Produção líquida**: produção bruta menos respiração/custo metabólico. | **Cap. 2 — Energy Flows in Ecosystems** |
| \(P=J\,E\) | **Potência** como fluxo de energia multiplicado pelo potencial/qualidade energética. É a forma quantitativa usada para continuar o princípio de máxima potência de Odum. | **Cap. 3 — The Maximum Power Principle** |
| \(\dfrac{dP}{d\theta}=0\), com \(P(\theta)=J(\theta)E(\theta)\) | **Condição de potência máxima** em relação a um parâmetro ecológico \(\theta\), como intensidade de fluxo, tamanho de compartimento ou estratégia de crescimento. | **Cap. 3** |
| \(\eta=E_{out}/E_{in}\) | **Eficiência de transformação** de energia. Jørgensen a trata junto com potência, energia incorporada e exergia, evitando confundir eficiência percentual com capacidade total de realização de trabalho. | **Cap. 3** |
| \(E_m=\sum_i J_i\tau_i\) | **Energia incorporada**: soma das contribuições energéticas diretas e indiretas necessárias à produção de um bem, serviço ou componente ecológico. | **Cap. 3 — Embodied Energy/Emergy** |
| \(\text{Emergia}=\sum_i E_i\,Tr_i\) | **Emergia**: energia disponível previamente usada, direta e indiretamente, para gerar um produto; \(Tr_i\) representa a transformidade do fluxo de entrada. | **Cap. 3** |
| \(\text{Transformidade}=E_{input,embodied}/E_{output}\) | Relação entre energia incorporada e energia do produto. Permite colocar fluxos de qualidades diferentes em uma base comum de análise energética. | **Cap. 3** |
| \(\dfrac{dX_i}{dt}=P_i(X)-R_i(X)-L_i(X)\) | **Ecossistema como reator bioquímico**: produção, transformação, respiração, decomposição, exportação e perdas de cada substância ou biomassa. | **Cap. 3 — Ecosystem as a Biochemical Reactor** |
| \(\Delta Ex=(H-H_0)-T_0(S-S_0)\) | **Exergia termodinâmica**: máximo trabalho útil que um sistema pode realizar ao passar do estado atual ao estado de referência do ambiente \(0\). | **Cap. 3 — Exergy** |
| \(Ex=RT\sum_i n_i\ln(c_i/c_i^*)\) | Forma idealizada para calcular a **exergia de mistura/composição** em relação a uma concentração de referência \(c_i^*\). A forma exata depende do modelo e da convenção de estado-padrão. | **Cap. 3; Cap. 4** |
| \(Ex_{eco}=\sum_i \beta_i C_i\) | **Eco-exergia**: exergia ecológica aproximada como soma da biomassa/concentração \(C_i\) ponderada por \(\beta_i\), coeficiente que representa a distância termodinâmica/informacional do componente em relação à matéria de referência. | **Cap. 3 — Eco-Exergy and Information** |
| \(Ex_{sp}=Ex_{eco}/B\) | **Eco-exergia específica**: eco-exergia por unidade de biomassa ou matéria seca; permite comparar o grau de organização de ecossistemas de tamanhos diferentes. | **Cap. 3; Cap. 4** |
| \(S=-k\sum_i p_i\ln p_i\) | **Entropia estatística** de uma distribuição de estados, espécies, moléculas ou informações genéticas. | **Cap. 4 — Irreversibility and Order** |
| \(\dfrac{dS}{dt}=\Pi-\Phi\) | **Balanço de entropia em sistema aberto**: produção interna \(\Pi\) menos exportação/fluxo de entropia \(\Phi\). Um ecossistema pode manter ordem interna exportando entropia para o ambiente. | **Cap. 4 — Open Systems and the Second Law** |
| \(\dfrac{dS}{dt}\geq 0\) para sistema isolado | **Segunda lei da termodinâmica**: a entropia total não diminui em um sistema isolado; em ecossistemas abertos, a redução local pode ser compensada por exportação e dissipação. | **Cap. 4** |
| \(\dfrac{dEx}{dt}=Ex_{in}-Ex_{out}-Ex_{destroyed}+Ex_{stored}\) | **Balanço de exergia**: distingue exergia importada, exportada, armazenada e destruída por irreversibilidades. | **Cap. 4 — Dissipative Structure and Eco-Exergy** |
| \(Ex_{destroyed}=T_0S_{gen}\) | **Destruição de exergia** proporcional à entropia gerada, com temperatura ambiental de referência \(T_0\). | **Cap. 4** |
| \(Ex_{organic}=\sum_i n_i\,\Delta g_i\) | **Exergia de matéria orgânica/organismos**: soma das contribuições químicas dos constituintes em relação ao ambiente de referência. | **Cap. 4 — How to Calculate Exergy of Organic Matter and Organisms** |
| \(\Delta G=\sum_i \nu_i\mu_i\) | **Energia livre de reação bioquímica**, baseada nos coeficientes estequiométricos \(\nu_i\) e potenciais químicos dos reagentes/produtos. | **Cap. 5 — The Biochemistry of Ecosystems** |
| \(\sum_i a_iA_i\rightarrow\sum_j b_jB_j\) | **Equação estequiométrica** de transformação bioquímica. Os coeficientes fecham a conservação de átomos, carga e matéria. | **Cap. 5 — Ecological Stoichiometry** |
| \(\text{C:N:P}=c:n:p\) | **Razões estequiométricas ecológicas** entre carbono, nitrogênio e fósforo; usadas para diagnosticar limitações de crescimento, qualidade da biomassa e transferência trófica. | **Cap. 5** |
| \(\dfrac{dX_i}{dt}=f_i(\mathbf X,\mathbf p,t)\) | **Modelo de desenvolvimento de ecossistema**: estoques de biomassa e recursos variam no tempo conforme fluxos bioquímicos e parâmetros ambientais. | **Cap. 6 — Thermodynamic Interpretation of Ecosystem Growth and Development** |
| \(Ex(t_2)>Ex(t_1)\) durante desenvolvimento, sob condições apropriadas | Critério de **aumento de eco-exergia durante sucessão/crescimento**: a organização tende a acumular biomassa e informação funcional, embora a relação não seja monotônica em todo caso. | **Cap. 6** |
| \(\dfrac{dEx}{dt}=\dfrac{\partial Ex}{\partial \mathbf X}\cdot\dfrac{d\mathbf X}{dt}+\dfrac{\partial Ex}{\partial t}\) | **Derivada da eco-exergia ao longo da trajetória ecológica**, permitindo separar mudança de composição/estrutura da mudança de forçamento externo. | **Cap. 6** |
| \(\dfrac{dX_i}{dt}=f_i(\mathbf X,\mathbf p)\), \(\dfrac{dp_i}{dt}=g_i(\mathbf X,\mathbf p)\) | **Modelo dinamicamente estrutural (SDM)**: além dos estoques \(X_i\), os próprios parâmetros \(p_i\) mudam conforme seleção, adaptação ou alteração da estrutura comunitária. | **Cap. 7 — The Ecological Law of Thermodynamics; Structurally Dynamic Models** |
| \(\dfrac{dp_i}{dt}=\alpha_i\,p_i\,[F_i(\mathbf X)-\bar F]\) | Forma normalizada de **seleção estrutural**: a fração/participação de um componente aumenta quando seu desempenho \(F_i\) supera a média comunitária \(\bar F\). | **Cap. 7; exemplo dos tentilhões de Darwin** |
| \(\text{ELT}:\quad \dfrac{dEx_{eco}}{dt}\geq 0\) em desenvolvimento idealizado | **Lei Ecológica da Termodinâmica (ELT)** proposta por Jørgensen: ecossistemas tendem, sob condições de desenvolvimento, a aumentar armazenamento de eco-exergia, organização e informação, sujeito a restrições e perturbações. Não é uma lei universal no mesmo sentido da primeira lei. | **Cap. 7** |
| \(Y=aM^b\) | **Relação alométrica** entre tamanho/massa \(M\) e fluxo, consumo, metabolismo ou característica estrutural \(Y\). | **Cap. 8 — Ecosystems Are Open Systems** |
| \(O=J_{in}/B\) ou \(O=J_{in}/J_{internal}\) | Índice de **abertura física**: intensidade dos fluxos que atravessam a fronteira em relação à biomassa ou aos fluxos internos. A forma exata depende da definição adotada no modelo. | **Cap. 8 — Quantification of Openness** |
| \(\dot{\mathbf X}=\mathbf f(\mathbf X)\), \(J=\partial\mathbf f/\partial\mathbf X\) | **Jacobiana de um sistema ecológico**, usada para avaliar resposta local, estabilidade e interação entre níveis hierárquicos. | **Cap. 9 — Hierarchical Organization** |
| \(x_{t+1}=F(x_t)\), \(\lambda=\lim_{T\to\infty}\frac1T\sum_{t=1}^{T}\ln|F'(x_t)|\) | **Dinâmica discreta e expoente de Lyapunov** para distinguir convergência, ciclos e caos em sistemas sujeitos a distúrbios. | **Cap. 9; Cap. 11** |
| \(H'=-\sum_i p_i\ln p_i\) | **Índice de diversidade de Shannon**; mede a diversidade de espécies, componentes ou estados. | **Cap. 10 — Ecosystems Have a High Diversity** |
| \(D=\exp(H')\) | **Número efetivo de espécies** associado à diversidade de Shannon; converte o índice logarítmico em uma escala de riqueza equivalente. | **Cap. 10** |
| \(\dfrac{dX}{dt}=rX\left(1-\dfrac{X}{K}\right)\) | Modelo-base de **crescimento limitado** usado para discutir diversidade, competição e capacidade de suporte. | **Cap. 10** |
| \(R=\Delta disturbance/\Delta state\) | Medida genérica de **sensibilidade/resposta a distúrbio**. Quanto menor a mudança de estado para um mesmo impacto, maior a resistência aparente. | **Cap. 11 — High Buffer Capacity** |
| \(B=\dfrac{\Delta I}{\Delta X}\) ou \(B=\left|\dfrac{dI}{dX}\right|\) | **Capacidade de tamponamento**: relação entre alteração imposta/impacto \(I\) e mudança observada no estado ecológico \(X\). A definição pode ser invertida conforme a convenção: é essencial declarar qual grandeza está no numerador. | **Cap. 11 — Hysteresis and Buffer Capacities** |
| \(X_{out}=F(X_{in})\), com trajetórias diferentes na subida e na descida | **Histerese ecológica**: o estado final depende da história do sistema; o retorno do forçamento não necessariamente devolve o ecossistema ao estado inicial. | **Cap. 11** |
| \(\mathbf x_{t+1}=F(\mathbf x_t,\mathbf u_t)\) | Modelo de **distúrbios, estabilidade e resiliência**; permite comparar recuperação, colapso, múltiplos equilíbrios e atratores. | **Cap. 11 — Chaos, Disturbances, and Buffer Capacities** |
| \(\dfrac{dX_i}{dt}=\sum_j T_{ji}X_j-\sum_jT_{ij}X_i+z_i-y_i\) | **Modelo de rede ecológica/compartimental**: transferências entre espécies ou compartimentos, entradas externas \(z_i\) e saídas \(y_i\). | **Cap. 12 — Ecological Networks** |
| \(T_{ij}=\text{fluxo de }i\text{ para }j\) | **Matriz de fluxos da rede**; suas linhas/colunas permitem calcular conectância, caminhos, ciclos, eficiência e distribuição de matéria/energia. | **Cap. 12 — Network Analyses** |
| \(C=\dfrac{L}{S^2}\) | **Conectância** de uma rede, com \(L\) ligações observadas e \(S\) nós/compartimentos; mede a densidade de conexões. | **Cap. 12** |
| \(p_{ij}=T_{ij}/T_{..}\) | Normalização de fluxos para obter probabilidades de passagem na rede. É a base de índices de diversidade de fluxos e organização. | **Cap. 12; Cap. 13** |
| \(H_f=-\sum_{ij}p_{ij}\ln p_{ij}\) | **Diversidade de fluxos** da rede; quantifica como o fluxo total se distribui entre caminhos. | **Cap. 12 — Network Analyses** |
| \(A=T_{..}\,I\), \(I=\sum_{ij}p_{ij}\ln\left(\dfrac{p_{ij}}{p_{i.}p_{.j}}\right)\) | **Ascendência**: produto entre fluxo total e informação mútua dos fluxos. Mede organização/integração da rede, distinguindo quantidade de fluxo de sua estrutura informacional. | **Cap. 13 — The Ascendency** |
| \(\text{ascendência relativa}=A/C\) | **Ascendência relativa** ou fração de capacidade organizacional realizada; compara redes com magnitudes totais diferentes. | **Cap. 13** |
| \(I=-\log p\) e \(H=-\sum_i p_i\log p_i\) | **Informação de estados, genes e componentes**; eventos raros têm maior conteúdo informacional e a entropia mede a distribuição global. | **Cap. 13 — Information Embodied in Genes** |
| \(Ex_{eco}=RT\sum_i C_i\beta_i\) | Relação entre **eco-exergia e informação biológica**: coeficientes \(\beta_i\) ponderam a informação/complexidade relativa dos componentes. | **Cap. 13** |
| \(\mathcal P_{system}=\Phi(\mathbf X,\mathbf T,\mathbf I,\mathbf H)\) | Formulação abstrata das **propriedades emergentes**: propriedades do sistema não são obtidas por simples soma das propriedades isoladas dos componentes. | **Cap. 14 — Emerging Holistic System Properties** |
| \(\text{emergência}=P(\text{rede})-\sum_iP(\text{componente}_i)\) | Forma operacional de medir uma propriedade emergente como diferença entre o comportamento do sistema integrado e a soma dos comportamentos individuais. | **Cap. 14** |
| \(\text{indicador}=f(Ex_{eco},Ex_{sp},A,H,B,R)\) | **Indicadores de saúde/integridade ecossistêmica** combinando eco-exergia, exergia específica, ascendência, diversidade, capacidade de tamponamento e resistência. | **Cap. 15 — Application in Environmental Management** |
| \(\text{degradação de exergia}=Ex_{reference}-Ex_{observed}\) | **Indicador de degradação**: compara a exergia/organização de um ecossistema perturbado com uma referência ou estado esperado. | **Cap. 15** |
| \(\text{objetivo do modelo}=\max Ex_{eco}\) ou \(\max Ex_{sp}\) | **Função-objetivo/orientador ecológico** para modelos de gestão, restauração e engenharia ecológica. Deve ser usada com restrições físicas, ecológicas e sociais, não como regra isolada. | **Cap. 15; Appendix** |

## Como a obra consolida Odum

A continuidade mais direta está em quatro pontos:

1. **Fluxos e estoques:** o ecossistema continua sendo modelado por balanços diferenciais de matéria, energia e biomassa.
2. **Potência máxima:** a ideia de que a organização seleciona configurações capazes de processar mais potência é retomada no Capítulo 3.
3. **Energia incorporada/emergia:** Jørgensen mantém a avaliação dos custos energéticos indiretos, mas a articula com exergia e informação.
4. **Rede como matemática ecológica:** os diagramas de Odum são aprofundados com matrizes de fluxos, conectância, diversidade de fluxos, ascendência e estabilidade.

A diferença decisiva é que Jørgensen tenta construir uma teoria quantitativa em torno do **estado termodinâmico do ecossistema**. Para isso, combina:

\[
\text{estrutura ecológica}
+\text{fluxos de energia e matéria}
+\text{informação}
+\text{exergia}
+\text{dinâmica temporal}
\longrightarrow
\text{modelo de desenvolvimento e saúde do ecossistema}.
\]

## Cuidados de interpretação

- A **Lei Ecológica da Termodinâmica** de Jørgensen é uma hipótese/princípio de desenvolvimento ecológico, não uma quarta lei universal estabelecida como as leis clássicas.
- **Exergia**, **eco-exergia** e **emergia** não são sinônimos. Exergia é trabalho útil máximo em relação a um ambiente de referência; eco-exergia é uma extensão ecológica baseada em composição/organização; emergia contabiliza energia disponível incorporada historicamente nas entradas.
- A afirmação de aumento de eco-exergia vale como tendência em condições de desenvolvimento e depende do modelo, das fronteiras e do forçamento. Perturbações, sucessão interrompida, poluição e mudança de escala podem inverter a trajetória.
- Algumas expressões da tabela são formas gerais de balanços e índices usados no livro; não devem ser tratadas como transcrições literais de uma única linha tipográfica da edição.

## Referências

[1]: https://www.routledge.com/Introduction-to-Systems-Ecology/Jorgensen/p/book/9780367866099 "CRC Press/Routledge — descrição oficial, edição, objetivos e sumário de *Introduction to Systems Ecology*"

[2]: https://searchit.libraries.wsu.edu/discovery/fulldisplay/alma99900439047001842/01ALLIANCE_WSU:WSU "Washington State University Libraries — registro bibliográfico, 15 capítulos, edição CRC Press de 2012 e sumário"

[3]: https://api.taylorfrancis.com/content/books/mono/download?identifierName=doi&identifierValue=10.1201/b11877&type=googlepdf "Prévia digital CRC/Taylor & Francis — índice detalhado, capítulos, seções e exercícios de *Introduction to Systems Ecology*"

[4]: https://shop.elsevier.com/books/towards-a-thermodynamic-theory-for-ecological-systems/jorgensen/978-0-08-044166-5 "Elsevier — desenvolvimento termodinâmico complementar de Jørgensen e Svirezhev, incluindo exergia, estabilidade, redes e modelos ecológicos"

[5]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7517404/ "Thermodynamics in Ecology — revisão sobre primeira e segunda leis, exergia e aplicações ecológicas"
