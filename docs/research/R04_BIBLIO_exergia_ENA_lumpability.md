# R04 — Bibliografia: eco-exergia (β_i), ENA/Finn e lumpability (linhas L4 e L5)

> **Data:** 18/10/2026 · Pesquisa via subagente (`general`), consolidação pelo agente principal.
> **Nota metodológica:** o `websearch` ficou indisponível durante quase toda a sessão (erro 401 de autenticação). As buscas usaram **Crossref API + páginas de editora via webfetch**. Onde não foi possível verificar, está marcado explicitamente. **Nada foi inventado.**
> **Alerta de nomenclatura:** no P02, **L4 = mudança de escala / lumpability / ORE-F (Q11–Q13)** e **L5 = ancoragem empírica: exergia, ENA, calibração (Q14–Q15)**.

---

## 1. Referências anotadas (15 principais)

### (a) Eco-exergia e valores de β

**A1.** Mejer, H. & Jørgensen, S.E. (1979). *Exergy and ecological buffer capacity*. Capítulo em **State-of-the-Art in Ecological Modelling**, pp. 829–846. DOI: `10.1016/B978-0-08-023443-4.50042-7` *(verificado no Crossref)*.
Origem do conceito: estende a "capacidade de tampão ecológico" (Jørgensen & Mejer 1977, Ecol. Model. 3:39–61, `10.1016/0304-3800(77)90023-0`) para exergia, incluindo a componente de informação — é daqui que sai a ideia de biomassa × "exergia de informação por grama".

**A2.** Fonseca, J.C. *et al.* (2000). *Nuclear DNA in the determination of weighting factors to estimate exergy from organisms biomass*. **Ecological Modelling** 126:179–189. DOI: `10.1016/S0304-3800(00)00264-7` *(Crossref)*.
Primeira tentativa explícita de **derivar os β empiricamente** a partir de conteúdo de DNA nuclear (C-value), em vez de tabelar por grupo trófico — a própria comunidade reconheceu que a tabela "sugerida" não era medida.

**A3.** Jørgensen, S.E., Ladegaard, N., Debeljak, M. & Marques, J.C. (2005). *Calculations of exergy for organisms*. **Ecological Modelling** 185(2–4):165–175. DOI: `10.1016/j.ecolmodel.2004.11.020` *(Crossref)*.
**A tabela canônica de β foi recalculada aqui**, usando tamanho completo do genoma (método C-value). É a fonte primária que o P01 marca como **[A]** em E-7.4 — precisaria ser aberta para conferir a tabela exata.

**A4.** Ludovisi, A. (2009). *Comparison of exergy found by a classical thermodynamic approach and by the use of the information stored in the genome*. **Ecological Modelling** 220(16):1897–1903. DOI: `10.1016/j.ecolmodel.2009.04.019` *(Crossref)*.
Compara exergia calculada por termodinâmica clássica com a calculada pela informação do genoma — **resultado central para a controvérsia**: as duas não coincidem; β "genômico" não é consequência dedutiva da exergia de composição, é um modelo alternativo.

**A5.** Lu, H., Fu, F., Li, H., Campbell, D.E. & Ren, H. (2015). *Eco-exergy and emergy based self-organization of three forest plantations in lower subtropical China*. **Scientific Reports** 5:15047. DOI: `10.1038/srep15047` *(página do artigo aberta; texto integral lido)*.
Aplica **os dois métodos lado a lado (SWF × C-value)** e mostra que podem implicar **resultados opostos**: a mesma plantação é a de maior eco-exergia por um método e a de menor pelo outro; a exergia específica por C-value chega a ser **>15×** a por SWF. Valores SWF concretos: samambaia 158, gimnospermas 314, angiospermas 393.

### (b) Análise de Redes Ecológicas (ENA), NUA e ciclagem de Finn

**B1.** Finn, J.T. (1976). *Measures of ecosystem structure and function derived from analysis of flows*. **Journal of Theoretical Biology** 56(2):363–380. DOI: `10.1016/S0022-5193(76)80080-X` *(Crossref, registro completo)*.
Artigo-fonte do FCI e do arcabouço de throughflow: define ciclagem como fração do TST que retorna ao ponto de partida — daí sai `FCI = (tr(N)−n)/tr(N)` (E-8.5).

**B2.** Allesina, S. & Ulanowicz, R.E. (2004). *Cycling in ecological networks: Finn's index revisited*. **Computational Biology and Chemistry** 28(3):227–233. DOI: `10.1016/j.compbiolchem.2004.04.002` *(Crossref)*.
Revisão crítica do FCI: propõe transformação linear do FCI no **CCI (comprehensive cycling index)** — o campo revisa seu próprio indicador padrão.

**B3.** Fath, B.D. (2006). *A nonthermodynamic constraint to trophic transfer efficiency based on network utility analysis*. **International Journal of Ecodynamics** 1(1):28–43. DOI: `10.2495/eco-v1-n1-28-43` *(Crossref)*.
Referência de base da **Network Utility Analysis**: usa o sinal da matriz utilidade (benefício/custo líquido entre pares) para classificar relações em rede **sem** apelar a termodinâmica. Há versão-trabalho mais antiga (Fath 1997, IIASA) — não verificada.

**B4.** Fath, B.D. *et al.* (2019). *Ecological network analysis metrics: The need for an entire ecosystem approach in management and policy*. **Ocean & Coastal Management** 174:1–14. DOI: `10.1016/j.ocecoaman.2019.03.007` *(EPA HERO + lista de referências do Habedank 2024 no Crossref)*.
Estado da arte seletivo: escolhe **7 métricas** de maior valor operacional — APL, **FCI**, nível trófico médio, razão detritivoria:herbivoria, keystoneness, informação estrutural e índices de informação de fluxo. FCI segue como métrica-núcleo em 2019.

**B5.** Habedank, J., Horn, S., Baird, D., Lemke, P., Renz, J., Sidorenko, V. & Wiltshire, K.H. (2024). *Flipbook-ENA: Towards a dynamic Ecological Network Analysis under changing environmental conditions*. **Ecological Modelling** 496:110834. DOI: `10.1016/j.ecolmodel.2024.110834` *(Crossref, registro completo)*.
Fronteira recente: ENA quase-dinâmico (varredura de fatores abióticos → séries de índices), aplicado à Bight Sylt-Römø. Inclui — entre suas ~84 referências — estudos de **efeito da agregação sobre os índices** (C-13 a C-15 abaixo).

### (c) Lumpability e agregação em cadeias de Markov

**C1.** Kemeny, J.G. & Snell, J.L. (1960). **Finite Markov Chains**. Van Nostrand, Princeton. *Sem DOI (livro clássico)*. **Referência de memória, não verificada por busca** — origem usual do conceito de lumpability.

**C2.** Buchholz, P. (1994). *Exact and ordinary lumpability in finite Markov chains*. **Journal of Applied Probability** 31(1):59–75. DOI: `10.2307/3215235` *(Crossref)*.
Artigo de referência da teoria: distingue **lumpability exata/ordinária vs. fraca** e formaliza a condição de agregação — base terminológica da nota matemática da L4 (L4-M1).

**C3.** Iwasa, Y., Andreasen, V. & Levin, S.A. (1987). *Aggregation in model ecosystems. I. Perfect aggregation*. **Ecological Modelling** 37(3–4):287–302. DOI: `10.1016/0304-3800(87)90030-5` *(Crossref)*.
**O concorrente ecológico direto do ORE-F**: condições de agregação "perfeita" em modelos de múltiplas espécies (ODEs), i.e., quando a dinâmica agregada é exatamente fechada. Mais citado na área do que qualquer trabalho de lumpability markoviana.

**C4.** MacKay, R.S. & Robinson, J.D. (2018). *Aggregation of Markov flows I: theory*. **Philosophical Transactions of the Royal Society A** 376(2118):20170232. DOI: `10.1098/rsta.2017.0232` *(página da Royal Society)*.
Teoria moderna de agregação de fluxos em cadeias de Markov, com a observação-chave: **"exact lumpability of the dynamics is extremely rare"** — suporta diretamente a premissa de Q11: buscar agregação *aproximada com erro controlado*, não exata.

**C5.** Michel, F. & Siegle, M. (2025). *Formal error bounds for the state space reduction of Markov chains*. **Performance Evaluation** 167:102464. DOI: `10.1016/j.peva.2024.102464` *(Crossref)*.
Estado da arte do que Q11 pede: **limites formais de erro** para redução do espaço de estados de cadeias de Markov — permite transformar "erro controlável" em desigualdade verificável, em vez de experimento numérico.

---

### Complementares verificados (sem anotação estendida)

| # | Referência | DOI | Origem da verificação |
|---|---|---|---|
| D-1 | Jørgensen & Mejer (1977), *Ecological buffer capacity*, Ecol. Model. 3:39–61 | `10.1016/0304-3800(77)90023-0` | Crossref |
| D-2 | Debeljak (2002), *Applicability of genome size in exergy calculation*, Ecol. Model. 152:103–107 | `10.1016/S0304-3800(02)00010-8` | Crossref |
| D-3 | Libralato, Torricelli & Pranovi (2006), *Exergy as ecosystem indicator…*, Ecol. Model. 192:571–585 | `10.1016/j.ecolmodel.2005.07.022` | Crossref |
| D-4 | Ludovisi (2009b), *Exergy vs information in ecological successions*, Ecol. Model. 220:1566–1577 | `10.1016/j.ecolmodel.2009.04.009` | Crossref |
| D-5 | Zhang, Gurkan & Jørgensen (2010), *Application of eco-exergy … structurally dynamic models*, Ecol. Model. 221:693–702 | `10.1016/j.ecolmodel.2009.10.017` | Crossref |
| D-6 | Jørgensen (2015), *New method to calculate the work energy of information and organisms*, Ecol. Model. 295:18–20 **+ Erratum** 302:54 | `10.1016/j.ecolmodel.2014.09.001` / `10.1016/j.ecolmodel.2015.01.003` | Crossref |
| D-7 | Jørgensen & Nielsen (2014), *Use of eco-exergy in ecological networks*, Ecol. Model. 293:202–209 | `10.1016/j.ecolmodel.2014.05.007` | Crossref |
| D-8 | Linares, M.S. *et al.* (2025), *How do exergy-based indicators respond to physical habitat changes?*, Ecol. Indic. 174:113499 | `10.1016/j.ecolind.2025.113499` | Crossref |
| D-9 | Linares González *et al.* (2023), *Ecoexergy in the context of environmental sciences*, AIMS Environ. Sci. 10(4):516–528 | `10.3934/environsci.2023029` | página do periódico |
| D-10 | Iwasa, Levin & Andreasen (1989), *Aggregation in Model Ecosystems II. Approximate Aggregation*, Math. Med. Biol. 6(1):1–23 | `10.1093/imammb/6.1.1-a` | Crossref |
| D-11 | Picard *et al.* (2010), *Clustering species using a model of population dynamics and aggregation theory*, Ecol. Model. 221:152–160 | `10.1016/j.ecolmodel.2009.10.013` | Crossref |
| D-12 | Cardelli *et al.* (2017), *Maximal aggregation of polynomial dynamical systems*, PNAS | `10.1073/pnas.1702697114` | URL do PNAS |
| D-13 | Geiger, B.C. (2026), *Information-theoretic reduction of Markov chains*, Comput. Sci. Rev. 59:100802 | `10.1016/j.cosrev.2025.100802` | Crossref |
| D-14 | Abarca-Arenas *et al.* (2002), *The effects of taxonomic aggregation on network analysis*, Ecol. Model. 149:285 | `10.1016/S0304-3800(01)00474-4` | Crossref (ref. Habedank 2024) |
| D-15 | Baird *et al.* (2009), *On the consequences of aggregation and balancing of networks on system properties derived from ENA*, Ecol. Model. 220:3465–3471 | `10.1016/j.ecolmodel.2009.09.008` | idem |
| D-16 | de Jonge *et al.* (2019), *Effects of spatial scale, species aggregation and balancing on carbon flows and ENA indicators of food webs*, MEPS 613:15–34 | `10.3354/meps12825` | idem |
| D-17 | de Jonge *et al.* (2021), *A comprehensible short list of ENA indices…*, Ocean Coast. Manag. 208:105582 | `10.1016/j.ocecoaman.2021.105582` | idem |
| D-18 | Borrett *et al.* (2014), *enaR: An R package for Ecosystem Network Analysis*, MEE 5:1206–1210 | `10.1111/2041-210X.12282` | idem |
| D-19 | Hines *et al.* (2018), *Uncertainty analyses for Ecological Network Analysis enable stronger inferences*, EMS 101:117–127 | `10.1016/j.envsoft.2017.12.011` | idem |
| D-20 | Ulanowicz, R.E. (2004), *Quantitative methods for ecological network analysis*, Comput. Biol. Chem. 28(5):321–326 | `10.1016/j.compbiolchem.2004.09.001` | idem |

*Itens D-14 a D-19 vieram do depósito Crossref das referências do artigo Habedank 2024 (marcados `doi-asserted-by: crossref`): confiáveis, mas as páginas originais não foram abertas.*

---

## 2. SÍNTESE de (a): os β_i têm fundamento empírico sólido?

**Resposta curta: não têm fundamento empírico sólido; têm fundamento *conceitual* mais uma convenção tabelada, e há controvérsia publicada — porém implícita e metodológica, não uma polêmica nominal.**

1. **Origem é dedutiva, não medida.** β nasce da exergia de composição logarítmica (E-7.3) convertida em "fator de informação" relativo ao detrito (β_detrito = 1), usando medida de informação sobre os genes (Jørgensen & Mejer 1977/1979, A1). Ninguém *mediu* β; ele é *postulado* como correspondência entre energia livre de informação e exergia.

2. **Existem DUAS famílias de valores convivendo**, e elas não concordam:
   - **SWF** (*suggested weighting factors*): um β por grupo trófico/taxonômico (Jørgensen 1995, 2000). Concreto: samambaia 158, gimnospermas 314, angiospermas 393 (A5).
   - **C-value**: β calculado do tamanho do genoma (Fonseca 2000 A2; Debeljak 2002 D-2; Jørgensen et al. 2005 A3).

3. **Há recálculo publicado, sim** — duas gerações (2000/2002 e 2005), e ainda um terceiro em 2015 (Jørgensen D-6) que **precisou de errata** (`10.1016/j.ecolmodel.2015.01.003`) — sinal de que o próprio cálculo não é estável.

4. **A controvérsia é publicada e mensurável:**
   - Ludovisi 2009 (A4): exergia clássica e exergia por genoma **não são o mesmo número**.
   - Lu et al. 2015 (A5): os dois métodos dão **resultados e ordenações opostos** para os mesmos sistemas; exergia específica difere em **>15×**. Os autores escrevem que "combining C-values and suggested weighting factors … can imply **opposite results**".
   - Debeljak 2002 (D-2) e Lu 2015: **paradoxo da C-value** e **inaplicabilidade a procariontes**; faltam dados de genoma para muitos táxons.
   - Lu 2015 observa também que **Ex_eco sobe** (por acúmulo de biomassa) mas **Ex_sp não mostra tendência clara de alta** — a "lei de sucessoção" vale para a extensiva, não para a intensiva.

5. **Consenso:** há consenso apenas sobre (i) a convenção β_detrito = 1, (ii) a ordem de grandeza (plantas ~10², vertebrados ~10³–10⁴) e (iii) a *necessidade* de reportar qual método foi usado. **Não há consenso sobre valores numéricos exatos.** As faixas citadas em E-7.4 do P01 são compatíveis com a literatura secundária consultada, mas **a tabela exata permanece [A]** — não abri Jørgensen et al. 2005; é a próxima ação concreta.

6. **Consequência para o programa:** a mitigação já escrita no risco da L5 ("reportar Ex_eco para ≥ 3 tabelas de β diferentes") é exatamente o que a literatura exige. Refinamento recomendado: testar a **robustez do *sinal*** de dEx_eco/dt e de dEx_sp/dt, não só do valor — pois a escolha SWF × C-value pode **inverter o sinal da comparação** entre sistemas (A5).

> **Lacuna de busca:** com o `websearch` fora do ar não foi possível varrer eventual literatura de crítica explícita a β (revisões em alemão/chinês, capítulos não indexados). Esta síntese é baseada em Crossref + textos de editora e pode estar subestimando a controvérsia.

---

## 3. SÍNTESE de (b): ENA, NUA e índice de Finn

A ENA é um campo **maduro e padronizado**: o FCI de Finn (B1, 1976) segue como métrica-núcleo e está entre as 7 métricas recomendadas para gestão e política pública em 2019 (B4), com ferramental livre replicável (enaR, D-18) e protocolos de construção e documentação de rede (Scharler 2021; Hines 2018 — propagação de incerteza, D-19). A revisão do próprio FCI por Allesina & Ulanowicz (B2, 2004) propõe o CCI, mostrando que o campo revisa seus indicadores em vez de tratá-los como definitivos. A **Network Utility Analysis** (B3) permanece um método de nicho — usada para classificar relações par-a-par (mutualismo/exploração/competição) e em metabolismo urbano/água virtual, bem menos citada que ascendência e FCI.

Tendências recentes: ENA **dinâmico/temporal** (Habedank 2024, B5), seleção curta de índices para uso real (de Jonge 2021, D-17), uso em avaliação oficial de qualidade de bacia (OSPAR 2023) e em experimentos de onda de calor (Ito 2026, `10.1002/eap.70277`).

**Ponto crítico para o programa:** os índices são **sensíveis à agregação taxonômica, à escala espacial e ao balanço da matriz** (Abarca-Arenas 2002 D-14; Baird 2009 D-15; de Jonge 2019 D-16) — FCI, A e TST de uma rede agregada **não são os mesmos objetos** dos da rede fina. Não foi encontrada, e isso é relevante, nenhuma demonstração de lei monotônica dA/dt > 0 ou dTST/dt > 0 tratada como universal — o que **suporta** a exigência do P02 de que Q14 seja reportada como "confirmada / refutada / não decidível" com condições de falha.

## 3b. SÍNTESE de (c): lumpability e agregação em cadeias de Markov

A teoria está assentada e é antiga: condição de lumpability forte (Kemeny–Snell 1960, C1) e a tipologia exata/ordinária/fraca de Buchholz (1994, C2). O estado da arte recente deslocou o foco de "agregar exatamente" para **"agregar com limite de erro demonstrado"**: MacKay & Robinson (2018, C4) observam que lumpability exata é **raríssima** na prática; Geiger (2026, D-13) revisa redução informativa de cadeias de Markov; Michel & Siegle (2025, C5) dão **limites formais de erro** para redução do espaço de estados. Do lado das aplicações formais há generalizações além de CTMC (Cardelli 2017, D-12).

Do lado ecológico, porém, **a tradição é outra e separada**: Iwasa, Andreasen & Levin (1987, C3) e Iwasa, Levin & Andreasen (1989, D-10) tratam agregação "perfeita" e "aproximada" em modelos de ODE de populações/compartimentos, e Picard et al. (2010, D-11) usam teoria de agregação para agrupar espécies — todos sem o vocabulário de Kemeny–Snell. **Aplicações explícitas de lumpability markoviana a modelos populacionais/ecológicos são escassas** (a maior parte das aplicações está em CS, telecom, finanças e biologia de sistemas). Isso é simultaneamente **risco e oportunidade**: confirma o alerta de originalidade da L4 e indica a lacuna que o ORE-F poderia ocupar — desde que o L4-M1 inclua a matriz comparativa obrigatória contra Iwasa 1987/1989, Buchholz 1994, MacKay 2018 e Michel & Siegle 2025.

---

## 4. Mapeamento para as questões do P02

| Questão (P02) | Linha | Evidência desta pesquisa | Veredito |
|---|---|---|---|
| **Q14** — dA/dt>0, dTST/dt>0, dEx_eco/dt>0 verificáveis em séries temporais? | **L5** | (a) Ex_eco tende a subir em séries longas (A5, D-5, D-8) mas **Ex_sp não**; ENA não sustenta monotonia universal (B4, D-16); a escolha de β pode **inverter conclusões** (A5) | **ABERTA, com risco alto.** Suporta a estrutura "confirmada/refutada/não decidível + condições de falha" do L5-M3. Refuta qualquer formulação de "lei monotônica". |
| **Q15** — modelo K≠0 vs linear, AIC/BIC | L5 | não tratado diretamente; ferramenta de comparação de métodos de β (A5, D-5) mostra que comparação preditiva com múltiplas tabelas é viável | **ABERTA** (fora do alcance desta busca) |
| **Risco L5: "β_i é o maior ponto de arbitrariedade"** | L5 | **confirmado pela literatura** (A2–A5, D-2, D-6) | **SUPORTA** a mitigação já escrita (≥3 tabelas de β). Recomendado: testar robustez do **sinal**, não só do valor. |
| **E-7.4 [A]** — "conferir a tabela exata de β" | L5 | fonte primária identificada: **Jørgensen et al. 2005, Ecol. Model. 185:165–175** (A3); fonte adicional para SWF: Jørgensen 1995 (via A5) | **AÇÃO CONCRETA**: abrir A3 antes de calibrar. As faixas do P01 são plausíveis; os números exatos do exemplo (200/1000/8000) **não foram confirmados**. |
| **Q11** — (Y,Z) aproximadamente Markoviano com erro controlável? | **L4** | Buchholz 1994 (C2) dá as condições; MacKay & Robinson (C4) dizem que exatidão é rara; Michel & Siegle (C5) dão **limites formais de erro**; Cardelli 2017 (D-12) generaliza | **SUPORTA** a formulação com "erro controlável" e **refuta** (ou enfraquece) qualquer pretensão de lumpabilidade exata em dados ecológicos. |
| **Q12** — intervalo [Ŝ̲, Ŝ̃] e certificado Δ_hid | L4 | não localizei tratamento direto em ecologia; a ferramenta (otimização sobre agregações) vem da teoria de redução de Markov (C5, D-13) | **ABERTA** — verificável por buscas futuras |
| **Q13** — R_C2∘R_C1 ≠ R_{C2∘C1} | L4 | **não encontrei tratamento direto** desta não-comutatividade nas fontes consultadas | **ABERTA / originalidade provável** — mas marca como **não verificado** (busca incompleta por indisponibilidade do websearch) |
| **Risco L4: "ORE-F pode não ser original frente a coarse-graining, Mori–Zwanzig, lumpability"** | L4 | **RISCO CONFIRMADO E CONCRETIZADO**: os concorrentes são Iwasa 1987 (C3), Iwasa 1989 (D-10), Buchholz 1994 (C2), MacKay 2018 (C4), Cardelli 2017 (D-12), Michel 2025 (C5) | **REFUTA** qualquer alegação de novidade sem a matriz comparativa do L4-M1. |
| **Q11/Q13 ligados a ENA** — erro de agregação em índices | L4+L5 | Abarca-Arenas 2002 (D-14), Baird 2009 (D-15), de Jonge 2019 (D-16): **agregação altera FCI, TST e demais índices** de forma documentada | **SUPORTA fortemente** a ancoragem empírica do ORE-F: dá um conjunto de dados reais (redes finas × agregadas) para calibrar/validar Δ_hid. |
| **L3 — FCI como variável de estado** | L3 | FCI é padrão e replicável (B1, B4, D-18), mas revisível (B2) e sensível a agregação (D-15, D-16) | **SUPORTA com ressalva**: usar FCI acompanhado de CCI e dos metadados de fronteira. |

## Ações imediatas sugeridas ao programa

1. **Abrir Jørgensen et al. 2005 (A3)** e transcrever a tabela β na fonte — resolve o `[A]` de E-7.4.
2. Rodar o exemplo de E-7.4 com **pelo menos SWF e C-value** (métodos reais, documentados) e verificar se o resultado qualitativo (0,01% da biomassa → 14% da eco-exergia) **sobrevive** à troca de método.
3. Inserir no `L4-M1` a matriz comparativa com os 6 concorrentes listados no risco de L4.
4. Corrigir a nomenclatura L4/L5 nos briefings de subagentes para evitar mapeamento invertido.
