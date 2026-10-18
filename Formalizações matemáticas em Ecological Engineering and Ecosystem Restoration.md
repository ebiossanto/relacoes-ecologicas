# Formalizações matemáticas em *Ecological Engineering and Ecosystem Restoration*

**William J. Mitsch e Sven Erik Jørgensen — John Wiley & Sons, edição revisada, 2003/2004.** A página da Wiley apresenta a edição de 2003, com 424 páginas; o registro institucional da Florida Gulf Coast University registra a obra publicada pela Wiley em 2004, com xi + 411 páginas. A diferença decorre de registros/formatos editoriais distintos.

A obra combina ecologia de sistemas, engenharia ambiental, hidrologia, limnologia, restauração, modelagem e gestão. Ela herda de H. T. Odum a ideia de que o projeto deve trabalhar com os **fluxos naturais de energia e matéria**, com a capacidade de auto-organização dos ecossistemas e com a intervenção humana como entrada de controle relativamente pequena. Porém, o livro não é simplesmente um manual de circuitos analógicos: a “energese” de Odum funciona como linguagem sistêmica e energética, enquanto os projetos são calculados sobretudo por balanços de massa, hidrologia, cinética, redes, modelos compartimentais e otimização.

> As fórmulas abaixo são apresentadas em **notação normalizada**. Algumas são equações de engenharia diretamente aplicáveis aos exemplos do livro; outras são formas compactas dos balanços, índices e modelos usados para calcular os projetos. Quando uma expressão é uma forma geral, isso é indicado.

## Lista: equação/conta → o que descreve/calcula → capítulo

| Equação ou cálculo | O que é descrito/calculado | Capítulo/seção |
|---|---|---|
| \(\dfrac{dM}{dt}=\sum J_{in}-\sum J_{out}+R-P\) | **Balanço geral de massa**: variação do estoque de água, nutriente, sedimento, contaminante ou biomassa como entradas menos saídas, produção e consumo. É a formalização central para qualquer ecossistema projetado. | **Cap. 4 — Ecosystems**; reaparece nos Cap. 6–12 e 14. |
| \(\dfrac{dE}{dt}=E_{in}-E_{out}-E_{dissipated}+E_{stored}\) | **Balanço energético** do ecossistema; separa energia recebida, exportada, dissipada e armazenada. | **Cap. 4 — Ecosystems**; **Cap. 5 — Ecological Design Principles**. |
| \(\tau=V/Q\) | **Tempo de residência hidráulica** de um lago, wetland, tanque, canal ou reator: volume dividido pela vazão. | **Cap. 6 — Lake and Reservoir Restoration**; **Cap. 8 — Wetland Creation and Restoration**; **Cap. 10 — Treatment Wetlands**. |
| \(\dfrac{dC}{dt}=\dfrac{Q}{V}(C_{in}-C)-kC+S\) | **Balanço de concentração em reator de mistura completa**: entrada hidráulica, saída, remoção de primeira ordem e fonte interna. Aplica-se a nutrientes, matéria orgânica, metais e tóxicos. | **Cap. 14 — Modeling in Ecological Engineering and Ecosystem Restoration**; aplicações nos Cap. 6, 8 e 10. |
| \(C(t)=C_0e^{-kt}\) | **Decaimento de primeira ordem** de contaminante, matéria orgânica ou patógeno em um compartimento. | **Cap. 10 — Treatment Wetlands**; **Cap. 11 — Bioremediation**; **Cap. 14**. |
| \(C_{out}=C_{in}e^{-k\tau}\) | Concentração de saída de um **reator plug-flow ideal** depois de um tempo de residência \(\tau\). Serve como estimativa inicial de remoção em canais ou wetlands lineares. | **Cap. 10**; **Cap. 14**. |
| \(\eta=\dfrac{C_{in}-C_{out}}{C_{in}}\times100\%\) | **Eficiência de remoção** de nitrogênio, fósforo, DBO, sólidos ou contaminante. | **Cap. 6 — Lake and Reservoir Restoration**; **Cap. 8**; **Cap. 10**. |
| \(L=QC\) e \(L_A=QC/A\) | **Carga de poluente** total e carga por área: vazão vezes concentração, ou carga dividida pela área do ecossistema construído. | **Cap. 6; Cap. 8; Cap. 10 — Treatment Wetlands**. |
| \(\dfrac{dM}{dt}=L_{in}-L_{out}-kM\) | **Retenção de nutrientes** por armazenamento, assimilação, sedimentação, desnitrificação ou decomposição; permite calcular quando o sistema deixa de reter carga. | **Cap. 6 — Lake and Reservoir Restoration**; **Cap. 8 — Wetland Creation and Restoration**. |
| \(R_N=\text{nitrificação}-\text{desnitrificação}\) | **Balanço funcional do nitrogênio**: estima a transformação entre formas nitrogenadas em lagos, rios, solos e wetlands. | **Cap. 8; Cap. 10**. |
| \(\dfrac{dN}{dt}=\text{fixação}+\text{mineralização}-\text{assimilação}-\text{desnitrificação}-\text{exportação}\) | **Ciclo do nitrogênio** no ecossistema projetado. | **Cap. 4 — Ecosystems**; **Cap. 8; Cap. 10**. |
| \(\dfrac{dP}{dt}=P_{in}-P_{out}-v_sA\,C_P/V+R_P\) | **Balanço de fósforo** incluindo entrada/saída, sedimentação com velocidade \(v_s\), área \(A\), concentração e reciclagem interna. | **Cap. 6 — Lake and Reservoir Restoration**; **Cap. 10 — Treatment Wetlands**. |
| \(v_s=\dfrac{g(\rho_s-\rho) d^2}{18\mu}\) | **Velocidade de sedimentação** aproximada para partículas pequenas em regime de Stokes; calcula o tempo necessário para retenção de sólidos e fósforo particulado. | **Cap. 6; Cap. 10**. |
| \(\text{remoção por sedimentação}=v_sA\,C\) | Fluxo de massa removido por **deposição de partículas** no fundo de lago, wetland ou bacia de tratamento. | **Cap. 6; Cap. 10**. |
| \(\mu=\mu_{max}\dfrac{S}{K_S+S}\) | **Crescimento microbiano limitado por substrato** (forma de Monod/Michaelis–Menten); relaciona concentração de nutriente/substrato à taxa de tratamento biológico. | **Cap. 10 — Treatment Wetlands**; **Cap. 11 — Bioremediation**; **Cap. 14**. |
| \(\dfrac{dX}{dt}=\mu X-bX\) | **Crescimento e decaimento de biomassa microbiana** em um sistema de tratamento ou remediação. | **Cap. 10; Cap. 11; Cap. 14**. |
| \(\dfrac{dBOD}{dt}=-k_dBOD\) | **Oxidação da demanda bioquímica de oxigênio**; calcula a queda de matéria orgânica biodegradável durante o percurso em rio ou passagem pelo wetland. | **Cap. 7 — Stream and River Restoration**; **Cap. 10**. |
| \(\dfrac{dDO}{dt}=k_2(DO_s-DO)-k_dBOD+P-R\) | **Balanço de oxigênio dissolvido**: reaeração atmosférica, consumo pela matéria orgânica, fotossíntese e respiração. | **Cap. 7 — Stream and River Restoration**; **Cap. 10**. |
| \(D(t)=\dfrac{k_dL_0}{k_2-k_d}(e^{-k_dt}-e^{-k_2t})+D_0e^{-k_2t}\) | Forma clássica da **curva de déficit de oxigênio** em rios: estima o ponto crítico de déficit após uma descarga orgânica. | **Cap. 7**; base para modelagem no Cap. 14. |
| \(\dfrac{\partial C}{\partial t}+u\dfrac{\partial C}{\partial x}=D\dfrac{\partial^2C}{\partial x^2}-kC+S\) | **Equação de advecção–dispersão–reação** em rios e canais: transporte pela corrente, dispersão, remoção e fontes. | **Cap. 7; Cap. 14 — Modeling**. |
| \(Q=KSiA\) | **Lei de Darcy** para fluxo subterrâneo: condutividade hidráulica, gradiente, área e vazão; útil em wetlands de fluxo subsuperficial e restauração de áreas alagadas. | **Cap. 8 — Wetland Creation and Restoration**; **Cap. 11 — Bioremediation**. |
| \(Q=\dfrac{1}{n}AR^{2/3}S^{1/2}\) | **Equação de Manning** para vazão em canal aberto; calcula capacidade hidráulica de rios restaurados, canais de wetlands e estruturas de controle. | **Cap. 7 — Stream and River Restoration**. |
| \(P+Q_{in}-Q_{out}-ET=\Delta S\) | **Balanço hídrico** de bacia, lago, wetland ou área restaurada: precipitação, entradas, saídas, evapotranspiração e variação do armazenamento. | **Cap. 6; Cap. 7; Cap. 8; Cap. 9 — Coastal Restoration**. |
| \(R_n=H+LE+G+S\) | **Balanço de energia da superfície**: radiação líquida convertida em calor sensível, calor latente/evapotranspiração, fluxo no solo e armazenamento. | **Cap. 4 — Ecosystems**; **Cap. 8; Cap. 9**. |
| \(E_{available}=E_{solar}-E_{reflected}-E_{dissipated}\) | **Energia disponível** para processos de produção, evapotranspiração, crescimento e transformação no ecossistema projetado. | **Cap. 4; Cap. 5 — Ecological Design Principles**. |
| \(P=J\,E\) e \(\dfrac{dP}{d\theta}=0\) | **Potência ecológica e condição de máxima potência**, herdadas do programa de H. T. Odum; orientam a escolha de configurações que usem fluxos naturais sem maximizar simplesmente o consumo de recursos. | **Cap. 4 — Ecosystems**; **Cap. 5 — Ecological Design Principles**. |
| \(E_m=\sum_i J_iTr_i\) | **Energia incorporada/emergia** de uma alternativa de projeto: soma de energia disponível direta e indireta ponderada pela transformidade. | **Cap. 5; Cap. 14**. |
| \(Ex=(H-H_0)-T_0(S-S_0)\) | **Exergia** disponível de um sistema em relação ao ambiente de referência; quantifica potencial de realizar trabalho útil. | **Cap. 4; Cap. 5**. |
| \(\text{custo energético líquido}=E_{construção}+E_{operação}-E_{serviços\ ecológicos}\) | Comparação de alternativas de tratamento e restauração em termos de **benefício ecológico e custo energético**, em vez de custo monetário isolado. | **Cap. 5; Cap. 14**. |
| \(\dot{\mathbf X}=\mathbf f(\mathbf X,\mathbf u,\mathbf p,t)\) | **Modelo de estado ecológico**: biomassa, nutrientes, água, sedimento, oxigênio e contaminantes variam de acordo com forçantes, parâmetros e intervenções. | **Cap. 14 — Modeling in Ecological Engineering and Ecosystem Restoration**. |
| \(\dot{\mathbf X}=A\mathbf X+\mathbf b\) | **Modelo linear de compartimentos** para fluxos entre água, sedimento, plantas, microrganismos e atmosfera. | **Cap. 14**. |
| \(\mathbf X^*=-A^{-1}\mathbf b\) | **Estado estacionário** de um modelo linear; calcula as concentrações/estoques que permanecem quando entradas e saídas se equilibram. | **Cap. 14**. |
| \(\mathbf X_{t+\Delta t}=\mathbf X_t+\Delta t\,\mathbf f(\mathbf X_t)\) | **Integração numérica de Euler**; atualiza o estado de um lago, rio, wetland ou sistema de remediação em passos de tempo. | **Cap. 14**. |
| \(\mathbf y=F(\mathbf x,\mathbf u)\) | **Modelo entrada–saída** para relacionar forcing functions — vazão, carga, radiação, maré, temperatura e uso do solo — às respostas do ecossistema. | **Cap. 4; Cap. 5; Cap. 14**. |
| \(\mathbf x_{t+1}=F(\mathbf x_t,\mathbf u_t)\) | **Modelo discreto de restauração e sucessão**; acompanha a mudança de estado após intervenção, inundação, plantio, remoção de carga ou reintrodução de fluxo. | **Cap. 5; Cap. 14**. |
| \(\mathbf x^*=F(\mathbf x^*,\mathbf u)\) | **Equilíbrio-alvo** de um projeto: estado que o ecossistema deve atingir ou manter sob determinadas entradas e condições de contorno. | **Cap. 5; Cap. 14**. |
| \(\dfrac{dX_i}{dt}=f_i(\mathbf X)+\sum_jT_{ji}X_j-\sum_jT_{ij}X_i\) | **Rede de compartimentos ecológicos**; formaliza fluxos diretos e indiretos entre componentes, em continuidade com a linguagem de circuitos de Odum. | **Cap. 4; Cap. 5; Cap. 14**. |
| \(C=L/S^2\) | **Conectância**: número de ligações efetivas \(L\) dividido pelo número possível de ligações entre \(S\) componentes. | **Cap. 4 — Ecosystems**; **Cap. 14**. |
| \(H=-\sum_i p_i\ln p_i\) | **Diversidade/informação da rede**; avalia distribuição de espécies, fluxos ou funções ecológicas disponíveis para auto-organização. | **Cap. 4; Cap. 5**. |
| \(\text{índice de restauração}=\dfrac{X_{restaurado}-X_{degradado}}{X_{referência}-X_{degradado}}\) | **Grau de recuperação** de uma variável — qualidade da água, riqueza, cobertura vegetal, fluxo hidrológico ou função — entre o estado degradado e uma referência. É uma forma normalizada de avaliação, não uma fórmula única exclusiva da obra. | **Cap. 1; Cap. 5; Cap. 14**. |
| \(\text{sucesso}=f(\text{estrutura},\text{função},\text{resiliência},\text{serviços})\) | Avaliação multidimensional de restauração: não basta reproduzir a aparência; é preciso recuperar processos, fluxos, estabilidade e serviços ecossistêmicos. | **Cap. 1; Cap. 5; Cap. 14**. |
| \(\min_{\mathbf u}\ C(\mathbf u)\quad\text{sujeito a}\quad \mathbf g(\mathbf X,\mathbf u)\leq0\) | **Otimização de projeto**: minimiza custo/energia/área enquanto atende metas de qualidade da água, habitat, retenção de nutrientes e risco. | **Cap. 1 — Why Ecological Engineering and Ecosystem Restoration**; **Cap. 14**. |
| \(\text{benefício líquido}=B_{ecológico}+B_{social}-C_{construção}-C_{operação}\) | **Análise econômico-ecológica** de alternativas de restauração; inclui serviços ecossistêmicos e custos de longo prazo. | **Cap. 14 — Modeling**; seção de ferramentas de engenharia ecológica. |
| \(\text{carga total}=\text{carga pontual}+\text{carga difusa}\) | Separação das fontes de poluição para decidir se a solução deve ser tecnologia convencional, reciclagem, mudança de produção, restauração ou engenharia ecológica. | **Cap. 1; Cap. 2 — Definitions; Cap. 14**. |
| \(\text{ciclo de vida}:\quad R\rightarrow P\rightarrow T\rightarrow U\rightarrow W\) | **Análise de fluxo de materiais e energia** desde matérias-primas e produção até transporte, uso, descarte, reciclagem e interação com ecossistemas. | **Cap. 1 — Why Ecological Engineering and Ecosystem Restoration**. |
| \(\text{pressão}=\dfrac{\text{fluxo de entrada}}{\text{capacidade de assimilação}}\) | **Comparação entre carga e capacidade de autodepuração/assimilação**; orienta limites de emissão e necessidade de intervenção. | **Cap. 1; Cap. 6; Cap. 7; Cap. 10**. |

## Princípios de projeto traduzidos matematicamente

Os princípios de design ecológico associados a Mitsch e Jørgensen podem ser lidos como restrições ou objetivos quantitativos:

1. **Forçantes determinam estrutura e função:**
   \[
   \mathbf X^*=F(\mathbf u),
   \]
   em que a estrutura estacionária depende das entradas de água, energia, sedimentos, nutrientes, maré, temperatura e distúrbios.

2. **Entradas de energia e armazenamento são limitados:**
   \[
   E_{in}\leq E_{available},\qquad M_{stored}\leq M_{capacity}.
   \]

3. **Ecossistemas são abertos e dissipativos:**
   \[
   J_{in}\neq0,\qquad J_{out}\neq0,\qquad S_{generated}>0.
   \]

4. **Reciclagem deve acompanhar a escala temporal do ecossistema:**
   \[
   \tau_{recycling}\approx\tau_{processing},
   \]
   evitando sobrecarga de nutrientes ou contaminantes.

5. **Projetar sistemas pulsantes quando apropriado:**
   \[
   J(t)=\bar J+A\sin(\omega t),
   \]
   ou por pulsos hidrológicos, marés, cheias e secas que imitam a dinâmica natural.

6. **Usar a capacidade de auto-design:**
   \[
   \dfrac{d\mathbf p}{dt}=g(\mathbf X,\mathbf p),
   \]
   permitindo que composição e parâmetros funcionais mudem com a seleção ecológica, em vez de congelar o ecossistema em uma configuração artificial.

7. **Considerar escalas de espaço e tempo:**
   \[
   \text{escala do projeto}\geq\text{escala do processo dominante},
   \]
   seja tempo de residência, tempo de sucessão, extensão do rio, área de bacia ou conectividade costeira.

8. **Manter biodiversidade e conectividade:**
   \[
   H\uparrow,\qquad C\uparrow,
   \]
   quando o aumento da diversidade e das conexões melhora a capacidade de auto-organização, resistência e recuperação.

## Onde a “energese” de Odum entra

A linguagem energética de Odum aparece conceitualmente em três camadas:

- **diagramas de fluxo:** sol, água, matéria, organismos, armazenamento, retroalimentação e dissipação;
- **balanços e circuitos:** cada compartimento é convertido em um estoque com entradas, saídas, transformação e controle;
- **avaliação do projeto:** potência, energia incorporada, emergia, exergia, reciclagem e serviços ecológicos.

A engenharia ecológica, portanto, não substitui os circuitos por matemática convencional. Ela **traduz o circuito em restrições hidráulicas, balanços diferenciais, cinética de remoção, redes e otimização**. Um wetland, por exemplo, pode ser representado simultaneamente por:

\[
\text{circuito energético}
\longleftrightarrow
\text{balanço de massa}
\longleftrightarrow
\text{equação de transporte}
\longleftrightarrow
\text{critério de projeto}.
\]

## Referências

[1]: https://www.wiley-vch.de/en/areas-interest/engineering/ecological-engineering-and-ecosystem-restoration-978-0-471-33264-0 "Wiley-VCH — edição, ISBN, descrição e sumário completo de *Ecological Engineering and Ecosystem Restoration*"

[2]: https://books.google.com/books?id=ZlqTWHTA2bMC "Google Books — registro bibliográfico, páginas selecionadas, capítulos e autores"

[3]: https://scholarscommons.fgcu.edu/esploro/outputs/book/Ecological-engineering-and-ecosystem-restoration/99383437195106570 "Florida Gulf Coast University — registro institucional, autoria, editora, ano e extensão"

[4]: https://wwwwec.ntut.edu.tw/var/file/95/1095/img/3006/05Mitsch.pdf "Material público de William J. Mitsch — princípios de design ecológico, auto-organização, conservação de energia e restauração"

[5]: https://www.nationalacademies.org/read/4919/chapter/9 "National Academies — definição, objetivos, história odumiana e princípios de engenharia ecológica"

[6]: http://media.wiley.com/product_data/excerpt/4X/04713326/047133264X.pdf "Wiley — capítulo de amostra sobre a necessidade de engenharia ecológica, modelagem, fluxos de massa/energia e restauração"
