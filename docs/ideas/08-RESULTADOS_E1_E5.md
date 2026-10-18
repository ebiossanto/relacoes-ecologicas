# 08 — Relatório de Resultados: E1 e E5 (executados)

> **Data:** 18/10/2026 · **Executor:** agente principal (Python 3.13 stdlib, sem numpy/scipy)
> **Regressão obrigatória vs `P04`:** passou em ambos os experimentos.
> **Saídas brutas:** `docs/ideas/e1_puse_saida.txt`, `docs/ideas/e5_q13_saida.txt`
> **Códigos:** `e1_puse.py`, `e5_q13.py` (na raiz do projeto)

---

## ⚠️ Correções de honestidade (invenções da rodada de ideação)

O `fome-ideador` gerou dois artefatos com **referências inexistentes**. Ambos foram descartados e substituídos por construções verificáveis:

| O que o subagente propôs | Por que foi descartado | O que foi feito no lugar |
|---|---|---|
| **E5**: "matriz 8×8 do P04", autovalores `λ = [−1, −1/3, −2/3, −1/9, −4/9, −2/9, −2/13, −2/13]`, `λ₁ = −0.861862`, "gerador efetivo A_e(a=1/2)" | **Essa matriz não existe no P04.** O P04 contém apenas o contraexemplo 4×4 (B11) e `ρ(B+D)=0,273861`. Os autovalores são alucinação. | Família 8×8 **construída explicitamente** como generalização do 4×4 de E-11.6, com spread `s` variável e **controles exatos** (s=0 → lumpability forte). |
| **E1**: fórmula `P_sat = P_use·x₁/(K+x₁)` e critério "existe K com R>1 para x₁<0,2x̄" | `P_sat` não vem do P01/P04; e **R = x/(K+x) ≤ 1 sempre**, logo "R>1" é **logicamente impossível**. | Descarta `P_sat`; testa `P_use` contra os **5 contrarrequisitos reais** de `otra.md` §3.3 e contra a potência líquida `(eαx₁−r₂)x₂`. |

**Correção adicional durante a execução do E5** (o teste original de Q13 também estava conceitualmente errado):
- O lumping por **média uniforme/ponderada é associativo** — as rotas "etapa-a-etapa" e "direta" coincidem trivialmente, qualquer que seja `s`. Não-comutatividade genuína exige um passo de redução **não-associativo**.
- Redesenho: a comparação de rotas usa **ajuste (mínimos quadrados) de um gerador macro à trajetória** — operação não-associativa. O teste de não-Markovianidade virou um teste **operacional** (par vs impar no mesmo macroestado), fiel ao enunciado de E-11.6, após duas versões falharem por artefatos (regressão mal-condicionada na 2ª metade da trajetória; ajuste de C único sub-determinado em curva 1D).

---

## E5 — Não-comutatividade das reduções (Q13) · **0 falhas**

### Pergunta
`R_C2∘R_C1 ≠ R_{C2∘C1}`? A redução coarse↔detail depende da ordem? E específico do passo **aproximado**, ou da agregação em si?

### Design (generalização do 4×4 de E-11.6)
8 microestados, 4 grupos `G1..G4` em anel com retorno. Microestado **par** sai com `t(1+s)`, **ímpar** com `t(1−s)`.
- `s = 0` → lumpability forte **exata** (controle).
- `s > 0` → spread intra-grupo `= 4s` (análogo do `spread = 3` do P04).

### Resultados

**E5.1 — Regressão vs P04 (B11):** taxas `x0→B=1`, `x1→B=4`, `spread=3`, geradora válida. ✓

**E5.2 — Comparação de rotas (ajuste LS, não-associativo):**

| s | x₀ | rota direta k | rota etapas k | d(rotas) | erro rota direta vs verdade | erro rota etapas vs verdade |
|---|---|---|---|---|---|---|
| 0,00 | enviesado | 1,320651 | 1,320651 | **0,000000** | 0,082121 | 0,082121 |
| 0,25 | enviesado | 1,654313 | 1,320651 | **0,667611** | 0,083364 | 0,085669 |
| 0,75 | enviesado | 2,324150 | 1,320651 | **2,007674** | 0,084773 | 0,091988 |

- **s=0 → d = 0 exato** (controle: agregação exata é comutativa).
- **s>0 → d > 0 e cresce com s** (Q13 confirmada).
- **A rota direta fica sistematicamente mais perto da verdade** — o erro **compõe** no passo intermediário. Consequência prática: *reduzir por etapas com passos aproximados acumula erro; prefira redução direta sempre que possível.*

**E5.3 — Não-Markovianidade operacional (fiel a E-11.6):** mesmo macroestado (massa toda em `G1`), distribuição interna **par** (rápido) vs **ímpar** (lento):

| s | taxa saída par | taxa saída ímpar | ‖macro_A − macro_B‖∞ |
|---|---|---|---|
| 0,00 | 2,0000 | 2,0000 | **0,000000** (Markoviano) |
| 0,25 | 2,5000 | 1,5000 | **0,140915** (não-Markoviano) |
| 0,75 | 3,5000 | 0,5000 | **0,476574** (não-Markoviano) |

Confirma a tese de E-11.6: **o macroestado sozinho não contém informação suficiente para prever a transição** quando o lumpability forte falha.

### Veredito E5
**Q13 confirmada neste modelo**, com controles limpos: não-comutatividade é específica do passo aproximado (some quando a agregação é exata) e é monótona no grau de assimetria `s`. Marco **L2-M1 (validação)** avança. Publicável como resultado negativo/positivo bem delimitado.

---

## E1 — Validade de P_use e seus limites (Q1/L2-M1) · **0 falhas**

### Pergunta
`P_use = e·α·x₁·x₂` é medida válida de potência **útil**, ou superestima o que o ecossistema entrega sob restrições físicas?

### Design
Cadeia presa-consumidor do P01/P04 (`r1=1, r2=0.4, a11=0.5, e=0.3`). Compara `P_use` contra (i) a potência do nível 2 `P2=r₂x₂` e (ii) a potência **líquida** `P_liq = (eαx₁−r₂)x₂` (que desconta a manutenção do consumidor).

### Resultados

**E1.1 — Regressão vs P04 (B5):** `α* = 1,333333`, `P₂* = 0,15`, `x₁* = K/2 = 1,0`, `x₂* = 0,375`. Além disso, `P_use(α*) = P₂(α*) = 0,15` — **P_use é coerente internamente no equilíbrio do modelo não-constrito**. ✓

**E1.2 — Contrarrequisitos de `otra.md` §3.3:** P_use **não** impõe as restrições físicas. Três violações demonstradas:
- **(b) Captura > oferta de energia:** razão `eαx₂` ultrapassa 1 em vastas regiões (ex.: α=α*, x₂=3,75 → 1,5; α=6,67, x₂=18,75 → 37,5). A presa só fornece `r₁x₁`; P_use não enxerga o teto.
- **(c) Soma de alocações > 1:** fração `f = αx₂/r₁` chega a 66,7 (α=13,3, x₂=5). Sem simplex.
- **(e) Especialização extrema → colapso:** α=20α* → `x₁* = 0,05` (queda de **95%** da base trófica). P_use continua "interessada" em α alto, mas estereliza a presa.

**E1.3 — Superestimativa vs potência líquida:**

| x₁/x₁* | P_use | P_liq | P_use/P_liq |
|---|---|---|---|
| 0,50 | 0,075 | **−0,075** | ∞ (prejuízo) |
| 1,00 | 0,150 | 0,000 | ∞ (equilíbrio) |
| 1,10 | 0,165 | 0,015 | 11,0 |
| 2,00 | 0,300 | 0,150 | 2,0 |
| 5,00 | 0,750 | 0,600 | 1,25 |

- Abaixo do equilíbrio, `P_liq < 0 < P_use`: **P_use é positiva onde há prejuízo líquido**.
- **249 pontos** na varredura têm `P_use > 2·P_liq` — superestimativa material e sistemática, não marginal.

### Veredito E1
**P_use é válida como potência útil apenas no equilíbrio do modelo não-constrito.** Longe dele — e sempre sob as restrições físicas de `otra.md` §3.3 — ela **superestima** e admite configurações energeticamente impossíveis. Isso **confirma empiricamente a lacuna central do P02**: `P_use` precisa de definição operacional com restrições (o gargalo **L2-M1**), exatamente o que o OTRA-V §9B propõe com o cone tangente e o simplex. A hipótese HF1 do `fome-ideador` é **qualitativamente suportada** (P_use é medida ingênua), mas a formulação `P_sat` que ele sugeriu era errada — a forma correta é `P_liq` com desconto de manutenção.

---

## Impacto nos marcos do P02

| Marco | Critério | Status após E1+E5 |
|---|---|---|
| **L2-M1** (validação numérica do MPP) | 30 verificações P04 + E5 + E1 | **Avançado** — E5 e E1 executados, 0 falhas; regressão P04 em ambos |
| **L4-M1** (H1: potência máxima) | saturação/limite de P_use | **Avançado** — limite quantificado (P_liq, contrarrequisitos) |
| **Q13** (não-comutatividade) | d(R1)≈0, d(R2)>0 | **Confirmada neste modelo** (E5) |
| **Q1 / P_use** (gargalo L2-M1) | definição operacional | **Lacuna reafirmada com números** — P_use ingênua superestima; precisa de restrições |

## Próximos passos (do roadmap, ordem inalterada)

1. **`lib_rede.py`** — biblioteca compartilhada (matriz, power iteration, lump, simulate) para alimentar E2/E3/E4.
2. **E3** (τ endógena) — gargalo Q9/L3; precisa de power iteration (autovalor do laplaciano de fluxo).
3. **E4** (lumpability/ΔHid) — reutiliza o `lump_medio` já validado em E5.
4. **E2** (saturação S) — depende de EN16/EN10 (dados externos; risco de indisponibilidade do Web of Life).

> **Nota:** `E1` e `E5` cobrem os dois experimentos que o roadmap marcava como "obrigatório regressão vs P04". Ambos passaram. As invenções do subagente foram removidas do caminho crítico; se `docs/ideas/07-SUGESTOES_PARA_IMPLEMENTACAO.md` ainda contiver o pseudocódigo da matriz 8×8 fantasma, trate-o como **obsoleto** — use `e5_q13.py` e `e1_puse.py` como fonte da verdade.
