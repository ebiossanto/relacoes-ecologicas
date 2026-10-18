# R02 — Bibliografia comentada: Linha L3, transformidade endógena em redes tróficas ponderadas

> *Arquivo renomeado de `Bibliografia_L3_transformidade_endogena.md` para `docs/research/R02_TRANSFORMIDADE_ENDOGENA.md` (18/10/2026). Conteúdo inalterado.*

**Data da busca:** 18/10/2026.
**Nota metodológica:** a busca web autenticada estava indisponível (HTTP 401); a verificação foi feita por APIs abertas — **Crossref** (todos os DOIs marcados com ✓ foram confirmados no registro Crossref), OpenAlex, Semantic Scholar e DuckDuckGo HTML. Onde não consegui ler o texto integral ou o resumo autoral, a anotação se limita ao que o título + metadados + fontes secundárias verificadas sustentam, e isso está assinalado. Nenhuma referência foi inventada.

---

## 1. Referências anotadas

### Bloco A — Estado da arte e críticas metodológicas (2010–2026)

**A1. Gao, X.; Chen, W.; Luo, Z.; Dai, E.; Duan, H. (2025).** *Analysis of the current status and hotspots of emergy research based on bibliometrics.* Ecological Indicators 178: 113876. DOI: 10.1016/j.ecolind.2025.113876 ✓
Bibliometria do campo emergy. No resumo (via OpenAlex) afirma que a pesquisa em emergy "still faces issues like methodological disputes, data dependency, and insufficient dynamic modeling capabilities" — ou seja, a própria comunidade reconhece, em 2025, que falta capacidade de modelagem dinâmica. Útil como evidência de estado da arte e de lacuna.

**A2. Ulgiati, S.; Ghisellini, A.; Liu, L.; Passaro, R. (2026).** *Emergy-based environmental decision making: H.T. Odum's heritage in a changing world.* Ecological Modelling 513: 111435. DOI: 10.1016/j.ecolmodel.2025.111435 ✓
Revisão recente do legado metodológico de Odum para decisão ambiental (edição comemorativa). Metadados e sumário verificados no Crossref; texto integral não lido — **conteúdo do corpo do artigo não verificado**.

**A3. Amaral, D.; Martins, R.; Gouveia, D. (2016).** *Emergy research: a review through a bibliometric approach.* Renewable and Sustainable Energy Reviews 54: 882–888. DOI: 10.1016/j.rser.2015.10.048 ✓
Revisão bibliométrica do campo; registra o crescimento das aplicações e a concentração metodológica em tabelas de transformidade padronizadas.

**A4. Campbell, D.E.; Lu, H. (2024).** *Emergy and the rules of emergy accounting applied to calculate transformities and emergy ratios of six stocks and flows.* Frontiers in Energy Research 12: 1392634. DOI: 10.3389/fenrg.2024.1392634 ✓ (texto integral lido)
Reformula as regras da álgebra do emergy em termos de teoria de grafos e recomputa transformidades (ex.: vento ≈ 715 e 1.215 sej/J; água entre 302.900 e 1.440.000 sej/J, dependendo do caminho). Afirma explicitamente: "Emergy is not an observable state variable"; discute a emergy dinâmica, elogia o método de Le Corre & Truffet, mas **critica Tilley (2014, 2015)** por relaxar as restrições originais de Odum — mostra que o campo está dividido sobre o que conta como "contabilidade dinâmica" correta.

**A5. Ingwersen, W.; et al. (2010).** *Uncertainty characterization for emergy values.* Ecological Modelling 221(3): 445–450. DOI: 10.1016/j.ecolmodel.2009.10.032 ✓ (DOI extraído da lista de referências do artigo de Tilley 2015, verificada no Crossref)
Propõe caracterizar/incorporar incerteza nas avaliações de emergy. Mostra que os valores de transformidade não são constantes exatas mas grandezas com variância — base formal para tratar τ como variável, não parâmetro fixo.

**A6. Hudson, J.C.; et al. (2014).** *Assessment of uncertainty in emergy evaluations using Monte Carlo simulations.* Ecological Modelling 271: 52–62. DOI: 10.1016/j.ecolmodel.2013.05.018 ✓ (idem, via lista de referências de Tilley 2015)
Simulações de Monte Carlo em avaliações de emergy: propaga a incerteza das transformidades/entradas até os resultados. Junto com A5, legitima tratar τ com distribuições — pré-requisito estatístico para a comparação AIC/BIC da Q15.

### Bloco B — Transformidade dinâmica/endógena e emergy como análise de rede

**B1. Tilley, D. (2011).** *Dynamic accounting of emergy cycling.* Ecological Modelling 222(18): 3734–3742. DOI: 10.1016/j.ecolmodel.2011.09.007 ✓
Desenvolve a "dynamic emergy accounting" (DEA) de Odum para contabilizar ciclagem de emergy em sistemas dinâmicos. É o artigo-base da série de Tilley; resumo autoral não disponível nas APIs (Elsevier) — **anotação baseada em título + citações secundárias verificadas (Campbell & Lu 2024)**.

**B2. Tilley, D. (2014).** *Exploration of Odum's dynamic emergy accounting rules for suggested refinements.* Ecological Modelling 279: 36–44. DOI: 10.1016/j.ecolmodel.2014.01.031 ✓
Refina as equações de emergy dinâmica de Odum para torná-las simuláveis numericamente. Campbell & Lu (2024, verificados) consideram as mudanças de regra "not entirely consistent with the understanding of path-based emergy" — mas reconhecem resultados "reasonable and interesting". Documenta a disputa interna sobre regras dinâmicas.

**B3. Tilley, D. (2015).** *Transformity dynamics related to maximum power for improved emergy yield estimations.* Ecological Modelling 315: 96–107. DOI: 10.1016/j.ecolmodel.2014.10.035 ✓
**O precedente mais próximo de τ dinâmica.** Relaciona a dinâmica das transformidades ao princípio de máxima potência (empower máximo) para estimativas de rendimento (yield) melhores; aplica a sistemas reais (eletricidade fotovoltaica, produção de madeira). Confirmações do Crossref: mesmo volume 315 de Ecological Modelling do mesmo ano de Zarbá & Brown (B4). No artigo usa a ISAER Transformity Database (Tilley et al., 2012).

**B4. Zarbá, L.; Brown, M.T. (2015).** *Cycling emergy: computing emergy in trophic networks.* Ecological Modelling 315: 37–45. DOI: 10.1016/j.ecolmodel.2015.02.019 ✓ (texto integral lido)
Compara duas formas de calcular transformidades em redes tróficas: o método clássico (regras estáticas, feedbacks ignorados) e o "network method" (feedbacks incluídos). Resultado (abstract textual): "transformities and system emergy were significantly higher with the network method, and this increase affected the network compartments unevenly, altering their position in the emergy hierarchy". **Prova empírica direta de que a topologia/ciclagem da rede altera τ de forma diferencial entre nós** — exatamente o tipo de efeito que a L3 quer endogeneizar.

**B5. Li, L.; Lu, H.; Campbell, D.E.; Ren, H. (2010).** *Emergy algebra: improving matrix methods for calculating transformities.* Ecological Modelling 221(3): 411–422. DOI: 10.1016/j.ecolmodel.2009.10.015 ✓
Melhora os métodos matriciais (autovalor) de cálculo de transformidades. τ emerge como autofunção da matriz de transferências — uma versão "de uma vez só" (estática) do que a L3 quer tornar dinâmico.

**B6. Patterson, G. (2012).** *Are all processes equally efficient from an emergy perspective? Analysis of ecological and economic networks using matrix algebra methods.* Ecological Modelling 226: 77–91. DOI: 10.1016/j.ecolmodel.2011.11.016 ✓
Aplica álgebra matricial a redes ecológicas e econômicas para mostrar que a eficiência em emergy varia entre processos — contrariando a leitura ingênua de transformidades uniformes.

**B7. Patterson, G. (2014).** *Evaluation of matrix algebra methods for calculating transformities from ecological and economic network data.* Ecological Modelling 271: 72–82. DOI: 10.1016/j.ecolmodel.2013.03.011 ✓
Compara métodos matriciais de cálculo de transformidades a partir de dados de rede — referência padrão para decidir "qual" τ uma dada rede implica (método do autovalor, caminhos etc. dão valores diferentes).

**B8. Le Corre, J.; Truffet, D. (2012).** *Exact computation of emergy based on a mathematical reinterpretation of the rules of emergy algebra.* Ecological Modelling 223(4): 393–405. DOI: 10.1016/j.ecolmodel.2011.12.018 ✓ — e **(2015)** *Emergy paths computation from interconnected energy system diagram.* Ecological Modelling 310: 209–215. DOI: 10.1016/j.ecolmodel.2015.06.030 ✓
Reinterpretam as regras da álgebra do emergy em teoria de grafos e computam emergy/caminhos exatamente em diagramas interconectados. Base formal (não-linear, baseada em caminhos) mais rigorosa disponível para o modelo Y=(I−B)⁻¹e da L3; Campbell & Lu (2024) adotam linha semelhante.

**B9. Baral, A.; Bakshi, B.R. (2010).** *Emergy analysis using US economic input–output models and implications for policy and future research.* Ecological Modelling 221(15): 1807–1818. DOI: 10.1016/j.ecolmodel.2010.04.010 ✓
Embute emergy em modelos matriciais de insumo-produto econômico — mostrando que a álgebra de rede para τ escala a sistemas agregados. Complementar metodologicamente para o tensor K.

### Bloco C — Relação formal emergy × exergia/entropia e a crítica de não-aditividade

**C1. Sciubba, E. (2010).** *On the Second-Law inconsistency of Emergy Analysis.* Energy 35(9): 3696–3706. DOI: 10.1016/j.energy.2010.05.015 ✓
**A crítica mais dura dentro de janela 2010–2026:** a análise do emergy é inconsistente com a Segunda Lei, porque trata "trabalho equivalente solar" como grandeza contábil não aditiva termodynamicamente. Resumo autoral bloqueado pela Elsevier nas APIs — **anotação baseada no título verificado e na linha de argumentação consistente com Sciubba 2005 (C2), texto integral lido**.

**C2. Sciubba, E.; Ulgiati, S. (2005).** *Emergy and exergy analyses: Complementary methods or irreducible ideological options?* Energy 30(11): 1953–1988. DOI: 10.1016/j.energy.2004.08.003 ✓ (texto integral lido)
Diálogo crítico entre as duas escolas. Citações textuais verificadas: "(a) Transformities are not constant nor have they the same value for the same product everywhere…"; "(b) Emergy is not a point function…"; "Exergy is additive…". **É a fonte canônica da não-constância de τ e da não-aditividade do emergy.**

**C3. Hau, H.J.; Bakshi, B.R. (2004).** *Promise and problems of emergy analysis.* Ecological Modelling 178(1–2): 215–225. DOI: 10.1016/j.ecolmodel.2003.12.016 ✓ (texto integral lido)
Citações verificadas: "emergy analysis is equivalent to exergy analysis if the analysis boundary includes ecosystems"; a "lack of formal links between emergy and other thermodynamics quantities is a significant cause of skepticism". Oferece o resultado de equivalência formal que permite tratar emergy como análise de rede de exergia — base para formalizar B(τ) sem ferir a 2ª Lei.

**C4. Bastianoni, S.; Marchettini, N. (1997).** *Emergy/exergy ratio as a measure of the level of organization of systems.* Ecological Modelling 99(1): 33–40. DOI: 10.1016/S0304-3800(96)01920-5 ✓ — e **Bastianoni, S.; Facchini, A.; Susani, C.; Tiezzi, E. (2007).** *Emergy as a function of exergy.* Energy 32(7): 1158–1162. DOI: 10.1016/j.energy.2006.08.009 ✓
Programa de ligação formal: a razão emergy/exergia mede grau de organização, e emergy pode ser expressa como função da exergia. Responde a parte da exigência (c): a relação não é de igualdade, mas de funcionalidade — com implicações para a constância de τ.

**C5. Lazzaretto, L. (2009).** *A critical comparison between thermoeconomic and emergy analyses algebra.* Energy 34(12): 2196–2205. DOI: 10.1016/j.energy.2008.10.020 ✓
Compara as álgebras da termoeconomia (SUA) e do emergy, apontando onde as regras de transformidade não têm contraparte termodinâmica rigorosa.

**C6. Nielsen, S.N.; Müller, F.; Marques, J.C.; Bastianoni, S.; Jørgensen, S.E. (2020).** *Thermodynamics in Ecology — An Introductory Review.* Entropy 22(7): 820. DOI: 10.3390/e22080820 ✓
Revisão didática (acesso aberto) das abordagens termodinâmicas em ecologia, incluindo emergy e exergia — boa porta de entrada e referência de estado da arte em 2020.

### Notas sobre os nomes solicitados explicitamente

- **Giampietro** — o texto canônico de crítica que localizei é um **memo não publicado** (literatura cinzenta): Giampietro, M. (março/2000), *"De Emergyarum Natura / All I wanted to say about emergy analysis"*, 123 p., hospedado pela UNICAMP (`https://www.unicamp.br/fea/ortega/extensao/EmergyNature-Memo.pdf`; texto integral extraído e conferido). Citações verificadas: "you cannot do different things using the same graph and using a single given set of fixed transformities"; "such a thing (= 'the right transformity to be listed in the book…') simply does not exist… or work with 'changing transformities'". **Não encontrei artigo de Giampietro revisado por pares (2010–2026) sobre emergy** — se a linha L3 precisar citá-lo revisado por pares, isso precisa de busca adicional (ex.: ScienceDirect, ResearchGate).
- **Sulligoi** — **não encontrei** nenhuma publicação de emergy/transformidade de autoria Sulligoi (buscas Crossref e DuckDuckGo). Sulligoi publica sobre estabilidade de microgrids/sistemas de potência, não sobre emergy, até onde esta busca alcançou. Se a referência vem de uma fonte específica do programa, favor indicar o contexto para nova busca.
- **Brandt-Williams** — **não é crítica**: é autora de dados/aplicações de emergy (Handbook of Emergy Evaluation, Folio #4 — Emergy of Florida Agriculture, Center for Environmental Policy/UF, 2001/2002, sem DOI; e artigos de aplicação como Environmental Monitoring and Assessment 2012, DOI 10.1007/s10661-012-2640-y ✓). Aparece também como coautora do capítulo de anais "Emternalities — theory and assessment" (Pillet, Maradan, Zingg & Brandt-Williams, in: Brown, M.T. (Ed.), *Emergy Synthesis*, Proc. 1st Biennial Emergy Analysis Research Conference, 2001, pp. 39–51, sem DOI).
- **Pillet** — **não é crítico**: Pillet, G. (2004), *Emternalities as counterpart to economic externalities …!*, Ecological Modelling 178(1–2): 183–187, DOI: 10.1016/j.ecolmodel.2003.12.030 ✓ (edição especial "Through the macroscope: the legacy of H.T. Odum", eds. Brown & Hall). É aplicação de emergy à agricultura suíça ("emternalidades"). O memo de Giampietro (2000) revisa criticamente o trabalho de Pillet — ou seja, Pillet entra na controvérsia como **alvo** das críticas de Giampietro, não como autor delas.

### Complementares verificados (sem anotação completa)

- Brown, M.T.; Ulgiati, S. (2010). *Updated evaluation of exergy and emergy driving the geobiosphere and industrial systems.* Ecological Modelling 221(16): 2501–2508. DOI: 10.1016/j.ecolmodel.2010.06.027 ✓ (revisão de valores de referência → τ "de referência" mudou entre 2004 e 2010).
- Brown, M.T.; Campbell, D.E.; Ulgiati, S.; De Vilbiss, C.; Franzese, P. (2016). *The geobiosphere emergy baseline: A synthesis.* Ecological Modelling 339: 79–88... DOI: 10.1016/j.ecolmodel.2016.09.009 ✓ (mais uma revisão da baseline — a própria constante "universal" é revisada periodicamente).
- Li, L.; et al. (2011). *Methods for estimating the uncertainty in emergy table-form models.* Ecological Modelling 222(15): 2615–2622. DOI: 10.1016/j.ecolmodel.2011.04.023 ✓
- Tilley, D. (2006). *Dynamic emergy accounting for assessing the environmental benefits of subtropical wetland stormwater management systems.* Ecological Modelling 192(3–4): 352–361. DOI: 10.1016/j.ecolmodel.2005.07.034 ✓ (aplicação de DEA a série temporal — precedente de verificação empírica para Q8).
- Cohen, M.J. (2003). *Dynamic emergy simulation of soil genesis and techniques for estimating transformity confidence envelopes.* In: Emergy Synthesis 2 (anais, sem DOI — capítulo de proceedings; **não verificado nesta rodada além da citação na lista de referências de Tilley 2015**).
- Jørgensen, S.E. & Mejer, H. (1979/1981) e Mejer & Jørgensen (1981) — programa exergia↔transformidade; **conhecimento de memória, DOIs não verificados nesta rodada** (ver Crossref antes de citar: Ecological Modelling, vols. 7 e 13).

---

## 2. Síntese

**(i) Transformidade é constante empírica ou há debate?** **Há debate, e ele está longe de resolvido — a hipótese de constância não é aceita sem contestação.** Quatro frentes convergem:
1. *Crítica epistemológica* — Sciubba & Ulgiati (2005) e Sciubba (2010): transformidades não são constantes nem universais, e o emergy não é quantidade termodinâmica aditiva (não é função de estado); Giampietro (2000, memo): "you cannot do different things using the same graph and using a single given set of fixed transformities".
2. *Prática da própria escola de Odum* — as "constantes" são revistas periodicamente (Brown & Ulgiati 2004→2010; baseline geobiosfera 2016; recomputações de Campbell & Lu 2024 dão valores de vento/água que divergem de ordens de grandeza das tabelas clássicas). Constância aqui é convenção operacional, não resultado empírico.
3. *Incerteza quantificada* — envelopes de confiança (Cohen 2003), caracterização de incerteza (Ingwersen et al. 2010), Monte Carlo (Hudson et al. 2014), métodos para modelos tabela-forma (Li et al. 2011): τ é tratada como grandeza distribuída.
4. *Dependência da estrutura da rede* — Zarbá & Brown (2015) mostram que incluir ciclagem/feedbacks eleva significativamente as transformidades e **reordena a hierarquia emergy dos compartimentos**; Patterson (2012/2014), Li et al. (2010) e Le Corre & Truffet (2012/2015) mostram que o valor de τ depende do método (autovalor vs. caminhos vs. regras clássicas). Ou seja: τ é função do tratamento da rede.
O estado da arte (Gao et al. 2025) reconhece explicitamente "methodological disputes" e "insufficient dynamic modeling capabilities" como problemas abertos do campo em 2025.

**(ii) Existe precedente de "transformidade endógena"?** **Sim, em duas versões fracas; não na forma forte que a L3 propõe.**
- τ *dinâmica* (varia no tempo em simulações): Tilley (2011, 2014, 2015) — DEA e a relação τ↔máxima potência. É o precedente mais próximo.
- τ *derivada da estrutura da rede* (varia com topologia/ciclagem e método): Zarbá & Brown (2015), Li et al. (2010), Patterson (2012, 2014), Le Corre & Truffet (2012, 2015), Baral & Bakshi (2010).
- **Mas:** em todos esses trabalhos, τ é uma *saída* de uma contabilidade estática ou de uma simulação — não é um estado que realimenta os coeficientes de transferência B em laço fechado. A busca literal pela expressão "endogenous transformity" na literatura indexada retornou **zero resultados**. Portanto: **o laço fechado τ → B(τ) → W → C → B (Proposições 1–6 do plano da L3) não tem precedente localizado** — permanece uma contribuição nova e, ao mesmo tempo, uma questão genuinamente aberta. As principais armadilhas já mapeadas na literatura: (a) inconsistência de 2ª Lei se τ variar sem vínculo termodinâmico (Sciubba 2010; resposta parcial em Hau & Bakshi 2004 via equivalência com fronteira que inclui ecossistemas); (b) a própria comunidade dinâmica (Campbell & Lu 2024) diverge sobre as regras corretas — Tilley é criticado justamente por relaxar restrições —, então a L3 deve declarar explicitamente quais regras de contabilidade assume.

---

## 3. Mapeamento para as questões da L3 (P02)

| Questão | Veredito | Referências-chave e observação |
|---|---|---|
| **Q8a** — τ como operador dinâmico endógeno fechando τ→B(τ)→W→C→B | **Aberta (com forte motivação a favor)** | A favor da endogeneidade: Giampietro 2000 (constantes fixas inconsistentes com o mesmo grafo); Zarbá & Brown 2015 (a ciclagem da rede muda τ e a hierarquia); Tilley 2015 (τ dinâmica); Campbell & Lu 2024 (τ não é variável de estado observável → é derivada, logo endogeneizável por construção). Contra/obstáculo: Sciubba 2010 (2ª Lei), Campbell & Lu 2024 (crítica a Tilley). **Nenhum trabalho localizado fecha o laço — a questão é nova.** |
| **Q8b** — ρ(B+𝒟)<1 verificável em redes reais? | **Aberta (sem precedente)** | Não encontrei literatura emergy usando critério espectral de viabilidade/estabilidade. Parentes formais: Le Corre & Truffet 2012/2015 (grafos, exatidão); Patterson 2014 e Li et al. 2010 (métodos matriciais de τ); Tilley 2006 e Lee et al. 2014 (referência: simulações dinâmicas com séries reais). A verificabilidade empírica precisa ser estabelecida pela L3. |
| **Q9** — a adaptação é dinâmica gradiente (ligação a L1/máxima potência)? | **Parcialmente suportada; gradiente exato não demonstrado** | Suporte: Tilley 2015 liga explicitamente transformidade dynamics a maximum power (empower máximo); tradição Lotka 1922 / Odum 1988 citada pelo próprio Tilley 2015. Lacuna: ninguém demonstrou que τ→B(τ) deriva de potencial — e Sciubba 2010 sugere obstáculo termodinâmico a estrutura gradiente se τ variar livremente. O programa de Bastianoni & Marchettini 1997 / Bastianoni et al. 2007 (emergy/exergia como medida de organização) é o candidato natural para ancorar o potencial. |
| **Q10** — identificabilidade estatística do posto baixo do tensor K | **Aberta (ferramentas existem, precedente não)** | Não há precedente de fatoração de posto baixo sobre tensor de transformidade. Ferramentas adjacentes verificadas: Li et al. 2011 e Hudson et al. 2014 (incerteza/identificabilidade em modelos de tabela); Ingwersen et al. 2010 (caracterização de incerteza); Patterson 2014 (comparação de métodos matriciais parsimoniosos). |
| **Q15** — modelo K≠0 vence o linear sob AIC/BIC? | **Aberta e factível; lacuna metodológica clara** | Comparações de modelos em emergy existem (Patterson 2012/2014; Campbell & Lu 2024 comparam regras), e a propagação de incerteza está madura (Monte Carlo: Hudson et al. 2014), mas **AIC/BIC explícito em avaliação de transformidade não foi localizado** — a L5 preencheria lacuna real. Referência empírica do efeito esperado: Zarbá & Brown 2015 (o "modelo com feedback" muda τ significativamente e de forma desigual entre nós, exatamente o padrão que K≠0 capturaria frente ao linear). |

**Recomendação de citação para a L3:** as três citações de abertura mais fortes são (1) Sciubba & Ulgiati 2005 para a não-constância admitida de τ, (2) Zarbá & Brown 2015 para o efeito quantificado da rede sobre τ, e (3) Tilley 2015 para a τ dinâmica ligada à máxima potência — com Campbell & Lu 2024 como evidência de que o debate está vivo em 2024–2026.
