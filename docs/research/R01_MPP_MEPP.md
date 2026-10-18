# R01 — Pesquisa Bibliográfica: Testes Empíricos do MPP e Relação MPP × MEPP

> *Arquivo renomeado de `R01_PESQUISA_BIBLIOGRAFICA_MPP_MEPP.md` para `docs/research/R01_MPP_MEPP.md` (18/10/2026). Conteúdo inalterado.*
>
> **Documento R01** · 18/10/2026 · elaborado por subagente de pesquisa bibliográfica.
> Complementa `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` (linha de testes empíricos do MPP; questões Q1–Q7 e Q14) e `P01_COMPENDIO_EQUACOES.md` (Blocos 4, 5 e 6).
>
> **Método e limites de verificação:**
> - A ferramenta de busca integrada (`websearch`) estava **indisponível** (retornou zero resultados para todas as consultas). A pesquisa foi feita por `webfetch` direto em: **CrossRef API** (metadados e DOI), **OpenAlex** (resumos), **Semantic Scholar** (resumos/tldr) e **DuckDuckGo HTML** (busca aberta).
> - **DOI = verificado no CrossRef em 18/10/2026**, salvo indicação em contrário.
> - Resumos marcados com "(resumo reconstruído)" vieram do índice invertido do OpenAlex; "tldr" do Semantic Scholar é sumário gerado por IA — usado com cautela e sinalizado.
> - Itens não localizados estão explicitamente marcados. Nenhuma referência foi inventada.

---

## 0. Três advertências sobre as citações do briefing

1. **"Odum 1969"** = **Eugene P.** Odum, *The Strategy of Ecosystem Development*, Science 164(3877):262–270 (1969), DOI 10.1126/science.164.3877.262. É E.P. Odum, não H.T. Odum. Os artigos de H.T. Odum sobre MPP são: 1955 (com Pinkerton), 1983 (rebuttal), 1988 (Science) e 1995 (Oecologia).
2. **"Odum 1983"** = H.T. Odum, *Maximum power and efficiency: A rebuttal*, Ecological Modelling 20(1-2):71–82, DOI 10.1016/0304-3800(83)90032-7 (grafia original: "rebutttal"). O alvo exato da réplica **não foi identificado** nesta pesquisa — conferir no original (é anterior à polêmica Månsson & McGlade, de 1993).
3. **"Leopold & Milliman 1965" NÃO EXISTE** — nem no CrossRef nem em busca web aberta (DuckDuckGo: zero resultados para "Leopold" "Milliman" 1965). Não usar. Substitutos verificados: **Leopold & Maddock 1953** (USGS Professional Paper 252, sem DOI) e **Yang, Song & Woldenberg 1981** (DOI 10.1029/WR017i004p01014).

---

## 1. Referências principais (15)

### Clássicos fundadores

**R1.** LOTKA, A. J. (1922). *Contribution to the Energetics of Evolution*. **Proceedings of the National Academy of Sciences** 8(6):147–151. DOI: **10.1073/pnas.8.6.147** (verificado).
> Enuncia a hipótese de que sistemas vivos evoluem no sentido de captar e converter o máximo de energia em fluxo ("maximum energy flux"), por generalização do argumento de seleção natural. Método: ensaio teórico, sem teste. Companheiro: *Natural Selection as a Physical Principle* (DOI 10.1073/pnas.8.6.151). Nota para o programa: Sciubba (2011, R11) argumenta que Lotka maximizava **fluxo total**, não "potência útil" no sentido de Odum — a "grandeza" do MPP não é única.

**R2.** ODUM, H. T.; PINKERTON, R. C. (1955). *Time's Speed Regulator: the Optimum Efficiency for Maximum Power Output in Physical and Biological Systems*. **American Scientist** 43(2):331–343. DOI: **10.2307/27826618** (verificado; algumas fontes citam p. 321 como início — variante a conferir).
> Origem do nome "máxima potência": existe um trade-off eficiência × velocidade de conversão, e a potência útil máxima ocorre em eficiência intermediária (≈1/2 no regime linear) — o "casamento de impedâncias" do P01 E-4.3. Método: modelo analítico (máquina de Atwood) + analogias biológicas; **não é evidência empírica**.

**R3.** ODUM, E. P. (1969). *The Strategy of Ecosystem Development*. **Science** 164(3877):262–270. DOI: **10.1126/science.164.3877.262** (verificado).
> Compila 24 atributos da sucessão ecológica, entre eles o aumento da razão produção bruta/manutenção e do desenvolvimento em direção a maiores fluxos de energia — a formulação observacional clássica da "hipótese do desenvolvimento" coerente com o MPP. Método: revisão/compilação de estudos de sucessão; é **gerador de hipóteses**, não teste formal (as séries temporais exigidas em Q14 vêm depois).

**R4.** ODUM, H. T. (1983). *Maximum power and efficiency: A rebuttal*. **Ecological Modelling** 20(1-2):71–82. DOI: **10.1016/0304-3800(83)90032-7** (verificado).
> Réplica de Odum à crítica de que o MPP maximizaria dissipação, e não potência útil, e de que máxima eficiência seria o critério correto. Método: argumentação conceitual e exemplos. É o documento em que a distinção **potência × eficiência** (P01 E-4.1) é defendida explicitamente pelo próprio autor.

### A controvérsia MPP (1993–2011)

**R5.** MÅNSSON, B.-Å.; MCGLADE, J. M. (1993). *Ecology, thermodynamics and H.T. Odum's conjectures*. **Oecologia** 93(4):582–590 (faixa final a conferir). DOI: **10.1007/BF00328969** (verificado).
> Mostra que as conjecturas de Odum não se sustentam como princípio variacional geral: não existe, para sistemas ecológicos arbitrários, um funcional cujo máximo recupere o MPP, e há contraexemplos. É exatamente a referência que o P02 §6 usa para excluir a versão universal do princípio. Método: análise matemática. **A tríade da polêmica:** Patten (1993, DOI 10.1007/BF00321003) e a réplica final de Odum (1995, *Energy systems concepts and self-organization: a rebuttal*, Oecologia 104(4):518, DOI 10.1007/BF00341350).

**R6.** HALL, C. A. S. (2004). *The continuing importance of maximum power*. **Ecological Modelling** 177(1-2):5–13 (faixa a conferir). DOI: **10.1016/j.ecolmodel.2004.03.003** (verificado).
> Defesa do MPP na chave correta: como **princípio de seleção** (quem converte mais potência útil por unidade de tempo prevalece), não como princípio variacional de estado. Revisa a genealogia Lotka → Odum & Pinkerton e responde às críticas de Månsson & McGlade. Método: revisão/ensaio com exemplos. Resumo não recuperado (Elsevier fechado) — conferir.

### Testes empíricos e observacionais do MPP

**R7.** CAI, T. T.; MONTAGUE, C. L.; DAVIS, J. S. (2006). *The maximum power principle: An empirical investigation*. **Ecological Modelling** 190(3-4):317–335. DOI: **10.1016/j.ecolmodel.2005.04.022** (verificado).
> Investiga o MPP em microecossistemas aquáticos experimentais (cianobactérias/Microcystis sob gradientes de luz, CO₂ e nutrientes), testando se sistemas que se desenvolvem aumentam a aquisição de potência e se a seleção ecológica reforça variantes de maior potência. Método: microcosmos experimentais + análise estatística. **Ressalva:** resumo oficial não recuperado (Elsevier fechado); a descrição baseia-se em metadados, lista de referências e em um sumário gerado por IA (Semantic Scholar tldr) — **conferir no original** antes de citar resultado específico.

**R8.** DELONG, J. P. (2008). *The maximum power principle predicts the outcomes of two-species competition experiments*. **Oikos** 117(9):1329–1336. DOI: **10.1111/j.0030-1299.2008.16832.x** (verificado; resumo reconstruído no OpenAlex).
> Reanálise dos experimentos clássicos de competição de duas espécies de Gause, Vandermeer e Fox & Morin (microcosmos de protistas heterotróficos), com "gráficos de estado metabólico". Resultado: as espécies vencedoras foram **preditas a priori** por serem as de maior potência quando isoladas; estados de coexistência tinham potência comunitária maior que qualquer monocultura; **em 10/10 tentativas o estado final foi o de máxima potência** entre as opções disponíveis. É o teste empírico mais limpo do MPP na literatura.

**R9.** MEYSMAN, F. J. R.; BRUERS, S. (2010). *Ecosystem functioning and maximum entropy production: a quantitative test of hypotheses*. **Philosophical Transactions of the Royal Society B** 365(1545):1405–1416. DOI: **10.1098/rstb.2009.0300** (verificado; resumo reconstruído no OpenAlex).
> Testa quantitativamente três hipóteses de produção de entropia em modelos de teia trófica: (a) sistemas vivos produzem mais entropia que o estado abiótico — **confirmada em todas as teias testadas**; (b) seleção de estado (o estável de maior produção de entropia é o selecionado) e (c) resposta ao gradiente (nova força ⇒ nova produção de entropia maior) — **quebram-se quando a teia tem mais de um nível trófico**. É o resultado mais importante para a relação MPP × MEPP: a versão fraca sobrevive, a forte não é válida em redes multicamada.

**R10.** LI, L.; LU, H.; TILLEY, D. R.; REN, H.; SHEN, W. (2013). *The maximum empower principle: an invisible hand controlling the self-organizing development of forest plantations in south China*. **Ecological Indicators** 29:278–292. DOI: **10.1016/j.ecolind.2012.12.033** (verificado).
> Testa o princípio do máximo **empower** (potência de emergia, sej/ano) no desenvolvimento auto-organizado de plantios florestais no sul da China, por contabilidade de emergia em estágios de desenvolvimento; argumenta que o empower cresce e direciona a auto-organização. Método: estudo de caso com indicadores de rede/emergia. Ressalva herdada do P01 E-7.4: depende das transformidades (β), o maior ponto de arbitrariedade do programa emergia.

### Sínteses recentes e o estado da questão (2023–2026)

**R11.** HALL, C. A. S. et al. (2023). *Maximum power in evolution, ecology and economics*. **Philosophical Transactions of the Royal Society A** 381:20220290. DOI: **10.1098/rsta.2022.0290** (verificado; resumo reconstruído no OpenAlex).
> Síntese histórica Boltzmann → Lotka → Odum & Pinkerton, parte do dossiê "Thermodynamics 2.0". Reconhece explicitamente "considerável confusão na compreensão e aplicação" do MPP, tenta resolvê-la, dá exemplos de máxima potência em processos cotidianos e lista questões em aberto. Método: revisão/ensaio. Bom ponto de entrada para o estado da arte.

**R12.** GIANINETTI, A. (2026). *A Reappraisal of the Principle of Maximum Power*. **Ecologies** 7(1):29. DOI: **10.3390/ecologies7010029** (verificado; resumo oficial recuperado no CrossRef).
> Reenuncia o MPP com restrições explícitas (interações tróficas, competição) e troca "potência bruta" por **acumulação estável de energia livre** (biomassa útil; florestas investindo em madeira). Argumenta que, em horizonte longo, o MPP precisa estar alinhado entre escalas (espécie × ecossistema), porque uma espécie que degrada o ecossistema destrói a própria base de potência; o Antropoceno seria esse desalinhamento. Método: revisão teórica (não é teste), mas é a reformulação mais recente e mais próxima da questão mestra do P02 (potência × viabilidade).

### Vertente MEPP / MaxEnt

**R13.** DEWAR, R. C. (2003). *Information theory explanation of the fluctuation theorem, maximum entropy production and self-organized criticality in non-equilibrium stationary states*. **Journal of Physics A** 36:631–643. DOI: **10.1088/0305-4470/36/3/303** (verificado).
> Deriva MEP a partir de MaxEnt (Jaynes) para estados estacionários fora do equilíbrio: entre trajetórias candidatas com as mesmas restrições, a mais provável é a de maior taxa de produção de entropia. **É a ponte formal entre MPP e MEPP** — e é exatamente a condição que o P01 E-5.3 (Teorema 3, corolário) localiza com precisão: a equivalência vale **só quando a atividade 𝒜 é igual** entre os candidatos; se 𝒜 varia, a equivalência falha.

**R14.** MARTYUSHEV, L. M.; SELEZNEV, V. D. (2006). *Maximum entropy production principle in physics, chemistry and biology*. **Physics Reports** 426(1-2):1–45. DOI: **10.1016/j.physrep.2005.12.001** (verificado).
> Revisão-panorama do MEP na física, química e biologia, com base na entropia de trajetórias (versão de Ziegler do MEP) e em argumentos de inferência. Método: revisão teórica. É a referência-canônica de difusão do MEP — **não é revisão crítica**; usar com os contra-exemplos de R9 e R16.

**R15.** DYKE, J.; KLEIDON, A. (2010). *The Maximum Entropy Production Principle: Its Theoretical Foundations and Applications to the Earth System*. **Entropy** 12(3):613–640 (faixa a conferir). DOI: **10.3390/e12030613** (verificado; resumo reconstruído no OpenAlex).
> Reenquadra o MEP: ele funciona bem porque é um **procedimento de inferência** (melhor previsão disponível dada a informação), não uma nova lei física; portanto deve ser aplicado dentro da termodinâmica estabelecida, com equilíbrio local termodinâmico nas escalas apropriadas. Método: análise conceitual. Fundamental para o programa: separa "MEP-física" de "MEP-inferência" — o mesmo move que o P01 faz ao isolar a condição de igualdade de 𝒜.

---

## 2. Complementares verificados (resumo de uma linha; todos com DOI conferido)

**Vertente MPP:**
- ODUM, H. T. (1988). *Self-Organization, Transformity, and Information*. Science 242(4882):1132–1139. DOI 10.1126/science.242.4882.1132 — auto-organização + transformidade crescente ("empower"); base da linha L3/L5.
- ODUM, H. T. (1995). *Energy systems concepts and self-organization: a rebuttal*. Oecologia 104(4):518. DOI 10.1007/BF00341350 — réplica final de Odum a Månsson & McGlade.
- PATTEN, B. C. (1993). *Mansson and McGlade vs. H.T. Odum: a further clarification*. Oecologia. DOI 10.1007/BF00321003 — mediação da polêmica.
- PATTEN, B. C. (1995). *Network integration of ecological extremal principles: exergy, emergy, power, ascendency, and indirect effects*. Ecological Modelling 79:75–84. DOI 10.1016/0304-3800(94)00037-I — mostra que os princípios extremos são relacionados mas **não idênticos** (objeto central de L6-análogo conceitual).
- SCIUBBA, E. (2011). *What did Lotka really say? A critical reassessment of the "maximum power principle"*. Ecological Modelling 222(9):1347–1353. DOI 10.1016/j.ecolmodel.2011.02.002 — Lotka maximizava fluxo de energia; a leitura de "potência" é de Odum; reformulação conceitual.
- GLAZIER, D. S. (2024). *Power and Efficiency in Living Systems*. Sci 6(2):28. DOI 10.3390/sci6020028 — trade-off potência × eficiência em organismos; relevante para C1/Q3.
- JORDAN, C. F. (2016). *The Farm as a Thermodynamic System: Implications of the Maximum Power Principle*. BioPhysical Economics and Resource Quality. DOI 10.1007/s41247-016-0010-z — MPP aplicado a agroecossistemas.
- DOBRYNIN, D.; VAINCHTIN, D.; GHERARDI, M.; COLOMBO, V.; FRIDMAN, A. (2019). *Can the "Maximum Power Principle" Be Applied to Pulsed Dielectric Barrier Discharge?* IEEE Trans. Plasma Sci. DOI 10.1109/TPS.2019.2921939 — **fora da biologia**: descargas em plasma obedecem ao MPP quantitativamente (resumo reconstruído). Indica que o domínio de validade é "sistemas com fluxo de energia livre e limitação por taxa", não "vida".
- BRAAKMAN, R. et al. (2017). *Metabolic Evolution and the Self-Organization of Ecosystems*. PNAS 114(31):E3091–E3100. DOI 10.1073/pnas.1619573114 — evolução metabólica experimental + auto-organização de ecossistemas microbianos; apoio indireto a Q2/Q14.
- SWENSON, S. (2000). *Artificial ecosystem selection*. PNAS 97:9110. DOI 10.1073/pnas.150237597 — experimento de "seleção de ecossistema" (raro teste de seleção no nível ecossistema).
- MCWHIRTER, T. (2025). *Maximum Power and its Philosophical Roots*. SpringerBriefs in Energy. DOI 10.1007/978-3-031-80622-3 (capítulos: _2 raízes históricas; _3 "Lotka's Principle of Maximum Energy Flux"; _4 "Howard Odum and the Evolution of the Maximum Power Principle") — monografia recente sobre a genealogia conceitual.
- ABEL, T. (2025). *Howard T. Odum's Contributions to Evolutionary Theory*. Ecological Modelling 509:111263. DOI 10.1016/j.ecolmodel.2025.111263 — releitura evolutiva do MPP odumiano (dossiê 2025).
- BROWN, M. T. et al. (2025). *Biosphere Dynamic Empower: Howard T. Odum's Contributions to Open Systems Thermodynamics*. Ecological Modelling 509:111250. DOI 10.1016/j.ecolmodel.2025.111250 — empower dinâmico da biosfera.
- VERMEIJ, G. J. (2023). *The Evolution of Power: A New Understanding of the History of Life*. Princeton University Press. DOI 10.1515/9780691250397 — evolução centrada em "poder" (não confundir com MPP; é posição convergente).

**Redes, resiliência e índices (para Q6/Q14, linha L5):**
- ULANOWICZ, R. E. (1998). *Network Orientors: ... why Ecosystems may Exhibit a Propensity to Increase in Ascendency*. Springer. DOI 10.1007/978-3-642-58769-6_11 — ascendência × sobrecarga (overhead) = comutação poder × resiliência.
- ULANOWICZ, R. E.; GOERNER, S. J.; LIETAER, B.; GOMEZ, R. (2009). *Quantifying sustainability: Resilience, efficiency and the return of information theory*. Ecological Complexity 6(1). DOI 10.1016/j.ecocom.2008.10.005 — quantificação do trade-off (candidato direto à fronteira de Pareto de Q6).
- PATRÍCIO, J.; ULANOWICZ, R.; PARDAL, M.; MARQUES, J. C. (2004). *Ascendency as an ecological indicator: a case study of estuarine pulse eutrophication*. Estuarine, Coastal and Shelf Science. DOI 10.1016/j.ecss.2003.11.017 — série temporal real: ascendência **não** cresce monotonicamente sob perturbação (contra-exemplo empírico para Q14).
- JØRGENSEN, S. E.; ULANOWICZ, R. (2009). *Network calculations and ascendency based on eco-exergy*. Ecological Modelling 220. DOI 10.1016/j.ecolmodel.2009.04.032 — índices sobre eco-exergia.
- FATH, B. D. et al. (2001). *Complementarity of ecological goal functions*. J. Theor. Biol. 208:493. DOI 10.1006/jtbi.2000.2234 — funções-objetivo ecológicas (exergia, ascendência etc.) tendem a convergir; relevante para "são equivalentes?".
- NIELSEN, S. N.; JØRGENSEN, S. E. (2000). *On the consistency between thermodynamical and network approaches to ecosystems*. Ecological Modelling 132:23. DOI 10.1016/S0304-3800(00)00302-1.
- SCHNEIDER, E. D.; KAY, J. J. (1994). *Life as a manifestation of the second law of thermodynamics*. Math. Comput. Model. 19(6-8):25–48. DOI 10.1016/0895-7177(94)90188-0 — posição concorrente: ecossistemas maximizam **degradação de gradientes** (quase oposta ao MPP).

**Vertente MEPP:**
- OZAWA, H.; OHMURA, A.; LORENZ, R. D.; PUJOL, T. (2003). *The second law of thermodynamics and the global climate system: a review of the maximum entropy production principle*. **Reviews of Geophysics** 41(4):1017. DOI 10.1029/2002RG000113 — revisão do MEP aplicado ao clima; a radiação emitida pela Terra é consistentemente próxima das estimativas MEP.
- KLEIDON, A.; MALHI, Y.; COX, P. M. (2010). *Maximum entropy production in environmental and ecological systems*. Phil. Trans. R. Soc. B 365(1545):1297–1302. DOI 10.1098/rstb.2010.0018 — editorial do dossiê MEP; reconhece tanto potencial quanto "limitações e restrições" do MEP.
- KLEIDON, A. (2009). *Nonequilibrium thermodynamics and maximum entropy production in the Earth system*. Naturwissenschaften. DOI 10.1007/s00114-009-0509-x.
- SCHYMANSKI, S. J.; KLEIDON, A.; STIEGLITZ, T.; NARULA, J. (2010). *Maximum entropy production allows a simple representation of heterogeneity in semiarid ecosystems*. Phil. Trans. R. Soc. B. DOI 10.1098/rstb.2009.0309 — MEP como condição de contorno em modelos de superfície terrestre (otimização estomática).
- BRUERS, S. (2007). *A discussion on maximum entropy production and information theory*. J. Phys. A 40:7441. DOI 10.1088/1751-8113/40/27/003 — derivacões MaxEnt→MEP: quase sempre exigem hipóteses extras.
- GRINSTEIN, G.; LINSKER, R. (2007). *Comments on a derivation and application of the 'maximum entropy production' principle*. J. Phys. A 40(31):9717. DOI 10.1088/1751-8113/40/31/N01 — **crítica central**: a derivação proposta não implica MEP; confirma a condição de igualdade de atividade do P01.
- VIRGO, N. (2010). *From Maximum Entropy to Maximum Entropy Production: A New Approach*. Entropy 12(1):107. DOI 10.3390/e12010107 — rota alternativa parcial.
- MEYSMAN, F. J. R.; BRUERS, S. (2007). *A thermodynamic perspective on food webs: quantifying entropy production within detrital-based ecosystems*. J. Theor. Biol. 249(1):124. DOI 10.1016/j.jtbi.2007.07.015 — quantifica produção de entropia em food webs (relacionado a Q12 do P02).
- BEZRYADIN, A.; KOUNTZ, E. (2016). *Training Concept, Evolution Time, and the Maximum Entropy Production Principle*. Entropy 18(4):145. DOI 10.3390/e18040145 — teste experimental em redes adaptativas em evolução.
- DELI, E. (2025). *Population and Entropy Fluctuations in Ecology: Reconciling the Maximum Power Principle and Prigogine's Minimum Entropy Production Theory*. **preprint** Authorea. DOI 10.22541/au.173686697.76413058/v1 — pregresso **não revisado** que persegue exatamente a "dissolução do conflito Prigogine" do P01 E-4.4; conferir antes de citar como resultado.
- ABADI, N.; RUZZENENTI, F. (2023). *An Information-Theoretic Interpretation of the MEP Principle for Complex Networks*. **preprint** SSRN. DOI 10.2139/ssrn.4429174 — MEP em redes; não revisado.

**Geomorfologia fluvial (substituto do "Leopold & Milliman 1965"):**
- LEOPOLD, L. B.; MADDOCK, T. (1953). *The hydraulic geometry of stream channels and some physiographic implications*. USGS Professional Paper 252. Sem DOI; verificado em pubsgs/usgs.gov. — relações potência (largura, profundidade, velocidade × descarga) — a base empírica clássica de "rios se auto-organizam geometricamente".
- YANG, C. T.; SONG, C. C. S.; WOLDENBERG, M. J. (1981). *Hydraulic geometry and minimum rate of energy dissipation*. **Water Resources Research** 17(4):1014–1018. DOI **10.1029/WR017i004p01014** (verificado) — deriva a geometria hidráulica de Leopold & Maddock a partir de **mínima** taxa de dissipação de energia. **Atenção para o programa:** em rios o princípio empírico histórico é de *mínima* dissipação, o oposto do MEP — contra-exemplo didático para a universalização.

---

## 3. Síntese: status empírico do MPP

A literatura **não** sustenta o MPP como lei universal, mas **sustenta** uma versão condicional e bem delimitada. O padrão dos testes positivos é notavelmente coerente: em **todos** eles o sistema é aberto, recebe fluxo livre de energia sustentado e a grandeza medida é uma **taxa de conversão útil** (metabolismo/biomassa por unidade de tempo em DeLong 2008; aquisição de energia em Cai et al. 2006; empower em sej/ano em Li et al. 2013; energia de descarga em plasma em Dobrynin et al. 2019) — nunca a dissipação total. Isso valida empiricamente a decisão do P01 E-6.4 de distinguir $P_{use}$ de $D$, mas **não** fecha Q1: cada estudo operaacionaliza "potência" à sua maneira e não há protocolo consensual de medição (o que é, precisamente, o gargalo L2-M1). O teste mais forte é DeLong (2008): em 10/10 repetições de experimentos clássicos de competição, o estado final foi o de maior potência e os vencedores foram preditos a priori; porém é uma reanálise de microcosmos de protistas, com escala temporal curta e sem perturbação ambiental. Os contra-exemplos são igualmente concretos: Månsson & McGlade (1993) mostraram que não há princípio variacional geral que fundamente o MPP, e a posição de "máxima dissipação" (Schneider & Kay 1994) e os resultados de Meysman & Bruers (2010) mostram que critérios de maximização de dissipação/produção de entropia **falham em teias com mais de um nível trófico**. Sobre falsiabilidade: **como está enunciado universalmente, o MPP é falsificável e já foi falsificado** (é por isso que o P02 o substituiu pela questão mestra condicional). Nas versões que sobrevivem ele é (i) **teorema** no regime linear próximo ao equilíbrio (casamento de impedâncias, eficiência → 1/2; P01 E-4.3), e (ii) **argumento de seleção** longe do equilíbrio, que depende da hipótese de reinvestimento (H4) — e esta continua **aberta**: não foi derivada de balanços nem refutada, exatamente como o P02 declara na L2. A recente reappraisal de Gianinetti (2026) e a síntese de Hall et al. (2023) convergem para o mesmo move: reformular o princípio com restrições explícitas e com "acumulação estável de energia livre" em vez de potência bruta — ou seja, a comunidade está migrando para formulations condicionais do tipo que o P02 já adotou.

## 4. Síntese: relação MPP × MEPP

**Não são equivalentes, e não há conflito formal — porque respondem perguntas diferentes, com fronteiras diferentes.** O MPP (Lotka/Odum) pergunta qual **projeto ou carga é selecionado** quando o que se extrai é trabalho útil; o MEP (Ziegler/Prigogine; revivido por Dewar) pergunta qual **estado estacionário** maximiza a produção **total** de entropia sob restrições. No regime linear os dois ótimos diferem por um fator fixo (P01 E-4.4: $X_2^\star=\tfrac12 X_2^\sigma$), e o "conflito Odum × Prigogine" dissolve-se ao especificar fronteira e carga — a mesma conclusão que o P01 E-4.4 chega, e que um preprint de 2025 (Deli) persegue explicitamente. Há um terceiro objeto frequentemente confundido com os dois: o princípio de **mínima** produção de entropia de Prigogine perto do equilíbrio, que é teorema no regime linear; MEP é a extrapolação longe do equilíbrio e essa extrapolação não é teorema. A ponte formal moderna é a rota MaxEnt: Dewar (2003) deriva MEP por inferência entrópica, mas — como o Teorema 3 e seu corolário do P01 já isolam — a equivalência entre minimizar a ação e maximizar a dissipação só vale **entre trajetórias de mesma atividade $\mathcal A$**; Grinstein & Linsker (2007) demonstraram que a derivação proposta não implica MEP, e Dyke & Kleidon (2010) concluem que o MEP funciona bem porque é um **procedimento de inferência**, não uma nova lei. Empiricamente, o padrão de Meysman & Bruers (2010) é o diagnóstico mais limpo: a versão fraca de MEP (sistemas vivos dissipam mais que o estado abiótico) sobrevive em todas as teias testadas; as versões fortes (seleção do estado de maior produção de entropia; resposta ao gradiente) **falham** em redes multicamada. No clima, MEP é heurística produtiva mas não lei (Ozawa et al. 2003; Kleidon 2009; Schymanski et al. 2010). **Autores-chave por lado:** pró-MEP — Dewar, Martyushev & Seleznev, Kleidon, Swenson (com Jaynes como raiz); pró-MPP — H.T. Odum, Hall, Brown & Ulgiati (emergia), Gianinetti; críticos de ambos — Månsson & McGlade, Grinstein & Linsker, Meysman & Bruers; posição concorrente — Schneider & Kay (máxima degradação de gradientes); sintetizadores — Patten (1995), Fath et al. (2001), Ulanowicz (ascendência × sobrecarga). Consequência prática: o P02 está alinhado com a literatura ao excluir o MEP universal (§6) e ao exigir que $\mathcal{J}$ use $P_{use}$ mensurável em vez de dissipação — e a literatura recente (Dyke & Kleidon; Meysman & Bruers) **reforça** essa escolha, em vez de ameaçá-la.

## 5. Mapeamento referência × questões (Q1–Q7 da linha L1/núcleo + Q14)

> Observação: no P02, "L1" é o núcleo teórico OTRA-V (Q4–Q7) e a ancoragem empírica é L5 (Q14); o briefing chamou de "L1" a linha de testes empíricos. Mapeio Q1–Q7 (Bloco I + II, "Q1 e vizinhas") e Q14, por ser a questão empírica mais diretamente endereçável.

| Questão | Referências que a endereçam | Veredicto da literatura |
|---|---|---|
| **Q1** — existe $P_{use}$ mensurável, distinta de $D$, $P_{maint}$, $P_{adapt}$? | R8 DeLong (metabolismo medido), R7 Cai (aquisição de energia), R10 Li (empower), R6 Hall (definição conceitual), R15 Dyke & Kleidon (alerta: dissipação ≠ potência útil), R11 Hall et al. 2023 (confusão reconhecida) | **Aberta.** Há protocolos candidatos e resultados positivos, mas nenhuma operacionalização distingue simultaneamente manutenção, adaptação e dissipação. Q1 segue sendo o gargalo. |
| **Q2** — H4 pode ser derivada de balanços? | R1 Lotka (seleção sobre fluxo), R6 Hall (seleção sobre potência), R11 Sciubba (a grandeza de Lotka é outra), R8 DeLong (apoio indireto à seleção por potência), R5 Månsson & McGlade (sem hipótese de reinvestimento, não há princípio) | **Aberta.** A derivação de H4 é exatamente o que falta; a literatura confirma que a hipótese é necessária, não que é verdadeira. |
| **Q3** — condições exatas de validade do MPP (rendimento × taxa)? | R5 Månsson & McGlade (contra-exemplos), R4 Odum 1983 e Odum 1995 (réplicas), R6 Hall (versão seleção), R12 Gianinetti (estabilidade como restrição), Glazier 2024 (trade-off potência/eficiência), Dobrynin et al. 2019 (validade fora da biologia, quando a taxa limita) | **Refutada como lei universal; suportada como condicional.** A fronteira analítica (desigualdade em termos medíveis) exigida em Q3 **não existe publicada** — é contribuição original possível da L2-M3. |
| **Q4** — o funcional $\mathcal J$ garante $d\widehat{\mathcal J}/dt\ge0$ e convergência KKT? | Sem literatura direta. Análogos: Patten 1995 (princípios extremos não-coincidentes), R9 Meysman & Bruers (criteriologia sem restrições quebra-se em redes multicamada — motiva o cone tangente), Grmela (Onsager variational principle) | **Aberta.** Nenhum resultado publicado trata o funcional com os cinco termos. |
| **Q5** — o deslocamento $A^\star(\sigma)$ é de ordem $\sigma^2$? | Sem literatura direta localizada; Schymanski et al. 2010 (otimização sob restrição em modelo de superfície) é o análogo mais próximo | **Aberta (sem literatura direta).** A expansão em $\sigma^2$ do P01 E-10.8 não tem contraparte empírica publicada que eu tenha localizado. |
| **Q6** — existe fronteira de Pareto potência × resiliência; $\rho^\star(\sigma)$ crescente? | Ulanowicz 1998 e Ulanowicz et al. 2009 (ascendência × sobrecarga quantificada), Patrício et al. 2004 (série temporal de estuário: organização cai sob pulso de eutrofização), R12 Gianinetti (estabilidade × potência entre escalas), Schneider & Kay 1994 (posição de dissipação) | **Aberta, com suporte qualitativo ao trade-off.** A existência da comutação é amplamente aceita; a **forma funcional** $\rho^\star(\sigma)$ (H1 vs H0 vs H2) é desconhecida — nenhum trabalho estimou $\rho^\star$. |
| **Q7** — $\sigma_c^\star$; $A_P^\star \ne A_R^\star$? | R12 Gianinetti (potência sem estabilidade destrói a base de potência — conflito de escala), R5 Månsson & McGlade (o ponto de máxima potência pode ser inatingível/instável), E. P. Odum 1969 (predições de sucessão) | **Aberta.** Não há estimativa publicada de limiar crítico de perturbação maximizado sobre arquiteturas — o marco L1-M4 seria inédito. |
| **Q14** — $dA/dt>0$, $dTST/dt>0$, $dEx_{eco}/dt>0$ em séries temporais? | Patrício et al. 2004 (**contra-exemplo**: A não é monotônica), Li et al. 2013 (empower cresce em plantios em desenvolvimento), Braakman et al. 2017 (auto-organização metabólica), Jørgensen & Ulanowicz 2009 (índices eco-exergia), E. P. Odum 1969 (origem da hipótese), R9 Meysman & Bruers (tendências dissipativas não se generalizam) | **Refutada como monotonia; suportada como tendência condicional** a sucessão/distúrbio reversível. Exatamente o protocolo do L5-M3 ("com as condições de falha documentadas") está corretamente calibrado. |

---

### Resumo executivo (uma frase por frente)
- **Suporte empírico ao MPP:** existe e é real, mas só na forma condicional (sistemas abertos, taxa limitante, potência útil medida), nunca como lei universal.
- **MPP × MEPP:** perguntas diferentes, ótimos distintos por fator fixo no regime linear, sem conflito formal; a equivalência só vale sob igualdade de atividade (P01 Teorema 3) — que é onde a controvérsia inteira mora.
- **Ganhos diretos para o programa:** (i) Q1 permanece o gargalo — nenhuma literatura fornece protocolo consensual de $P_{use}$; (ii) Q3 pode virar teorema original (a fronteira analítica não foi publicada); (iii) Q5/Q7 não têm literatura — os marcos L1-M4/M5 são inéditos; (iv) Q14 tem contra-exemplos publicados, o que reforça o protocolo L5-M3.
