# 03 — Evidências e estudos (achado, método, limitação)

> **Documento 03** · 18/10/2026 · biblio-profundo. IDs → `07-FONTES.md`. Inclui o estado da arte 2024–2026 verificado nesta rodada (Crossref/OpenAlex, 18/10/2026).

## 1. Testes empíricos do MPP / MEP

| Estudo | Método | Achado central | Limitação | Serve para |
|---|---|---|---|---|
| Delong 2008 [M08] | reanálise de experimentos clássicos de 2 espécies (protistas; Gause, Vandermeer, Fox & Morin) com gráficos de estado metabólico | vencedores preditos *a priori* pela maior potência isolada; **10/10 estados finais = máxima potência** | microcosmos, escala curta, sem perturbação ambiental; reanálise | Q1, Q3, C3 |
| Cai et al. 2006 [M07] | microcosmos de cianobactérias sob gradientes de luz/CO₂/nutrientes | sistemas em desenvolvimento aumentam aquisição de potência | resumo oficial não recuperado (Elsevier); descrição base parcialmente em tldr de IA — **conferir antes de citar resultado específico** | Q1, Q14 |
| Li et al. 2013 [M10] | contabilidade de emergia em estágios de plantios florestais (Sul da China) | empower cresce e direciona a auto-organização | depende de tabelas de τ (arbitrariedade) [E18] | Q14, L3 |
| Meysman & Bruers 2010 [M09] | modelos de teia trófica; 3 hipóteses MEP testadas quantitativamente | vivos dissipam mais que o abiótico (todas as teias); seleção de estado e resposta ao gradiente **falham com >1 nível trófico** | modelos, não dados de campo | MPP×MEP (Q3, Q12) |
| Mårsson & McGlade 1993 [M05] | análise matemática | sem funcional variacional geral que fundamente o MPP; contraexemplos | — | exclusão da versão universal (P02 §6) |
| Dobrynin et al. 2019 [M23] | descargas em plasma de barreira dielétrica | MPP obedece quantitativamente **fora da biologia** | domínio físico muito diferente | domínio de validade = "fluxo + limitação por taxa" (Q3) |
| Swenson 2000 [M25] | experimento de seleção de ecossistemas | seleção no nível ecossistema (raro) | escala e replicação limitadas | Q2/Q14 (apoio indireto) |
| Braakman et al. 2017 [M24] | evolução metabólica experimental + ecossistemas microbianos | auto-organização de ecossistemas microbianos | sistema específico | Q2/Q14 |
| Glazier 2024 [M21] | revisão | trade-off potência × eficiência em organismos | nível de organismo | C1, Q3 |
| Patrício et al. 2004 [M32] | série temporal de estuário (eutrofização por pulso) | ascendência **não** cresce monotonicamente sob perturbação | caso de estudo | **contra-exemplo** para Q14 |
| Lu et al. 2015 [N06] | dois métodos de β lado a lado em 3 plantações | métodos podem implicar **resultados opostos**; Ex_eco sobe mas Ex_sp não mostra tendência | 3 sítios | Q14, mitigação de β |

## 2. TUR e termodinâmica estocástica

| Estudo | Método | Achado central | Limitação | Serve para |
|---|---|---|---|---|
| Song & Hyeon 2021 [T13] | revisão sistemática com métrica Q ≥ 2k_BT | processos biológicos operam perto de [S]≈K_M, Q **subótimo**; "semi-otimizados" | síntese de casos | refuta "bound ⇒ ótimo" |
| Marsland et al. 2019 [T17] | TUR em relógios bioquímicos | modelos reais ficam **ordens de grandeza** acima do ótimo | modelos computacionais | refuta "bound ⇒ ótimo"; testável em ecologia |
| Di Terlizzi & Baiesi 2019 [T12] | kinetic uncertainty; ilustração predador–presa irreversível | longe do equilíbrio a cota cinética domina a termodinâmica | ilustração, não ecossistema real | **alerta central para L2** |
| Pietzonka 2022 [T09] | construção explícita (relógio de pêndulo) | violação da TUR mesmo em equilíbrio | domínio subamortecido | condições negativas de validade |
| Dechant & Sasa 2021 [T07] | FRI + correlações; F₁-ATPase | TUR pode ser **saturada** longe do equilíbrio | biologia molecular | saturação = hipótese testável, não consequência |
| Kwon et al. 2024 [T15] | hierarquia de relações de trade-off (Langevin + Markov) | trade-off potência × eficiência é **consequência** da TUR estendida | formal; não ecológico | **deriva C1** (antes postulado) |
| Owen et al. 2020 [T16] | limites de resposta em NESS; sensing/proofreading | custo mínimo de responsividade | bioquímica | formaliza C_adapt (Q5/Q6) |
| Gingrich et al. 2017 [T22] / Bisker et al. 2017 [T23] | coarse-graining espacial; partição entropia observável/oculta | dissipação oculta é limitada inferiormente pela corrente grosseira | teoria | **Δ_hid** (Q12) |
| Tomé & de Oliveira 2025 [T25] | modelo estocástico predador–presa com alimentação unidirecional | taxas de produção de entropia coerentes com a dinâmica determinística | publicado em revista de física; ainda isolado | precedente para L2/L5 em redes |
| Utsumi 2024 [X01] | análise de rede para a TUR em estado estacionário | estrutura de rede na TUR estendida | física de reações | ponte TUR × topologia (L3) |
| Erdman et al. 2023 [T27] | reinforcement learning para fronteiras de Pareto potência×eficiência×flutuação | metodologia de fronteira multi-objetivo | biologia molecular | **metodologia transferível para L1-M3** |

## 3. Emergy / transformidade

| Estudo | Método | Achado central | Limitação | Serve para |
|---|---|---|---|---|
| Zarbá & Brown 2015 [E10] | método clássico × network method em redes tróficas | τ e emergy totais **significativamente maiores** com feedbacks; reordenação da hierarquia | duas convenções comparadas | efeito medido da topologia sobre τ (L3) |
| Campbell & Lu 2024 [E04] | reformulação em teoria de grafos; recomputação | "emergy não é estado observável"; vento/água divergem de ordens de grandeza das tabelas; crítica a Tilley | texto integral lido; posição de um grupo | estado do debate 2024 |
| Tilley 2015 [E09] | τ dinâmica ligada a maximum power | precedente de τ variando em simulação | τ como **saída**, não estado realimentado | L3 (precedente mais próximo) |
| Li et al. 2010 [E11]; Patterson 2014 [E13] | métodos matriciais (autovalor, caminhos) | τ depende do método escolhido | comparação de métodos | identificabilidade (Q10) |
| Ingwersen 2010 [E05]; Hudson 2014 [E06]; Li 2011 [E29] | incerteza / Monte Carlo em emergy | τ tem variância — legitimidade de tratá-la como distribuição | metodologia | pré-requisito estatístico de Q15 |
| Sciubba 2010 [E17]; Hau & Bakshi 2004 [E19]; Giampietro 2000 [E24] | crítica formal | inconsistência de 2ª Lei; possível equivalência com exergia se a fronteira incluir ecossistemas; "não se pode usar o mesmo grafo com transformidades fixas" | memo = literatura cinzenta | obstáculos a declarar na L3 |

## 4. Agregação e índices (âncora empírica da L4/L5)

| Estudo | Método | Achado central | Limitação | Serve para |
|---|---|---|---|---|
| MacKay & Robinson 2018 [N15] | teoria de agregação de fluxos Markov | lumpability exata **extremamente rara** | teoria | Q11 (refuta pretensão de exatidão) |
| Michel & Siegle 2025 [N16] | limites formais de erro para redução de estados | "erro controlável" vira desigualdade verificável | CS | ferramenta para Q11/Q13 |
| Iwasa et al. 1987 [N14] / 1989 [N25] | agregação perfeita/aproximada em ODEs | concorrente ecológico direto do ORE-F | sem vocabulário markoviano | matriz comparativa obrigatória (L4-M1) |
| Abarca-Arenas 2002 [N29]; Baird 2009 [N30]; de Jonge 2019 [N31] | redes finas × agregadas × balançadas | FCI/TST/A **mudam** com agregação e escala | — | **dados reais para calibrar Δ_hid** |
| Habedank et al. 2024 [N11] | ENA dinâmico (Bight Sylt-Römø) | séries de índices sob forçamento abiótico | região específica | Q14 (série temporal) |
| Hines et al. 2018 [N34] | análise de incerteza em ENA | inferências ENA precisam de propagação de incerteza | metodologia | L5 (pipeline) |
| Fonseca 2000 [N03]; Jørgensen et al. 2005 [N04]; Ludovisi 2009 [N05] | β por C-value; recálculos | β não é medida; duas famílias divergem | — | L5 (≥3 tabelas de β) |

## 5. Estado da arte 2024–2026 (busca verificada em 18/10/2026)

| Item | Status verificado | Nota |
|---|---|---|
| **MPP**: produção 2023–2026 com "maximum power principle" no título | **muito pequena** (5 resultados no OpenAlex desde 2023): McWhirter 2025 (monografia + 2 capítulos) [X05, M26], Gianinetti 2026 [M12], Deli 2025 (preprint) [M46, X03], Bettencourt 2024 (capítulo de coletânea) [X04] | não há vazio conceitual mas há **espaço**: nenhum trabalho 2024–2026 operationaliza $P_{use}$ nem deriva H4 |
| **TUR**: publicações 2023–2026 | intensas em física; em ecologia: Tomé & de Oliveira 2025 **publicado** (Braz J Phys) [T25] (antes preprint), Mohite & Rieger (não-recíproco; e termodinâmica/length 2026) [T26, X02], Utsumi 2024 (TUR de rede) [X01] | **ponte TUR × potência útil em rede trófica com balanço de manutenção permanece sem tratamento localizado** |
| **Kwon et al.** "hierarquia unificada de trade-offs" | **publicado**: Phys. Rev. E 110, 044131 (2024) [T15] | atualiza o R03 (antes "preprint a conferir") — fortalece a deriva de C1 |
| **Emergy 2024–2026** | Gao et al. 2025 (bibliometria) [E01]; Ulgiati et al. 2026 (revisão comemorativa) [E02]; Campbell & Lu 2024 [E04] | comunidade reconhece lacuna de **modelagem dinâmica** — janela para L3 |
| **ENA 2024–2026** | Flipbook-ENA (2024) [N11]; Linares 2025 (indicadores de exergia) [N23]; Ito 2026 (onda de calor) [N36] | campo ativo e compatível com o painel do P01 |

## 6. Síntese das evidências

1. **Suporte ao MPP é condicional e coerente**: nos testes positivos, o sistema é aberto, com fluxo livre sustentado e a grandeza medida é uma **taxa de conversão útil** — nunca dissipação total [M07, M08, M10, M23]. Isso valida a distinção $P_{use}$ × $D$ do P01, mas **não** fecha Q1.
2. **Os contra-exemplos são concretos** [M05, M09, M32, N06] — e é por isso que a versão condicional do P02 é a única defensável.
3. **"Bound ≠ ótimo" é empiricamente demonstrado duas vezes** [T13, T17] — qualquer inferência do tipo "TUR implica maximização" está refutada de antemão.
4. **Nenhuma das 18 questões do P02 foi respondida pela literatura existente**; 6 delas (Q3, Q5, Q7, Q10, Q13, Q15) não têm contraparte publicada localizada → potencial de originalidade concentrado exatamente ali.
