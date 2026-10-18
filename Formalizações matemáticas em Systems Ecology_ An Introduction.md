# Formalizações matemáticas em *Systems Ecology: An Introduction*

**Howard T. Odum, Wiley, 1983, 644 p.** O livro não transforma toda a ecologia em uma única teoria diferencial. Ele combina linguagem de circuitos de energia, cinética, termodinâmica, cibernética, teoria da informação, álgebra matricial e simulação. As expressões abaixo são **transcrições normalizadas/reconstruções da forma matemática dos modelos**: a notação pode variar entre figuras, exemplos e edições.

> Importante: “circuito analógico” em Odum não é apenas uma metáfora. O diagrama de energia especifica relações de fluxo, armazenamento, amplificação, retroalimentação e dissipação que podem ser convertidas em equações diferenciais e implementadas em computador analógico ou digital.

## Lista de formalizações

| Equação ou conta | O que é descrito/calculado | Capítulo/seção do livro |
|---|---|---|
| \(\dfrac{dX}{dt}=\sum J_{in}-\sum J_{out}\) | **Balanço de armazenamento**: a variação de biomassa, nutriente, água, energia ou dinheiro em um compartimento é entrada menos saída. É a regra matemática básica por trás de cada “tanque” do circuito de energia. | **Introduction to Energy Systems**; depois reaparece em **Energy Systems Modeling** e nos modelos de ecossistemas. |
| \(J=kX\) | **Fluxo proporcional ao estoque**. Uma reserva maior gera maior vazão, como respiração, decomposição, drenagem ou retirada de um reservatório. A constante \(k\) tem dimensão de tempo\(^{-1}\). | **Introduction to Energy Systems / Kinetic Equations**. |
| \(J=kX_1X_2\) | **Interação de dois componentes**: encontro consumidor–recurso, reação química, transferência entre compartimentos ou controle por dois fatores. | **Kinetics**; **Intersections**. |
| \(J=\dfrac{V_{max}X}{K_m+X}\) | **Saturação cinética** do tipo Michaelis–Menten: o fluxo cresce com o recurso, mas tende a um máximo quando a capacidade de processamento do consumidor ou transformador é atingida. | **Kinetics / Production and Consumption**. |
| \(\dfrac{dX}{dt}=rX\) e \(X(t)=X_0e^{rt}\) | **Crescimento exponencial** de uma população ou estoque sob realimentação proporcional, sem limitação externa explícita. | **Autocatalytic Modules / Growth Models**. |
| \(\dfrac{dX}{dt}=rX\left(1-\dfrac{X}{K}\right)\) | **Crescimento limitado**: a retroalimentação positiva é reduzida pela competição, pela capacidade de suporte ou por um recurso finito. | **Autocatalytic Modules; Population and Ecosystem Models**. |
| \(\dfrac{dN}{dt}=rN-aNP\), \(\dfrac{dP}{dt}=baNP-mP\) | **Modelo predador–presa/consumidor–recurso**: produção da presa, consumo proporcional ao encontro, conversão em predador e mortalidade do predador. | **Intersections; Production and Consumption; Ecosystem Models**. |
| \(\dfrac{dX_i}{dt}=b_i+\sum_j a_{ij}X_j-\sum_j c_{ij}X_i\) | **Modelo de compartimentos** para vários estoques conectados. Cada linha representa o balanço de um compartimento; os coeficientes codificam transferências entre caixas. | **Energy Systems Modeling; Webs and Networks**. |
| \(\dot{\mathbf X}=A\mathbf X+\mathbf b\), \(\mathbf X^*=-A^{-1}\mathbf b\) | **Solução matricial do estado estacionário** de uma rede linear: calcula os estoques esperados quando os fluxos de entrada e saída se equilibram. | **Matrix Methods / Systems Modeling**. |
| \(\mathbf x=A\mathbf x+\mathbf y\ \Rightarrow\ \mathbf x=(I-A)^{-1}\mathbf y\) | **Cálculo de efeitos diretos e indiretos** em uma rede de fluxos ou tabela de entradas e saídas. A matriz inversa soma os caminhos de retroalimentação e de produção intermediária. | **Webs, Input–Output Tables and Energy Analysis**. |
| \(\sum J_{in}=\sum J_{out}\) em estado estacionário | **Conservação de fluxo**: em um circuito sem acúmulo, a soma das entradas equivale à soma das saídas. Para matéria, a conta é feita por massa; para energia, por energia disponível ou potência. | **Energy Systems Language; Series, Parallel Elements and Webs**. |
| \(P=J\,E\) | **Potência útil do sistema**: fluxo \(J\) multiplicado pelo potencial/qualidade energética \(E\). Permite comparar não apenas quantidade de energia, mas a capacidade de produzir trabalho. | **Energetics; Energy Quality; Maximum Power**. |
| \(\eta=\dfrac{P_{out}}{P_{in}}\) | **Eficiência de transformação**: fração da potência de entrada convertida na saída considerada útil. Odum adverte que eficiência isolada não é o mesmo que potência máxima. | **Energy Transformations; Maximum Power and Efficiency**. |
| \(P(x)=J(x)E(x)\), \(\dfrac{dP}{dx}=0\) | **Princípio da potência máxima**: entre configurações possíveis, a seleção sistêmica favorece a que maximiza potência útil, não necessariamente a de maior eficiência percentual. A condição de máximo é obtida derivando a potência em relação ao parâmetro de controle. | **Maximum Power; Self-Organization and Selection**. |
| \(\Delta E=E_{in}-E_{out}\) | **Primeira lei aplicada ao sistema**: contabiliza a energia que entra, sai, é armazenada, transformada ou dissipada. | **Energy Laws / Thermodynamics**. |
| \(dS\geq 0\) para o sistema isolado; \(\Delta S=\sum Q/T\) em transformações reversíveis | **Segunda lei**: a degradação energética e a produção de entropia limitam as transformações; a organização ecológica não elimina a dissipação, mas a acopla a fluxos de energia de alta qualidade. | **Thermodynamics; Energy Quality and Hierarchy**. |
| \(E_{available}=E_{input}-E_{degraded}\) | **Energia disponível/qualidade energética**: separa a energia total da parcela capaz de realizar trabalho; fundamenta a hierarquia entre luz solar, biomassa, combustível, eletricidade e serviços. | **Energy Quality; Energy Hierarchy**. |
| \(E_m=\sum_i J_i\,\tau_i\) | **Energia incorporada (embodied energy)**: soma dos fluxos de energia necessários, direta e indiretamente, para produzir um bem ou serviço. \(\tau_i\) é a razão de transformação/qualidade associada ao fluxo. | **Embodied Energy; Energy Analysis**. |
| \(\tau=E_m/E\) | **Transformidade/razão de transformação**: quantidade de energia de uma qualidade inferior necessária para gerar uma unidade do produto energético avaliado. | **Energy Quality; Embodied Energy**. |
| \(\text{Emergia do produto}=\sum(\text{fluxo de entrada}\times\text{transformidade})\) | **Avaliação em uma base energética comum** de produtos, ecossistemas, economias e serviços humanos. A formulação posterior de emergia já aparece no programa de análise energética de Odum, embora a terminologia e a notação tenham sido refinadas depois. | **Energy Analysis; Ecological Economics**. |
| \(H=-\sum_i p_i\log p_i\) | **Diversidade/informação**: mede a distribuição de probabilidades entre espécies, estados ou componentes; relaciona diversidade a informação e organização. | **Information, Complexity and Diversity**. |
| \(I=-\log p\) | **Informação de um evento**: um evento raro contém mais informação. No circuito, informação pode funcionar como controle de grandes fluxos de energia com pequena quantidade de energia controladora. | **Information and Cybernetics**. |
| \(\dfrac{dX}{dt}=D\nabla^2X+rX\) | **Difusão espacial combinada com crescimento**: representa dispersão, transporte local e produção/remoção em populações ou substâncias. | **Spatial Distribution; Landscape/Ecosystem Models**. |
| \(\dfrac{dX}{dt}=D\nabla^2X+f(X)-g(X)\) | **Modelo reação–transporte**: separa movimento espacial de processos internos, como produção, respiração, decomposição e consumo. | **Spatial Distribution; Global Biogeochemistry**. |
| \(\mathbf y(t+\Delta t)=\mathbf y(t)+\Delta t\,\mathbf f[\mathbf y(t),t]\) | **Integração numérica por passos de tempo**: procedimento de simulação digital para atualizar estoques a partir dos fluxos calculados em cada intervalo. | **Digital Simulation; Modeling and Simulation**. |
| \(\dfrac{dX}{dt}=u(t)-kX\) implementada por \(X(t+\Delta t)=X(t)+\Delta t[u(t)-kX(t)]\) | **Analogia computadorizada do tanque**: o integrador recebe o fluxo líquido e produz o valor atualizado do estoque. Somadores, multiplicadores, integradores e funções não lineares compõem o computador analógico. | **Analog Computer Modeling; Simulation**. |
| \(F(s)=\mathcal L\{f(t)\}\) e funções de transferência de malhas | **Controle e retroalimentação**: transforma relações dinâmicas em relações entre entrada e saída; permite avaliar estabilidade, atraso, amplificação e oscilação. | **Cybernetics; Feedback and Control**. |
| \(x_{t+1}=F(x_t)\) e análise de equilíbrio \(F(x^*)=x^*\) | **Modelos discretos** de populações, colheitas, estoques ou pulsos sazonais; calculam sucessões temporais e estabilidade de pontos fixos. | **Pulsing, Periodicity and Simulation**. |
| \(x(t)=\bar x+A\sin(\omega t+\phi)\) | **Oscilação/pulsação** de fluxos e estoques; a amplitude, a frequência e a fase descrevem resposta a ciclos ambientais ou a pulsos de controle. | **Pulsing and Oscillatory Systems; Frequency**. |
| \(\hat X(\omega)=\int_{-\infty}^{\infty}X(t)e^{-i\omega t}\,dt\) | **Decomposição espectral**: separa uma série temporal em frequências para estudar ciclos, ritmos e pulsos de ecossistemas. | **Frequency and Spectra**. |
| \(\text{produção líquida}=\text{produção bruta}-\text{respiração}\) | **Balanço de produção ecológica**: calcula biomassa ou energia acumulada depois do custo metabólico do produtor/consumidor. | **Production, Consumption and Ecosystems**. |
| \(\text{balanço de nutriente}=\text{entradas atmosféricas/geológicas}+\text{reciclagem}-\text{exportação}-\text{imobilização}\) | **Ciclos biogeoquímicos**: fecha os fluxos de matéria entre compartimentos bióticos, abióticos, sedimentos e atmosfera. | **Nutrient Cycles; Global Biogeochemistry**. |
| \(\text{taxa de reciclagem}=J_{reciclado}/J_{total}\) | **Intensidade de reciclagem** dentro do ecossistema; compara o reaproveitamento interno com a exportação ou perda do elemento. | **Ecosystem Networks and Nutrient Cycling**. |
| \(\text{valor energético}=\sum_i E_i\tau_i\) | **Valoração de bens, serviços e sistemas humanos por energia incorporada/qualidade**, em contraste com uma avaliação baseada apenas em preço monetário. | **Energy Economics; Human and Economic Systems**. |

## Como ler “tabelas complexas” no livro

Odum não trata uma tabela como uma coleção arbitrária de números. Cada linha/coluna corresponde a um **estoque, fluxo, transformador ou ligação**. Uma tabela de entradas e saídas pode ser convertida em uma matriz \(A\); a soma por linha fecha o balanço de cada compartimento; a matriz inversa contabiliza os efeitos indiretos; e os coeficientes podem ser convertidos em fluxos no diagrama de energia. Em forma compacta:

\[
\text{fluxo total}=\text{fluxo direto}+A\,\text{fluxo direto}+A^2\,\text{fluxo direto}+\cdots=(I-A)^{-1}\text{fluxo direto}.
\]

Esse procedimento é a ponte entre **tabela complexa**, **circuito analógico** e **modelo diferencial**. O circuito mostra a arquitetura causal; as equações definem a dinâmica; a tabela registra parâmetros e fluxos; e a simulação calcula a trajetória temporal.

## Observação bibliográfica sobre os capítulos

As fontes públicas confirmam o livro, a edição de 1983, o volume de 644 páginas e seus objetivos: ensinar teoria de sistemas, usar a linguagem energética para comparar natureza e sociedade, unificar cinética, dinâmica, energética, ambiente e economia, e introduzir análise energética e simulação. O índice público do Google Books mostra, entre outros blocos, **Introduction to Energy Systems**, **Design Elements** e **Intersections**. A edição revisada de 1994, intitulada *Ecological and General Systems*, reorganiza/expande a apresentação em quatro partes: energética, elementos de desenho, energia incorporada/qualidade e aplicações a produção, consumo, ecossistemas, sucessão, economia e biogeoquímica. Por isso, quando a fonte pública não expõe o título exato do capítulo de 1983, indiquei a **seção temática** em vez de inventar um número de capítulo.

## Referências

[1]: https://books.google.com/books?id=IoWKMch4-fUC "Howard T. Odum, *Systems Ecology: An Introduction*, Wiley, 1983 — registro, descrição, índice parcial e termos do livro"

[2]: https://www.osti.gov/biblio/5545893 "U.S. Department of Energy OSTI — resumo bibliográfico e objetivos de *Systems Ecology: An Introduction*"

[3]: https://archive.org/details/systemsecologyin0000odum "Internet Archive — registro bibliográfico da edição de 1983, 644 páginas e assuntos"

[4]: https://www.bibliovault.org/BV.book.epl?ISBN=9780870813207 "University Press of Colorado/BiblioVault — descrição da edição revisada de 1994 e sua organização temática"

[5]: https://www-users.york.ac.uk/~ss44/books/pages/o/HowardTOdum.htm "Resumo crítico de *Ecological and General Systems* e da continuidade com *Systems Ecology*"
