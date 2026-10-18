# 00 — Mapa do Projeto (base da revisão bibliográfica)

> **Documento 00** · consolidação bibliográfica · 18/10/2026 · agente *biblio-profundo*.
> Entradas: `P00_PROGRAMA-MESTRE.md`, `P01_COMPENDIO_EQUACOES.md` (sumário/blocos), `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` (integral) + relatórios **R01–R04** (ver `07-FONTES.md` para a proveniência de cada referência).
> Convenção de IDs: **M**xx = R01 (MPP/MEPP) · **E**xx = R02 (transformidade) · **T**xx = R03 (TUR) · **N**xx = R04 (exergia/ENA/lumpability) · **X**xx = novas nesta rodada · **G**xx = repositórios/ferramentas.

---

## 1. Problema

O programa busca uma **teoria matemática de sistemas ecológicos como redes adaptativas energéticas** — em que a topologia da rede é parte do estado — capaz de prever, sob condições explícitas, quando a auto-organização aumenta uma potência útil definida sem destruir viabilidade, diversidade e resiliência.

A formulação oficial (**questão mestra**, P02 §0):

> Sob quais condições uma rede ecológica aberta, sujeita a balanços de matéria, energia, manutenção, competição e perturbações, desenvolve uma dinâmica adaptativa que aumenta uma potência útil bem definida sem destruir viabilidade, diversidade e resiliência?

A mudança em relação ao MPP clássico é decisiva: em vez de princípio universal, busca-se um **teorema condicional de auto-organização energética**.

## 2. Hipótese implícita

| # | Hipótese | Status na revisão |
|---|---|---|
| **H4** | a taxa de crescimento de um "design" é proporcional à potência útil **reinvestida** (replicador) | **Aberta.** A literatura confirma que ela é *necessária* para derivar seleção por potência, não que é verdadeira [M05, M06, M01]. A rota TUR **não** a substitui: teoremas de flutuação dão fronteira de Pareto, não operador de seleção [T01, T14, T17]. Reenquadramento possível: H4 = "a seleção empurra o sistema para a fronteira de Pareto" (testável: Q observado vs. bound) [T13, T17]. |
| **C1–C5** | corolários (potência ≠ eficiência; potência ≠ dissipação; maximiza-se $\eta P/c$; estrutura é estado; potência × resiliência são otimizações distintas) | Suporte: C1 derivado formalmente por TUR/Shiraishi [T14, T15]; C2 com custo de responsividade [T16]; C3 por replicador derivado (interno, verificado); C4 com precedente apenas parcial (τ nunca é estado realimentado — ver `06-CRUZAMENTOS.md`); C5 com suporte qualitativo (ascendência × overhead) [M30, M31], forma funcional desconhecida. |
| **Condicionalidade** | MPP vale só em regime aberto, fluxo livre sustentado, taxa limitante, potência **útil** medida | Suporte empírico consistente [M07, M08, M10, M23]; refutado como universal [M05]; fronteira analítica (taxa × rendimento) **não publicada** → possível teorema original [Q3]. |

## 3. Escopo

| Eixo | Conteúdo |
|---|---|
| **Linhas** | L1 OTRA-V (núcleo) · L2 fundamentos ($P_{use}$, H4, validade do MPP) · L3 transformidade endógena · L4 mudança de escala/ORE-F · L5 ancoragem empírica · L6 limites formais |
| **Questões** | Q1–Q18 (Q1 = gargalo; Q3/Q13/Q14 = maior potencial de originalidade) |
| **Marcos** | 27 marcos com critério de aceitação (P02 §4) |
| **Corpus** | 3 teoremas verificados + Prop. 2 + derivação de H4 (otra.md §7); compêndio de ~110 equações (P01); verificação numérica 30/30 sem falhas (P03/P04) |
| **Base bibliográfica consolidada** | R01 (MPP×MEPP), R02 (transformidade), R03 (TUR), R04 (exergia/ENA/lumpability) + acréscimos verificados desta rodada (`07-FONTES.md`) |

## 4. Restrições (herdadas do P00/P02, aplicadas a toda a revisão)

1. **Nenhuma referência inventada.** DOI = verificado (Crossref/editora/arXiv/GitHub API), salvo marcação explícita.
2. **Confiança deduzida por procedência:** verificado em Crossref/editora/API de repositório = **alta**; depósito de referências de terceiro (lista de refs de outro artigo, tldr de IA, resumo reconstruído) = **média**; memória/não verificado/não localizado = **baixa**.
3. **Todo resultado recebe rótulo** (teorema / proposição sob hipóteses / numérico / conjectura / interpretação / metáfora). Nenhum achado bibliográfico é apresentado como prova do programa.
4. **Antes de alegar novidade:** matriz comparativa obrigatória (objeto/hipótese/teoremas/limitações/diferença-real) — em especial contra Iwasa 1987/1989, Buchholz 1994, MacKay 2018, Michel & Siegle 2025 (L4) [N14, N25, N13, N15, N16] e contra Gingrich–Rotskoff–Horowitz/Bisker (Δ_hid) [T22, T23].
5. **Advertências de citação corrigidas:** "Leopold & Milliman 1965" **não existe** (usar Leopold & Maddock 1953 [M48] ou Yang et al. 1981 [M49]); "Odum 1969" = **E.P.** Odum [M03]; Odum 1983 = H.T. Odum [M04]; L4/L5 invertidos em briefings antigos de subagentes (corrigido no R04).
6. **Exclusões:** indecidibilidade algorítmica (E1–E5), MPP universal, MEP universal, separação direta $T^1_2$ vs $T^2_2$ (P02 §6).
7. **IA fora da base de confiança** (P00 §7.6): referência não conferida e saída de solver nunca entram como evidência.

## 5. Perguntas-guia desta revisão

| # | Pergunta | Onde é respondida | Veredito curto |
|---|---|---|---|
| 1 | O MPP tem suporte empírico, e em que condições? | `03`, M-bloco | **Condicional sim; universal não** [M08, M05, M09] |
| 2 | Existe protocolo consensual de $P_{use}$ (Q1)? | `05`, `01` | **Não** — cada estudo operationaliza "potência" à sua maneira [M07, M08, M10] |
| 3 | TUR pode derivar H4 (Q2)? | `01`, `06` | **Não deriva; reenquadra** como fronteira de Pareto [T01, T14, T15] |
| 4 | Há estado da arte 2024–2026? | `03`, `08` | Sim, mas **pequeno e disperso**: McWhirter 2025 [X05], Gianinetti 2026 [M12], Kwon 2024 [T15], Tomé & de Oliveira 2025 [T25] |
| 5 | τ endógena tem precedente? | `06`, E-bloco | **Precedentes fracos** (Tilley; Zarbá & Brown); laço fechado **não localizado** [E09, E10] |
| 6 | β_i é consensuado? | `05`, `03` | **Não** — SWF × C-value podem **inverter conclusões** [N06, N05] |
| 7 | Lumpability exata é viável (Q11)? | `02`, `05` | **Raríssima**; campo migrou para limites formais de erro [N15, N16] |
| 8 | Quais dados/ferramentas reais existem? | `04` | enaR (GitHub), Rpath/EcoState/Ecobase (EwE); **"Food Web Challenge", "BioTherm" e pacote `emergy` não localizados** [G01, G03, G08–G14] |

## 6. Inventário das fontes desta consolidação

| Fonte | Caminho | Papel | Refs. únicas |
|---|---|---|---|
| `P00_PROGRAMA-MESTRE.md` | raiz | estado do corpus, lacunas, regras | — |
| `P01_COMPENDIO_EQUACOES.md` | raiz | ~110 equações, blocos 1–13, rótulos [T]/[D]/[H]/[C]/[N]/[A] | — |
| `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` | raiz | Q1–Q18, L1–L6, 27 marcos | — |
| `R01_MPP_MEPP.md` | `docs/research/` | testes empíricos do MPP, MPP×MEPP | 49 (M01–M49) |
| `R02_TRANSFORMIDADE_ENDOGENA.md` | `docs/research/` | emergy/τ, τ dinâmica, emergy×exergia | 33 (E01–E33) |
| `R03_TUR_FLUTUACAO.md` | `docs/research/` | TUR/teoremas de flutuação, custo da precisão | 32 (T01–T32) |
| `R04_BIBLIO_exergia_ENA_lumpability.md` | `docs/research/` | eco-exergia/β, ENA/Finn, lumpability | 38 (N01–N38) |
| Consultas desta rodada | Crossref, OpenAlex, arXiv, GitHub API, CRAN, PyPI, ecopath.org | estado da arte 2024–2026 + repositórios | 6 (X01–X06) + 16 (G01–G16) |

**Total indexado em `07-FONTES.md`: 174 entradas rastreáveis** (158 referências bibliográficas + 16 repositórios/ferramentas).

## 7. Índice da pasta `docs/research/`

| Arquivo | Conteúdo |
|---|---|
| `00-MAPA_PROJETO.md` | este documento |
| `01-ABORDAGENS.md` | famílias de abordagem e trade-offs |
| `02-TEORIAS_E_CONCEITOS.md` | marcos teóricos, pressupostos, taxonomias |
| `03-EVIDENCIAS_E_ESTUDOS.md` | estudos, achados, método, limitações |
| `04-REPOSITORIOS_E_FERRAMENTAS.md` | links, status, licença, relevância |
| `05-LACUNAS_E_PISTAS.md` | lacunas centrais + low-hanging fruit |
| `06-CRUZAMENTOS.md` | conexões inexploradas entre temas |
| `07-FONTES.md` | índice 100% rastreável (merge por DOI) |
| `08-SINTESE_EXECUTIVA.md` | o que existe, o que falta, próximos passos |
