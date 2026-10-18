# 01 — Abordagens: famílias, vantagens, desvantagens, trade-offs

> **Documento 01** · 18/10/2026 · biblio-profundo. IDs de referência resolvem em `07-FONTES.md`.

## 1. Famílias de abordagem para o problema central (potência útil em redes adaptativas)

| # | Abordagem | O que afirma / entrega | Vantagens | Desvantagens / falhas documentadas | Trade-off principal | Linha do programa que a usa |
|---|---|---|---|---|---|---|
| A1 | **MPP como princípio de seleção** (Lotka → H.T. Odum → Hall) [M01, M02, M06] | quem converte mais potência útil por tempo prevalece | compatível com empirismo; não exige funcional de estado; sobrevive às críticas [M05] | exige hipótese de reinvestimento (H4) — não derivada; "grandeza" ambígua (Lotka = fluxo total) [M20] | generalidade × risco de circularidade | L2 (Q2, Q3) |
| A2 | **MPP como princípio variacional** (funcional cujo máximo recupera o MPP) | otimização de estado | linguagem de teorema; permite análise de sensibilidade | **refutado em geral**: não existe funcional universal [M05]; ótimo pode ser instável/atingível só parcialmente | rigor × fragilidade | L1 (o programa trocou A2 por A1+A3) |
| A3 | **MPP condicional/testável** (Gianinetti 2026; reformulação "energia livre acumulada") [M12] | MPP com restrições explícitas e alinhamento entre escalas | mais próximo da questão mestra; viabiliza testes empíricos | ainda sem protocolo consensual de $P_{use}$; "acumulação estável" é nova operationalização | proximidade empírica × imaturidade | L2–L5 |
| A4 | **MEP/MaxEnt** (Dewar, Martyushev; críticos Grinstein & Linsker, Dyke & Kleidon) [M13, M14, M42, M15] | estado estacionário de maior produção de entropia; via inferência entrópica | dedução formal forte; ponte MPP×MEPP | equivale a MPP **só sob igualdade de atividade 𝒜** (P01 Teorema 3); versões fortes falham em teias multicamada [M09]; MEP ≠ mínima entropia | poder dedutivo × condições artificiais | L2 (corolário do Teorema 3) |
| A5 | **Termodinâmica estocástica / TUR** (Barato–Seifert, Gingrich et al.) [T01, T02] | custo mínimo de dissipação por precisão de corrente; cotas inferiores verificáveis | condições enumeráveis e testáveis; topologia entra explicitamente no bound [T04, T05, X01]; ferramenta para Δ_hid [T22, T23] | **só cotas inferiores — não otimiza nem seleciona**; exige local detailed balance e Markov; violações conhecidas (inércia, relógios internos) [T09]; longe do equilíbrio a cota vinculante pode ser cinética [T12] | rigor termodinâmico × distância do ecossistema real | L2 (reenquadra H4), L4, L1 |
| A6 | **Emergy/transformidade** (escola de Odum; contabilidade de rede) [E09, E10, E11, E13] | τ = qualidade energética por caminho; empoderamento | linguagem nativa de redes tróficas com hierarquia; τ sensível à ciclagem (efeito medido) [E10] | τ não é grandeza aditiva nem função de estado [E17, E18]; não constante [E18, E24]; depende do método [E12, E13]; inconsistência de 2ª Lei se variar sem vínculo [E17] | integração energética total × rigor termodinâmico | L3, L5 |
| A7 | **ENA / índices de rede** (Finn, Ulanowicz) [N07, N35, M30] | painel {TST, A, C, Φ, FCI, …} replicável | campo maduro, ferramental livre (enaR), séries temporais publicadas | índices sensíveis a agregação/fronteira [N29, N30, N31]; nenhuma monotonia universal sustentada [M32]; revisões dos próprios índices (CCI) [N08] | padronização × sensibilidade a convenções | L5 (Q14) |
| A8 | **Eco-exergia com β ponderado** [N01, N04] | biomassa × informação do genoma como indicador de organização | correlata de sucessão; usada em modelos estruturalmente dinâmicos [N20] | β não medido; duas famílias (SWF × C-value) com **resultados opostos** [N06, N05]; errata no recálculo canônico [N21] | simplicidade × arbitrariedade maior do programa | L5 |
| A9 | **Agregação de modelos / lumpability** (Kemeny–Snell, Buchholz, Iwasa, MacKay) [N12, N13, N14, N15] | quando (e com que erro) se pode reduzir a escala preservando balanços | permite passar de 5–8 compartimentos a ecossistemas reais; limites formais de erro disponíveis [N16, N28] | lumpability exata raríssima [N15]; tradições ecológica e markoviana separadas [N14, N25]; concorrente direto do ORE-F | redução × perda de informação | L4 (Q11–Q13) |
| A10 | **Modelagem de ecossistemas com EwE/Ecopath** [G03, G08, G09] | modelos de balanço de massa calibrados, matrizes de fluxo $T_{ij}$ | fonte real de dados para $P_{use}$ e índices; séries de Ecosim para Q14 | depende de dados de campo e escolhas de agregação; unidades por rede variam | cobertura empírica × heterogeneidade | L5 (mitigação do risco L2: iniciar com Ecopath) |

## 2. Trade-offs transversais

| Eixo | Polo A | Polo B | Onde o programa se posiciona |
|---|---|---|---|
| Potência × eficiência | potência máxima (η≈1/2 no linear) [M02, P01 E-4.3] | eficiência máxima (Carnot) | **C1**: critérios distintos; incompatibilidade **derivada** (não postulada) por TUR/Shiraishi [T14, T15] |
| Potência × dissipação | maximizar dissipação (posição Schneider & Kay) [M36] | maximizar potência útil (Odum) | **C2**: balanço $P_{cap}=P_{use}+P_{maint}+P_{adapt}+D$; custo de responsividade limitado [T16] |
| Rigor × aplicabilidade | teoremas com hipóteses fortes (Markov, LDB, NESS) [T01, T08] | heurísticas calibráveis em dados [E09, N10] | protocolo: rotular tudo; hipóteses enumeradas e removidas uma a uma (L2-M2) |
| Resolução × informação | agregação fina (irreversibilidade observável detalhada) | agregação grossa (variáveis-macro) | ORE-F: certificar irreversibilidade oculta $\Delta_{hid}$ [T22, T23] |
| Consistência interna × consenso do campo | transformidade endógena (τ como estado) [E09, E10] | tabelas fixas de τ (prática dominante) [E04, E27] | L3 assume a endogeneidade **declarando as regras de contabilidade** — debate aberto [E04] |

## 3. Recomendação sintética

- **Nenhuma abordagem sozinha cobre a questão mestra.** A combinação com a menor sobreposição de riscos é: A3 (MPP condicional) + A5 (TUR como fronteira/restrição) + A7 (ENA para dados) + A9 (agregação com erro controlado), com A6/A8 como camada de qualidade energética **reportada em múltiplas convenções** (nunca em uma só).
- A abordagem A2 (variacional) foi corretamente abandonada como rota universal [M05]; permanece apenas como ferramenta local (L1), com dinâmica projetada e cone tangente.
