# Formalizações matemáticas em *Thermodynamics and Ecological Modelling*

**Sven E. Jørgensen — CRC Press/Lewis Publishers, 2000, 384 páginas.** A obra faz parte da série *Environmental & Ecological (Math) Modeling* e aplica a termodinâmica à descrição quantitativa de ecossistemas, incluindo energia, matéria, entropia, entalpia, exergia, organização e modelagem de sistemas abertos. [1]

O livro é especialmente útil para transformar conceitos como **organização**, **degradação ambiental**, **estado ecológico** e **saúde do ecossistema** em variáveis calculáveis. Entretanto, a própria literatura termodinâmica ecológica ressalta que entropia e exergia ecológicas não são lidas diretamente por um instrumento: são **calculadas** a partir de fluxos, concentrações, biomassa, temperaturas, composição e um estado de referência. [2]

> **Precisão conceitual:** entalpia, entropia, energia livre e exergia não são sinônimos. Entalpia é uma função de estado ligada ao conteúdo energético sob pressão; entropia mede dispersão/irreversibilidade; energia livre mede capacidade termodinâmica de realizar trabalho sob restrições; exergia é o trabalho útil máximo em relação a um ambiente de referência.

> **Sobre capítulos:** o registro público do livro confirma a obra, a data, a extensão e a proposta, mas não disponibiliza integralmente um sumário numerado. Por isso, o mapeamento abaixo usa **seções temáticas** — fundamentos, sistemas abertos, entropia, entalpia, exergia, balanços e modelagem — em vez de inventar números de capítulos não verificáveis.

## 1. Estado termodinâmico do ecossistema

Uma descrição mínima de um ecossistema aberto pode ser escrita como:

\[
\mathbf z=(U,S,H,G,\mathbf n,T,p,V,\mathbf J)
\]

### O que é cada componente

- **\(U\): energia interna.** Energia microscópica total armazenada em ligações químicas, movimento térmico e interações internas.
- **\(S\): entropia.** Variável de estado associada à distribuição de energia e matéria e à irreversibilidade.
- **\(H\): entalpia.** Combinação \(H=U+pV\), conveniente para processos em pressão aproximadamente constante.
- **\(G\): energia livre de Gibbs.** Potencial útil em temperatura e pressão constantes.
- **\(\mathbf n=(n_1,n_2,\ldots,n_k)\):** quantidades dos componentes químicos/biológicos.
- **\(T\): temperatura absoluta, em kelvin.**
- **\(p\): pressão.**
- **\(V\): volume ou extensão espacial do sistema.**
- **\(\mathbf J\): vetor de fluxos de matéria, energia ou reações.**

**Seção temática:** fundamentos de termodinâmica e descrição de ecossistemas.

## 2. Primeira lei e entalpia

| Equação/conta | O que calcula | Significado de cada componente |
|---|---|---|
| \(dU=\delta Q-\delta W+\sum_i\mu_i\,dn_i\) | Balanço diferencial de energia interna para um sistema que também troca matéria. | \(dU\): mudança de energia interna; \(\delta Q\): calor recebido; \(\delta W\): trabalho realizado pelo sistema; \(\mu_i\): potencial químico do componente \(i\); \(dn_i\): mudança na quantidade de \(i\). |
| \(H=U+pV\) | **Entalpia** do sistema. | \(H\): conteúdo energético útil em processos a pressão constante; \(U\): energia interna; \(pV\): trabalho de expansão associado à pressão e ao volume. |
| \(dH=dU+p\,dV+V\,dp\) | Mudança de entalpia. | \(p\,dV\): trabalho de expansão; \(V\,dp\): efeito de mudança de pressão; em pressão constante, \(dp=0\). |
| \(dH=\delta Q_p+\sum_i\mu_i\,dn_i\) | Calor trocado em pressão constante, acrescido do transporte químico. | \(\delta Q_p\): calor recebido a pressão constante; o somatório contabiliza a entrada/saída de matéria com potencial químico. |
| \(\Delta H=H_{final}-H_{initial}\) | Variação de entalpia de uma transformação. | \(\Delta H<0\): processo exotérmico; \(\Delta H>0\): processo endotérmico, considerando a convenção usual. |
| \(\Delta H_{ecosystem}=\sum_r\nu_r\Delta H_r\) | Entalpia resultante de reações/transformações ecológicas. | \(\nu_r\): coeficiente estequiométrico da reação \(r\); \(\Delta H_r\): entalpia da reação; a soma inclui fotossíntese, respiração, decomposição e reações químicas. |
| \(H_{specific}=H/M\) | Entalpia específica. | \(M\): massa do sistema; permite comparar sistemas de tamanhos diferentes. |

### Aplicação ecológica

Em uma camada vegetal, por exemplo, a energia solar absorvida é repartida em armazenamento químico, calor sensível, evapotranspiração e variação de entalpia do sistema. A entalpia sozinha não expressa a qualidade da energia: duas entradas com a mesma quantidade de joules podem possuir capacidades diferentes de realizar trabalho.

**Seção temática:** primeira lei, energia interna, entalpia e balanço energético.

## 3. Entropia e balanço de sistemas abertos

A forma fundamental de um balanço de entropia é:

\[
\frac{dS}{dt}=\frac{d_iS}{dt}+\frac{d_eS}{dt}.
\]

### Elementos da conta

- **\(S\):** entropia total contida no sistema.
- **\(dS/dt\):** alteração total de entropia.
- **\(d_iS/dt\):** entropia produzida internamente por processos irreversíveis. Deve satisfazer \(d_iS/dt\geq0\).
- **\(d_eS/dt\):** entropia trocada pela fronteira. Pode ser negativa quando o sistema exporta entropia para o ambiente.

Em estado estacionário:

\[
\frac{dS}{dt}=0
\quad\Longrightarrow\quad
\frac{d_eS}{dt}=-\frac{d_iS}{dt}.
\]

Isso não significa que não haja produção de entropia. Significa que a produção interna é compensada pela exportação líquida.

A forma local da produção é:

\[
\sigma=\frac{d_iS}{dtV}=\sum_kJ_kX_k\geq0.
\]

### Elementos da produção local

- **\(\sigma\):** produção de entropia por unidade de volume e tempo.
- **\(V\):** volume do sistema.
- **\(J_k\):** fluxo termodinâmico, como fluxo de calor, matéria ou reação química.
- **\(X_k\):** força termodinâmica conjugada, como gradiente de temperatura, potencial químico ou pressão.
- **\(k\):** índice dos processos irreversíveis.

**Seção temática:** segunda lei, sistemas abertos e termodinâmica fora do equilíbrio.

## 4. Entropia de calor, matéria e reações

Para um fluxo de calor reversível idealizado:

\[
dS=\frac{\delta Q_{rev}}{T}.
\]

### Componentes

- **\(dS\):** mudança de entropia.
- **\(\delta Q_{rev}\):** calor trocado em um caminho reversível equivalente.
- **\(T\):** temperatura absoluta.

Para um sistema ecológico real, os processos são irreversíveis. Assim, uma representação útil é:

\[
\Delta S=\int\frac{\delta Q}{T}+S_{gen}+S_{matter},
\]

onde:

- **\(\int\delta Q/T\):** contribuição do calor trocado;
- **\(S_{gen}\):** entropia gerada internamente;
- **\(S_{matter}\):** entropia carregada pela entrada e saída de matéria.

Para uma reação química:

\[
\Delta_rS=-\left(\frac{\partial\Delta_rG}{\partial T}\right)_p.
\]

- **\(\Delta_rS\):** entropia da reação;
- **\(\Delta_rG\):** energia livre da reação;
- o subscrito **\(p\)** indica derivada a pressão constante.

A expressão mostra que a variação da energia livre com a temperatura informa a entropia da transformação.

## 5. Probabilidade e entropia informacional

Para uma distribuição de estados ecológicos:

\[
S_{Shannon}=-k_B\sum_i p_i\ln p_i.
\]

### Elementos

- **\(S_{Shannon}\):** entropia informacional da distribuição.
- **\(k_B\):** constante de Boltzmann; em ecologia, muitas aplicações usam uma constante de escala diferente ou tomam \(k_B=1\).
- **\(p_i\):** probabilidade ou proporção do estado/componente \(i\).
- **\(\ln\):** logaritmo natural.
- **\(i\):** espécies, classes, moléculas, compartimentos ou estados possíveis.

A forma ecológica sem dimensão é:

\[
H'=-\sum_i p_i\ln p_i.
\]

Ela pode medir diversidade de espécies, distribuição de fluxos ou incerteza composicional. Não deve ser automaticamente identificada com a entropia termodinâmica em joules por kelvin: a estrutura matemática é semelhante, mas a interpretação física e as unidades podem ser diferentes.

**Seção temática:** entropia, informação e descrição quantitativa da organização.

## 6. Energia livre de Gibbs e afinidade

| Equação/conta | O que calcula | Significado de cada componente |
|---|---|---|
| \(G=H-TS\) | Energia livre de Gibbs. | \(G\): capacidade de realizar trabalho não expansivo a \(T,p\) constantes; \(H\): entalpia; \(T\): temperatura; \(S\): entropia. |
| \(dG=-S\,dT+V\,dp+\sum_i\mu_i\,dn_i\) | Diferencial da energia livre. | Termos térmico, mecânico e químico; \(\mu_i\,dn_i\) representa entrada/saída de matéria. |
| \(\Delta G=\Delta H-T\Delta S\) | Critério simplificado para uma transformação a temperatura constante. | \(\Delta H\): variação de entalpia; \(T\Delta S\): custo entrópico; \(\Delta G<0\): transformação favorável nas condições consideradas. |
| \(\mathcal A=-\Delta G\) | Afinidade ou força motriz química. | \(\mathcal A>0\): direção favorecida; \(\mathcal A=0\): equilíbrio; \(\mathcal A<0\): direção desfavorecida sem acoplamento. |
| \(\mu_i=\mu_i^\circ+RT\ln a_i\) | Potencial químico de um componente. | \(\mu_i^\circ\): referência; \(R\): constante dos gases; \(a_i\): atividade; \(T\): temperatura. |

Em um ecossistema, reações de síntese, respiração, mineralização e decomposição podem ser comparadas pela variação de \(G\). A existência de uma reação favorável não informa, sozinha, a velocidade: a cinética e as limitações ecológicas continuam necessárias.

## 7. Exergia e anergia

A relação entre energia total e trabalho útil é:

\[
E=Ex+An.
\]

### Componentes

- **\(E\):** energia total.
- **\(Ex\):** exergia, máximo trabalho útil possível quando o sistema alcança o ambiente de referência.
- **\(An\):** anergia, parcela que não pode ser convertida em trabalho útil nas condições definidas.

Uma expressão termodinâmica comum para a exergia física é:

\[
Ex=(H-H_0)-T_0(S-S_0).
\]

- **\(H,H_0\):** entalpia atual e entalpia no estado de referência;
- **\(S,S_0\):** entropia atual e entropia de referência;
- **\(T_0\):** temperatura do ambiente de referência.

Para componentes químicos:

\[
Ex_{chem}=\sum_i n_i(\mu_i-\mu_{i,0}).
\]

- **\(n_i\):** quantidade do componente \(i\);
- **\(\mu_i\):** potencial químico atual;
- **\(\mu_{i,0}\):** potencial químico no ambiente de referência.

Uma forma ecológica agregada é:

\[
Ex_{eco}=\sum_i\beta_iC_i.
\]

- **\(C_i\):** biomassa, concentração ou estoque do componente \(i\);
- **\(\beta_i\):** peso de qualidade/complexidade associado a \(i\);
- **\(Ex_{eco}\):** eco-exergia total calculada para o sistema.

Exergia específica:

\[
Ex_{sp}=\frac{Ex_{eco}}{B},
\]

onde **\(B\)** é a biomassa ou massa total usada como denominador.

A destruição irreversível de exergia é relacionada à produção de entropia por:

\[
Ex_{dest}=T_0S_{gen}.
\]

**Seção temática:** exergia em ecologia, qualidade de energia e indicadores de estado.

## 8. Balanço energético do ecossistema

Uma conta operacional é:

\[
\frac{dE_{eco}}{dt}=E_{in}-E_{out}+E_{stored}-E_{diss}.
\]

### Componentes

- **\(E_{eco}\):** energia contabilizada dentro da fronteira do ecossistema.
- **\(E_{in}\):** energia que entra, como radiação solar, matéria orgânica importada ou combustível.
- **\(E_{out}\):** energia que sai em exportações, calor ou matéria.
- **\(E_{stored}\):** variação armazenada em biomassa, solo, sedimento ou água.
- **\(E_{diss}\):** energia dissipada como calor e não disponível para trabalho ecológico posterior.

Para uma superfície vegetada:

\[
R_n=H+LE+G+\Delta S.
\]

- **\(R_n\):** radiação líquida;
- **\(H\):** calor sensível para o ar;
- **\(LE\):** calor latente associado à evapotranspiração;
- **\(G\):** fluxo de calor no solo;
- **\(\Delta S\):** variação de armazenamento térmico.

## 9. Balanço de entropia de um ecossistema

Para um ciclo anual ou intervalo \([t_0,t_1]\):

\[
S(t_1)-S(t_0)=\int_{t_0}^{t_1}\sigma(t)\,dt+S_e.
\]

### Componentes

- **\(S(t_1)-S(t_0)\):** mudança líquida da entropia armazenada.
- **\(\sigma(t)\):** taxa instantânea de produção interna.
- **\(\int\sigma dt\):** entropia produzida no período.
- **\(S_e\):** entropia transferida pela fronteira.
- **\(t_0,t_1\):** início e final do intervalo.

Para um ecossistema em estado estacionário anual:

\[
S(t_1)-S(t_0)\approx0,
\qquad
S_e\approx-\int_{t_0}^{t_1}\sigma(t)dt.
\]

Uma forma específica por massa é:

\[
\sigma_m=\frac{1}{M}\frac{d_iS}{dt}.
\]

- **\(\sigma_m\):** produção específica de entropia;
- **\(M\):** massa do sistema;
- **\(d_iS/dt\):** produção total interna.

A distinção entre produção total e produção específica é importante. Um ecossistema maior pode produzir mais entropia total, mas menos entropia por unidade de biomassa.

## 10. Radiação e entropia solar

O balanço radiativo médio da Terra pode ser representado por:

\[
(1-\alpha)\frac{S_0}{4}=\sigma_B T_e^4.
\]

- **\(\alpha\):** albedo, fração refletida;
- **\(S_0\):** constante solar;
- **\(S_0/4\):** média planetária sobre a esfera;
- **\(\sigma_B\):** constante de Stefan–Boltzmann;
- **\(T_e\):** temperatura efetiva de emissão.

A exergia aproximada de uma radiação solar de corpo negro é:

\[
Ex_{rad}=Q\left[1-\frac{4}{3}\frac{T_0}{T_s}+\frac{1}{3}\left(\frac{T_0}{T_s}\right)^4\right].
\]

- **\(Q\):** energia radiante recebida;
- **\(T_s\):** temperatura efetiva da fonte solar;
- **\(T_0\):** temperatura do ambiente receptor;
- o termo entre colchetes é a fração de qualidade/trabalho potencial.

A radiação solar chega com maior qualidade termodinâmica do que a radiação infravermelha emitida pela Terra. A biosfera funciona entre esses gradientes, convertendo parte da energia em biomassa e dissipando o restante.

## 11. Modelagem dinâmica termodinâmica

A estrutura de um modelo ecológico termodinâmico pode ser:

\[
\frac{d\mathbf X}{dt}=\mathbf F(\mathbf X,\mathbf u,\boldsymbol\theta),
\]

com uma função termodinâmica calculada:

\[
Y(t)=g\left(\mathbf X(t),\mathbf u(t),T(t),p(t),\mathbf X_0\right).
\]

### Componentes

- **\(\mathbf X\):** biomassa, nutrientes, detritos, gases, energia ou componentes da rede.
- **\(\mathbf u\):** entradas externas, como radiação, temperatura, vazão e nutrientes.
- **\(\boldsymbol\theta\):** parâmetros cinéticos e termodinâmicos.
- **\(\mathbf F\):** equações de produção, consumo, troca, decomposição e transporte.
- **\(Y\):** saída de interesse, como entropia, entalpia, exergia ou indicador de saúde.
- **\(\mathbf X_0\):** referência ambiental/estado de equilíbrio usada nos cálculos de exergia.

Um exemplo de balanço de um compartimento é:

\[
\frac{dX_i}{dt}=\sum_jF_{ji}-\sum_kF_{ik}+P_i-R_i.
\]

- **\(F_{ji}\):** fluxo de \(j\) para \(i\);
- **\(F_{ik}\):** fluxo de \(i\) para \(k\);
- **\(P_i\):** produção/formação;
- **\(R_i\):** respiração, degradação, mortalidade ou remoção.

Depois de integrar \(\mathbf X(t)\), calcula-se:

\[
S(t),\quad H(t),\quad G(t),\quad Ex(t),\quad \sigma(t).
\]

## 12. Estabilidade termodinâmica

Para um equilíbrio \(\mathbf X^*\):

\[
\mathbf F(\mathbf X^*,\mathbf u,\boldsymbol\theta)=0.
\]

A matriz de estabilidade local é:

\[
J=\left.\frac{\partial\mathbf F}{\partial\mathbf X}\right|_{\mathbf X=\mathbf X^*}.
\]

- **\(J\):** Jacobiana;
- **\(\partial F_i/\partial X_j\):** efeito de uma alteração em \(X_j\) sobre a taxa de mudança de \(X_i\);
- **autovalores de \(J\):** indicam retorno, crescimento, oscilação ou instabilidade.

Se todas as partes reais dos autovalores forem negativas:

\[
\operatorname{Re}(\lambda_j)<0\quad\forall j,
\]

perturbações pequenas tendem a decair. Se alguma parte real for positiva, o equilíbrio é localmente instável.

Uma função de Lyapunov pode ser usada:

\[
V(\mathbf X)\geq0,
\qquad
\frac{dV}{dt}\leq0.
\]

- **\(V\):** medida de distância ao equilíbrio;
- **\(dV/dt\leq0\):** a trajetória não se afasta da região de estabilidade;
- uma forma baseada em exergia é possível quando a exergia escolhida representa adequadamente o potencial do modelo.

## 13. Métricas calculadas para “saúde” ambiental

A saúde ecológica não é uma propriedade termodinâmica única. O livro e a literatura associada permitem construir indicadores compostos:

\[
I_{health}=w_1\frac{Ex_{eco}}{Ex_{ref}}
+w_2\frac{Ex_{sp}}{Ex_{sp,ref}}
-w_3\frac{\sigma_m}{\sigma_{m,ref}}
-w_4\frac{D_{pollution}}{D_{ref}}.
\]

### Componentes

- **\(I_{health}\):** índice composto, definido para uma aplicação específica.
- **\(w_i\):** pesos de decisão; devem ser justificados, não escolhidos apenas para produzir o resultado desejado.
- **\(Ex_{eco}/Ex_{ref}\):** exergia relativa à referência.
- **\(Ex_{sp}/Ex_{sp,ref}\):** exergia específica relativa.
- **\(\sigma_m/\sigma_{m,ref}\):** produção específica de entropia relativa.
- **\(D_{pollution}\):** carga de poluição ou dano.

Essa conta é uma **construção de avaliação**, não uma lei universal do livro. Exergia, entropia e indicadores ecológicos dependem da fronteira, da unidade, dos dados e do estado de referência.

## 14. Sensibilidade dos indicadores termodinâmicos

Para saber se um indicador é controlado por temperatura, biomassa, concentração ou referência:

\[
S_{Y,p}=\frac{\partial Y}{\partial p}
\]

ou, na forma relativa:

\[
S^{rel}_{Y,p}=\frac{p}{Y}\frac{\partial Y}{\partial p}.
\]

- **\(Y\):** entropia, entalpia, exergia ou índice de saúde;
- **\(p\):** parâmetro/entrada como \(T_0\), concentração \(C_i\), coeficiente \(\beta_i\) ou biomassa \(B\).

Para a eco-exergia:

\[
\frac{\partial Ex_{eco}}{\partial C_i}=\beta_i.
\]

Essa derivada mostra diretamente a influência do estoque \(C_i\), mantendo o peso \(\beta_i\) fixo.

Para exergia física:

\[
\frac{\partial Ex}{\partial T_0}=-(S-S_0).
\]

A escolha da temperatura de referência altera a exergia calculada. Por isso, comparações devem usar o mesmo ambiente de referência ou declarar a mudança.

## 15. Como interpretar as contas sem confundir grandezas

- **Entalpia \(H\):** quanto conteúdo energético o sistema tem sob a condição de pressão considerada.
- **Entropia \(S\):** quanto de dispersão/irreversibilidade está associado ao estado e aos processos.
- **Energia livre \(G\):** potencial de trabalho útil sob temperatura e pressão constantes.
- **Exergia \(Ex\):** trabalho máximo relativo a um ambiente de referência.
- **Produção de entropia \(\sigma\):** taxa de irreversibilidade criada pelos processos.
- **Entropia informacional \(H'\):** diversidade/incerteza de uma distribuição; não é automaticamente entropia física.
- **Exergia específica \(Ex_{sp}\):** exergia por unidade de biomassa ou massa.
- **Indicador de saúde:** combinação aplicada de métricas, que depende da finalidade e dos pesos.

## Referências

[1]: https://books.google.com/books?id=xfHs-LKNUxQC "Google Books — *Thermodynamics and Ecological Modelling*, Sven E. Jørgensen, CRC Press, 2000, 384 páginas"

[2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7517404/ "Thermodynamics in Ecology—An Introductory Review — balanços de entropia, exergia, referências termodinâmicas e limitações de cálculo"

[3]: https://shop.elsevier.com/books/towards-a-thermodynamic-theory-for-ecological-systems/jorgensen/978-0-08-044166-5 "Elsevier — aplicação de termodinâmica, exergia e modelagem a ecossistemas abertos"

[4]: http://users.df.uba.ar/solari/Docencia/Complejos-07/termo2.pdf "Svirezhev — balanço de entropia, produção primária, respiração e estado estacionário de ecossistemas"

[5]: https://www.sciopen.com/article/10.3934/environsci.2023029 "Eco-exergia no contexto das ciências ambientais"
