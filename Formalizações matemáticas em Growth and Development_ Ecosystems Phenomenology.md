# Formalizações matemáticas em *Growth and Development: Ecosystems Phenomenology*

**Robert E. Ulanowicz — Springer-Verlag, 1986.** A edição original tem 204 páginas e sete capítulos principais. A reedição de 2000, divulgada pelo próprio autor, aparece com 232 páginas e 54 ilustrações.

Este é um dos textos fundamentais da ecologia matemática pós-Odum. Ulanowicz não tenta reduzir o ecossistema a uma soma de populações isoladas. Ele representa o sistema como uma **rede dirigida e ponderada de fluxos de matéria e energia**, e então calcula:

- tamanho/atividade da rede por **throughflow**;
- organização por **informação mútua**;
- desenvolvimento por **ascendência**;
- autonomia por **ciclagem**;
- limites de crescimento pela tensão entre organização e flexibilidade;
- dinâmica macroscópica por estoques, fluxos e redes.

> As equações abaixo seguem a notação de Ulanowicz quando ela é recuperável no texto. Algumas expressões são formas algébricas normalizadas dos balanços e índices descritos no livro. **Ascendência não é sinônimo de eficiência nem de resiliência**: ela mede a combinação de magnitude de fluxo e organização informacional; resiliência pode ser estudada a partir da resposta dinâmica da rede, mas não é reduzida a um único índice de ascendência.

## Lista: equação/conta → o que é descrito/calculado → capítulo

| Equação ou cálculo | O que é descrito/calculado | Capítulo |
|---|---|---|
| \(\dfrac{dX_i}{dt}=D_i+\sum_jT_{ji}-\sum_kT_{ik}-E_i-R_i\) | **Balanço de estoque** do compartimento \(i\): entradas externas \(D_i\), transferências internas, exportações \(E_i\) e dissipação/respiração \(R_i\). | **Cap. 3 — The Object**, especialmente *Standing Stocks and Fluxes*. |
| \(D_i+\sum_jT_{ji}=\sum_kT_{ik}+E_i+R_i\) | **Balanço em estado estacionário**. A soma dos fluxos que entram em cada nó é igual à soma dos fluxos que saem por transferência, exportação e dissipação. | **Cap. 3.2 — Describing Flow Networks**. |
| \(T_i=D_i+\sum_jT_{ji}\) | **Throughput/throughflow de entrada** do compartimento \(i\): atividade total que chega ao nó. | **Cap. 3.2**. |
| \(T_i=\sum_kT_{ik}+E_i+R_i\) | **Throughflow de saída** do compartimento \(i\). Em estado estacionário, coincide com o throughflow de entrada. | **Cap. 3.2**. |
| \(T=\sum_iT_i\) | **Throughflow total do sistema**: medida do tamanho/atividade da rede de fluxos. | **Cap. 3.2; Cap. 6.4 — Simultaneous Growth and Development**. |
| \(T_{ij}\) | Elemento da **matriz de transferência**: quantidade de energia ou matéria que flui do compartimento \(i\) para \(j\). | **Cap. 3.2 — Describing Flow Networks**. |
| \(\mathbf T=[T_{ij}]\), \(\mathbf D\), \(\mathbf E\), \(\mathbf R\) | Representação matricial de uma rede com transferências internas, entradas externas, exportações e respirações. Permite substituir um diagrama complexo por álgebra de matrizes e vetores. | **Cap. 3.2**. |
| \(\text{fluxo direto}=T_{ij}\) | Transferência imediata entre dois nós; é a unidade básica da rede observada. | **Cap. 3.1–3.3**. |
| \(\text{caminho}=i\rightarrow j\rightarrow k\rightarrow\cdots\) | Sequência de transferências; formaliza efeitos indiretos e múltiplas rotas de propagação de matéria/energia. | **Cap. 3.2–3.3**. |
| \(\text{ciclo}=i\rightarrow j\rightarrow\cdots\rightarrow i\) | **Ciclagem interna**: matéria/energia retorna a um compartimento por uma rota fechada. É a base da autonomia funcional da rede. | **Cap. 4 — An Agent**, especialmente *Cycles and Autonomous Behavior*. |
| \(A_{ij}=T_{ij}/T_j\) | **Matriz de intensidades normalizadas**: fração do throughflow de \(j\) que chega a \(i\). Remove a escala absoluta para analisar a topologia do fluxo. | **Cap. 3.3 — Analyzing Flow Networks**. |
| \(N=(I-A)^{-1}=I+A+A^2+A^3+\cdots\) | **Matriz integral de caminhos**: soma efeitos diretos e indiretos de todos os comprimentos de caminho. | **Cap. 3.3; Cap. 6.1 — The Network Perspective**. |
| \(N_{ij}\) | Influência total de \(j\) sobre \(i\), incluindo todos os caminhos diretos e indiretos que conectam os dois compartimentos. | **Cap. 3.3**. |
| \(F_{cycle}=\sum\text{fluxos que participam de ciclos}\) | **Fluxo ciclado total**; estima o quanto a rede se mantém por retroalimentações internas. | **Cap. 4.3 — The Amount of Cycling in Flow Networks**. |
| \(\text{Finn Cycling Index}=F_{cycle}/T\) | Fração do throughflow total que é reciclada; um índice de **autonomia/reciclagem**. | **Cap. 4.3**. |
| \(C_{ij}=\text{número de ciclos que contêm a ligação }i\rightarrow j\) | **Estrutura dos ciclos**: diferencia redes com o mesmo volume de ciclagem, mas com ciclos distribuídos de forma distinta. | **Cap. 4.4 — The Structure of Network Cycles**. |
| \(p_{ij}=T_{ij}/T\) | Probabilidade normalizada de uma transferência; converte magnitudes de fluxo em uma distribuição para aplicação da teoria da informação. | **Cap. 5 — The Calculus**. |
| \(H=-K\sum_i p_i\log p_i\) | **Entropia de Shannon** ou incerteza de uma distribuição; quantifica a variedade de resultados possíveis de um processo de fluxo. | **Cap. 5.1–5.2 — Information Theory and Ecology**. |
| \(H(X)=-K\sum_i p_i\log p_i\) | Incerteza sobre a origem, destino ou estado de um fluxo antes de observar o resultado. | **Cap. 5.2 — The Uncertainty of an Outcome**. |
| \(H(X,Y)=-K\sum_{ij}p_{ij}\log p_{ij}\) | **Entropia conjunta** da origem e do destino de uma transferência na rede. | **Cap. 5.2**. |
| \(I(X;Y)=H(X)+H(Y)-H(X,Y)\) | **Informação mútua** entre origem e destino; mede quanto conhecer um lado reduz a incerteza sobre o outro. | **Cap. 5.3 — Information**. |
| \(I=K\sum_{ij}p_{ij}\log\left(\dfrac{p_{ij}}{p_{i.}p_{.j}}\right)\) | Forma equivalente da informação mútua para a rede de fluxos. Valores altos indicam maior articulação/coordenação entre origem e destino. | **Cap. 5.3**. |
| \(A=T\,I\) | **Ascendência ecológica**: throughflow total, que representa tamanho/atividade, multiplicado pela informação mútua, que representa organização. | **Cap. 6.4–6.5 — Simultaneous Growth and Development; Ascendency Arising from a Dynamic Tension**. |
| \(A=KT\sum_{i,j}p_{ij}\log\left(\dfrac{p_{ij}}{p_{i.}p_{.j}}\right)\) | Forma expandida da ascendência, equivalente à equação central do livro. O fator \(K\) define a unidade da informação; ao usar log natural, mede-se em nats. | **Cap. 6.4**. |
| \(C=TH\) | **Capacidade da rede**: máximo potencial de ascendência para um dado tamanho de fluxo e distribuição de incerteza. | **Cap. 6.5–6.6**. |
| \(\Phi=C-A\) | **Capacidade de desenvolvimento** ou margem de indeterminação: reserva entre a capacidade organizacional total e a ascendência realizada. | **Cap. 6.5–6.8**. |
| \(A/C\) | **Ascendência relativa**: parcela da capacidade potencial já convertida em organização efetiva. | **Cap. 6.5–6.9**. |
| \(\dfrac{dA}{dt}>0\) | Hipótese fenomenológica de **crescimento e desenvolvimento simultâneos**: crescimento aumenta o tamanho da rede; desenvolvimento aumenta sua organização; a ascendência aumenta quando ambos avançam juntos. | **Cap. 6.2–6.5**. |
| \(\dfrac{dT}{dt}>0\) | **Crescimento** em sentido macroscópico: aumento do throughflow total ou escala da rede, sem afirmar necessariamente aumento da organização. | **Cap. 6.2 — Growth**. |
| \(\dfrac{dI}{dt}>0\) | **Desenvolvimento** em sentido estrutural: aumento da informação mútua/organização relativa do fluxo, sem depender apenas do aumento de tamanho. | **Cap. 6.3 — Development**. |
| \(dA=T\,dI+I\,dT\) | Decomposição da mudança de ascendência em contribuição de **desenvolvimento** \(T\,dI\) e contribuição de **crescimento** \(I\,dT\). | **Cap. 6.4**. |
| \(\dfrac{dA}{dt}=T\dfrac{dI}{dt}+I\dfrac{dT}{dt}\) | Forma temporal da decomposição anterior; permite verificar se a alteração da ascendência vem de maior fluxo, maior organização ou ambos. | **Cap. 6.4–6.5**. |
| \(A\leq C\) | Restrição informacional: a ascendência não pode ultrapassar a capacidade da rede para a distribuição de fluxos considerada. | **Cap. 6.6 — Generic Limits to Growth and Development**. |
| \(\Phi=C-A\geq0\) | A rede precisa manter uma parcela de **flexibilidade/indeterminação**; organização total, sem reserva, seria incompatível com adaptação a mudanças. | **Cap. 6.6–6.8**. |
| \(\dfrac{dA}{dt}=0\) ou \(A\rightarrow C\) | Condição de limite do desenvolvimento: a rede pode ficar presa em alta organização com baixa margem de reorganização. | **Cap. 6.6; Cap. 6.8**. |
| \(P=J\,E\) | **Potência** como fluxo vezes potencial/qualidade; faz a ponte com a tradição energética de Odum. | **Cap. 2.3–2.4; Cap. 6.10 — Principle of Maximal Work**. |
| \(\dfrac{dW}{dt}\) máximo ou \(W\) máximo | **Princípio do trabalho máximo**: em uma formulação fenomenológica, sistemas tendem a configurações que aumentam o trabalho útil/processamento total, sujeito a restrições e à estrutura da rede. | **Cap. 6.9–6.11**. |
| \(\dot S=\sum_rJ_rX_r\) | **Produção de entropia** como soma de fluxos e forças conjugadas em termodinâmica fora do equilíbrio; usada como ponto de comparação para a abordagem baseada em redes. | **Cap. 2.4 — Nonequilibrium Thermodynamics and Proto-Communities**. |
| \(\dot S\geq0\) | Segunda lei em sistemas dissipativos; ecossistemas mantêm organização local ao exportar entropia e degradar parte da energia disponível. | **Cap. 2.3–2.5**. |
| \(\dfrac{dX}{dt}=f(X,T_{ij},D,E,R)\) | **Modelo fenomenológico de dinâmica de estoques e fluxos**; descreve como a rede muda sem exigir a redução completa a mecanismos microscópicos. | **Cap. 3.4 — Standing Stocks and Fluxes; Cap. 6.1**. |
| \(\dot{\mathbf x}=\mathbf f(\mathbf x,\mathbf u,t)\) | Forma geral de **sistema dinâmico ecológico** com estados, entradas e fluxos internos. | **Cap. 6.2–6.4**. |
| \(\lambda_i=\text{autovalores}\left(\dfrac{\partial\mathbf f}{\partial\mathbf x}\right)\) | Critério local de crescimento, decaimento e estabilidade da rede em torno de um estado. O livro enfatiza a organização dos fluxos mais do que um único índice de estabilidade linear. | **Cap. 6.6–6.8**. |
| \(\text{resposta}=\Delta A/\Delta u\), \(\Delta T/\Delta u\), \(\Delta\Phi/\Delta u\) | **Resposta da organização da rede** a uma mudança de forçante. É uma forma operacional de estudar resiliência, mas não uma definição exclusiva do livro. | **Cap. 6.7–6.8; extensões do Cap. 7**. |
| \(\text{robustez}\sim\Phi=C-A\) | Interpretação qualitativa/quantitativa da **reserva de flexibilidade**: maior capacidade de desenvolvimento pode representar maior espaço de reorganização, mas não garante automaticamente resistência a qualquer distúrbio. | **Cap. 6.6–6.8**. |
| \(\text{desenvolvimento}=\text{crescimento de }T+\text{crescimento de }I\) | Síntese da fenomenologia: desenvolvimento não é apenas biomassa; é aumento conjunto de atividade e organização dos fluxos. | **Cap. 6.2–6.5**. |
| \(\text{eficiência de fluxo}=T_{useful}/T_{input}\) | Razão de aproveitamento de entrada em fluxos úteis. Ulanowicz alerta que eficiência isolada não captura a organização, a ciclagem e os efeitos indiretos da rede. | **Cap. 3; Cap. 4; Cap. 6**. |
| \(\text{efeito indireto}_{ij}=N_{ij}-A_{ij}\) | Diferença entre influência integral e ligação direta; quantifica o papel dos caminhos intermediários. | **Cap. 3.3; Cap. 6.1**. |
| \(\text{autonomia}=F_{cycle}/T\) | Medida de quanto a rede depende de **ciclos internos** em vez de entradas externas diretas. | **Cap. 4.1–4.3**. |
| \(\text{ciclagem}=\sum_{m\geq1}\text{fluxo em ciclos de ordem }m\) | Soma das contribuições de ciclos curtos e longos; distingue reciclagem local de circulação por trajetórias mais extensas. | **Cap. 4.3–4.4**. |
| \(\text{número de nós}=n,\quad\text{fluxos internos}\leq n^2\) | Contagem estrutural para dimensionar a matriz de transferências e a complexidade combinatória da rede. | **Cap. 3.2**. |
| \(\text{fluxo de uma rede espacial}=\mathbf L\mathbf x\) | Transformação de um contínuo espacial em uma rede por discretização em células/nós; cada célula troca matéria e energia com vizinhas. | **Cap. 3.2 — Flow Networks and Spatial Systems**. |
| \(\text{ascendência econômica}=T_{money}I_{money}\) | Aplicação da mesma formalização a fluxos monetários/setoriais; mostra que a fenomenologia de redes não se restringe a ecossistemas biológicos. | **Cap. 3.2 — exemplo da economia polonesa; Cap. 7**. |

## Como Ulanowicz transforma informação em ascendência

A derivação central pode ser organizada em cinco passos:

1. **Representar a rede:** registrar \(T_{ij}\), entradas \(D_i\), exportações \(E_i\) e dissipações \(R_i\).
2. **Fechar os balanços:** verificar, para cada nó,
   \[
   D_i+\sum_jT_{ji}=\sum_kT_{ik}+E_i+R_i.
   \]
3. **Calcular o throughflow:**
   \[
   T_i=D_i+\sum_jT_{ji},\qquad T=\sum_iT_i.
   \]
4. **Normalizar os fluxos:** converter magnitudes em probabilidades \(p_{ij}\) e calcular a informação mútua entre origem e destino.
5. **Escalar organização por tamanho:**
   \[
   A=T\,I.
   \]

O resultado não é simplesmente “eficiência”. A ascendência aumenta quando a rede tem simultaneamente **mais fluxo total** e **maior coordenação informacional**. Uma rede pode ser muito eficiente em um fluxo direto e ainda ter baixa ascendência se for pequena, pouco conectada ou sem organização de caminhos.

## Relação entre crescimento, desenvolvimento e resiliência

A decomposição

\[
\frac{dA}{dt}=T\frac{dI}{dt}+I\frac{dT}{dt}
\]

separa dois processos:

- \(I\,dT/dt\): aumento de **tamanho/atividade** da rede;
- \(T\,dI/dt\): aumento de **organização relativa**.

A margem

\[
\Phi=C-A
\]

representa a capacidade potencial não realizada. Ela pode ser interpretada como reserva para desenvolvimento e reorganização, mas não deve ser chamada automaticamente de “resiliência”. Para estudar resiliência, é necessário observar a resposta temporal a um distúrbio, por exemplo:

\[
\tau_{retorno},\quad \Delta A,\quad \Delta T,\quad \Delta\Phi,
\]

antes, durante e depois da perturbação.

## Relação com Howard T. Odum

Ulanowicz continua a tradição de Odum em três sentidos:

- trata energia e matéria como **fluxos mensuráveis**;
- usa redes para representar **transformação, dissipação, armazenamento e retroalimentação**;
- considera o desenvolvimento como aumento da capacidade do sistema de **processar trabalho útil**.

A inovação própria é a formalização informacional:

\[
\text{fluxo total}\times\text{informação mútua}
\longrightarrow
\text{ascendência}.
\]

Assim, a rede deixa de ser apenas um diagrama energético e passa a ser também um objeto de cálculo estatístico, matricial e fenomenológico.

## Observações de precisão

- O livro é de **1986**, não de 2012; 2012 é a data do e-book/registro Springer de uma reedição da obra original.
- A **ascendência** foi introduzida e desenvolvida neste livro, mas a terminologia e os métodos foram refinados em trabalhos posteriores de Ulanowicz e colaboradores.
- A informação mútua é uma medida de organização relacional, não uma medida completa de causalidade.
- A rede precisa estar em estado estacionário ou ser adequadamente balanceada para que as formas clássicas de throughflow e ascendência sejam aplicadas diretamente.
- Os dados de fluxo devem respeitar as fronteiras do sistema. Alterar a escala ou agregar nós pode alterar conectividade, entropia, ascendência e capacidade.

## Referências

[1]: https://link.springer.com/book/10.1007/978-1-4612-4916-0 "Springer — edição original de 1986, capítulos, páginas, DOI e apresentação da ascendência"

[2]: https://link.springer.com/content/pdf/10.1007/978-1-4612-4916-0.pdf "Springer — PDF/registro da obra e metadados do livro"

[3]: https://people.clas.ufl.edu/ulan/publications/ecosystems/gand/ "Robert E. Ulanowicz — descrição do autor, reedição de 2000 e caracterização do método"

[4]: https://dokumen.pub/growth-and-development-ecosystems-phenomenology-1.html "Texto público/OCR da edição de 1986 — sumário, exemplos de redes, balanços e equação de ascendência"

[5]: https://people.clas.ufl.edu/ulan/publications/networks/ "Robert E. Ulanowicz — publicações sobre redes ecológicas e análise informacional"
