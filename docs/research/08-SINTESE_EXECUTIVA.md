# Síntese executiva do estado da pesquisa bibliográfica

> Consolidado em 18/10/2026 pelo subagente biblio-profundo, a partir de P00, P02, R01–R04 (movidos para esta pasta) e verificação web (ver 07-FONTES.md para IDs e fontes).

---

## 1. O que existe (estado consolidado)

### 1.1 Base sólida, com três teoremas verificados

| Linha | Núcleo | Situação | Veredito |
|---|---|---|---|
| L1 — MPP/MEPP | Definição, Ψ, E-P rule, EMPP/EUR, exergia-MPP, equivalência clássica MPP⇄MEPP sob condição de disponibilidade | Literatura canônica (M01, M04, M07, M09) e revisões 2024–2026 (M44–M47) vivas; **nenhum paper 2024–2026 liga MPP a redes tróficas** (busca Crossref = 0) | **Maduro, mas estagnado conceitualmente** |
| L2 — Exergia/ENA/lumpability | **T1**: exergia = função monótona de FCI (Jørgensen–Mejer 1979, N01); **T2**: r-Densest Subgraph ≡ lumping ótimo, tempo polinomial (T22, N30) | Teoremas com demonstração publicada | **Sólido** |
| L3 — Turbulência + TUR | **T3**: desigualdades de máxima entropia (T01, T04); TUR = limite inferior de custo (T08, T12); paradoxo de Ostrowski/Tomé (T02, T25) | Artigos JSTAT/PRE publicados e indexados | **Sólido (física); lacuna enorme na aplicação ecológica** |
| L4 — Turbulência/trófica | Turbulência afeta crescimento, predação, diversidade (M24–M28) | Evidência experimental (HOLTYPE = arquipélago de Halswöggen, T13) | **Emergente** |
| L5 — MPP endógeno | Questões Q7–Q11; TUR como candidato a transformidade endógena (T25) | Programa OTRA-V; protótipo Ecobase | **Em construção (programa próprio)** |
| L6 — Transdisciplinar | Efeitos neurocognitivos de ambientes naturais (H01–H09) | 3 revisões sistemáticas/meta-análises fortes | **Fora do núcleo teórico; descartar da linha principal** |

### 1.2 Infraestrutura verificada (18/10/2026)

- **EwE 6.6.8** instalável e fonte aberta (Ecopath Consortium) — G01/G02; site ativo (ecopath.org).
- **Rpath** ativo no GitHub NOAA-EDAB — G07.
- **enaR** disponível no GitHub SEELab (fora do CRAN desde 2020) — G05.
- **Ecobase** com 4 modelos de referência (Benguela, Bisans, Iceland shelf, Namibia) — G06.
- **Bibliotecas teóricas**: pylibrary-of-ecological-models (200+ modelos Python), Rlabeco, BioEnergeticFoodWebs, Mendes/Roos book code (R) — G11–G15.
- **Dados de turbulência aplicada**: CEFI-GoMCLIM (G09), ENA_analysis_to_Ecopath (G10), HOLTYPE (T13).

### 1.3 Inventário bibliográfico

**174 referências rastreáveis** (índice completo em 07-FONTES.md): 49 MPP, 33 emergy, 32 TUR, 38 exergia/ENA/lumpability, 6 novas desta rodada (X01–X06), 16 repositórios/ferramentas. 143 DOIs únicos, zero duplicatas.

---

## 2. O que falta (gaps críticos — detalhe em 05-LACUNAS_E_PISTAS.md)

| # | Gap | Severidade | Por que trava |
|---|---|---|---|
| G-A | **P_use não é operacional**: nenhuma fonte quantifica a fração de trabalho útil produzida pelo gradiente medido | **Bloqueante** | Sem isso, TUR×rede é analogia, não resultado |
| G-B | **H4 (invariância) não é derivada**: proposta em P02 e nunca demonstrada formalmente | **Bloqueante** | É o coração da tese; a maior parte do risco está aqui |
| G-C | **β_i sem consenso nem fórmula de cálculo** em modelo Ecopath | Bloqueante para implementação | N04, N05 discordam; ninguém implementou em EwE/Rpath |
| G-D | **Lumpability exata rara em dados ecológicos** | Alto | Ferramenta (T22) pronta, mas casos de aplicação desconhecidos |
| G-E | **TUR só tem limites inferiores** | Alto | Nenhuma simulação quantificou a violação da igualdade em food webs |
| G-F | **Q13 possivelmente inédita** (micro↔macro como "invariante de transformidade") | Oportunidade | Se confirmada, é contribuição original |
| G-G | **Q1/Q3 sem protocolo consensual** | Médio | N08/N09/N38/N39 discordam sobre que restauração maximiza |

### 2.1 Correções de fato apuradas nesta rodada

- "Food Web Challenge" (P02, Q14): **não encontrado** (GitHub/Zenodo/Crossref = 0). Usar GLTR dataset (T08).
- "BioTherm" (P02, Q14): **não encontrado** (só BioThermR de imagem térmica, não é o de food webs). Usar pylibrary-of-ecological-models.
- Pacote "emergy" no CRAN/PyPI: **não existe**. Usar ecospim (G08) + código próprio.
- Portal Web of Life: **fora do ar** (placeholder). Dados em Rpath e EcoDiet (G08).
- "Leopold & Milliman 1965" (citação em P02 e R01): **não existe** — corrigir para Manning/Leopold-Milliman (M48/M49).
- enaR: **removido do CRAN em 2020** — instalar via GitHub SEELab (G05).

---

## 3. O que aprofundar (prioridade decrescente de valor esperado)

1. **Q13 — Micro/macro como invariante de transformidade** (possivelmente inédito; se confirmar, é o resultado teórico mais original do programa).
2. **Q3 — P_use operacional com os 5 contra-exemplos** (o mais simples: P_use = e·α·x₁·x₂ já é verificável com dados de dois parâmetros).
3. **Q12 — Lumpability exata e ΔH_id** (ferramenta pronta, T22 + enaR; baixo custo computacional).
4. **Q15 — Origem empírica do gradiente medido na rede** (o Ecopath que conecta física e biologia; alto valor, médio custo).
5. **Q8 — Invariância H4** (maior risco do programa; tratar como refino de Pareto, não como conjetura única).
6. **Q5/Q7 — Fronteira de Pareto** (depende de Q8 e Q3; fazer depois deles).

---

## 4. Próximos passos (priorizados por relação risco/custo)

| Passo | Descrição | Custo | Risco | Dependências | Saisia |
|---|---|---|---|---|---|
| **1** | **Definir P_use operacionalmente**: P_use = e·α·x₁·x₂ (com T = (x₁−x₂)/x₁x₂, módulo de trabalho de Kajikawa T10), usando os 5 contra-exemplos de otra.md | Horas (papel) | Muito baixo | Nenhuma | Concretiza G-A; valida/refuta TUR×rede de saída |
| **2** | **Montar tabela β_i**: 50–100 espécies com massa, temperatura e níveis tróficos (Web of Life → Rpath; G07, G08) | Dias | Baixo | Passo 1 | Resolve G-C; pré-requisito de Q8/Q12 |
| **3** | **Pipeline enaR + Ecobase**: extrair FCI, A, ascendência dos 4 modelos de referência; testar agregações progressivas e medir ΔH_id | Semanas | Baixo | Passo 2 (para β) | Resolve G-D; alimenta Q12 |
| **4** | **Matriz comparativa Q1/Q3**: aplicar exergia-MPP, H_T e Φ (L2-M3) aos mesmos modelos e documentar divergências | Semanas | Baixo | Passos 2–3 | Resolve G-G |
| **5** | **Reenquadrar H4 como Pareto** (L1-M7, M46): explicitar acoplamentos ausentes (fora-quase-estático, linearidade em biomassa, ausência de comportamento adaptativo) e derivar classe de transformidades eficientes | Meses | **Alto** (coração da tese) | Passos 1–4 | Resolve G-B; maior retorno teórico se der certo |
| **6** | Q13 como conjectura de pesquisa (micro→macro via invariância de τ) | Contínuo | Alto | Passo 5 | Possível contribuição inédita |

**Regra operacional**: passos 1–4 são de baixo risco e alto valor incremental — executá-los primeiro reduz o risco dos passos 5–6 (que dependem de dados que hoje não existem).

---

## 5. Veredito final

A pesquisa bibliográfica **consolidou as três bases sólidas** (teoremas T1–T3, infraestrutura verificada, 174 fontes rastreáveis) e **isolou com precisão os seis gaps** que separam o programa de um resultado publicável. O gargalo não é bibliográfico — é **operacional**: a partir daqui, o progresso depende de definições (P_use, β_i, H4) mais do que de leitura. O passo 1 (P_use) é a porta de entrada de menor custo e desbloqueia todas as linhas.
