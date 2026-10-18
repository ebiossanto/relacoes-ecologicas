# 00 — Visão geral: insights-chave, direções férteis e tese de inovação

> **Documento `docs/ideas/00`** · agente *fome-ideador* · 18/10/2026.
> Base: `docs/research/00`…`08` + `R01`–`R04` lidos integralmente; ancorados em `P00`, `P01`, `P02`, `P03/P04`, `otra.md`.
> IDs de referência (`M##`, `T##`, `N##`, `E##`, `G##`) resolvem em `docs/research/07-FONTES.md`.
> **Convenção de rótulo**: toda afirmação aqui é `[H]` hipótese, `[C]` conjectura, `[N]` proposta numérica ou `[D]` descrição — nenhum item é apresentado como teorema.

---

## 1. Insights-chave da base (o que a literatura já fechou e o que ela deixou aberto)

| # | Insight | Status | Evidência |
|---|---|---|---|
| I1 | O MPP só sobrevive na versão **condicional** (aberto, fluxo livre sustentado, taxa limitante, potência **útil** medida); a versão universal está falsificada | fechado | `R01` §3; [M05]; `03-EVIDENCIAS` §6.1 |
| I2 | Cada teste empírico mede "potência" de um jeito (metabolismo, aquisição, empower, descarga) — **não há protocolo consensual de $P_{use}$**; esse é o gargalo G-A/L1 | **aberto (bloqueante)** | `R01` §5 (Q1); `05-LACUNAS` L1; `08-SINTESE` §2 G-A |
| I3 | TUR/teoremas de flutuação dão **cotas inferiores** — eliminam configurações, não selecionam; "bound ≠ ótimo" está demonstrado duas vezes | fechado | `R03` §2.1; [T13], [T17]; `03-EVIDENCIAS` §6.3 |
| I4 | A rota correta para H4 é o **reenquadramento**: "seleção empurra à fronteira de Pareto TUR" — testável comparando $Q$ observado ao bound | proposta, não testada | `R03` §2.5; `05-LACUNAS` F2; `00-MAPA` §2 |
| I5 | $\tau$ **nunca é estado realimentado** na literatura: os precedentes são fracos (Tilley: $\tau$ é *saída*; Zarbá & Brown: $\tau$ depende da topologia) e a busca por "endogenous transformity" deu **zero** | **aberto = oportunidade** | `R02` §2; `06-CRUZAMENTOS` C3; [E09], [E10], [E04] |
| I6 | Lumpability exata é **raríssima**; estado da arte = limites formais de erro; Iwasa 1987/1989 é o concorrente ecológico direto | risco de originalidade gerenciável | `R04` §3b; [N15], [N16], [N14], [N25] |
| I7 | $\beta_i$ não tem consenso: SWF × C-value dão **ordenações opostas** (>15×) — mitigação = ≥3 tabelas + testar o **sinal** | fechado (mitigação definida) | `R04` §2; [N06]; `05-LACUNAS` L3/F4 |
| I8 | **Zero** publicações 2024–2026 ligando MPP a redes tróficas (Crossref = 0); nenhuma operationaliza $P_{use}$ nem deriva H4 | janela aberta | `08-SINTESE` §1.1; `03-EVIDENCIAS` §5 |
| I9 | Q13 (não-comutatividade de rotas de agregação) tem **busca negativa replicada em 2 rodadas** — possivelmente inédita | oportunidade nº 1 | `05-LACUNAS` L6/§3.2; `08-SINTESE` §3.1; `R04` §4 |
| I10 | Contra-exemplos de Q14 publicados (ascendência não é monotônica) — Q14 deve ser reportada como confirmada/refutada/não-decidível | fechado | [M32]; `R01` §5 (Q14) |
| I11 | Infraestrutura real verificada: enaR (GitHub), Rpath, Ecobase (4 modelos), EwE — mas **não existe pacote `emergy`** (G12) nem "Food Web Challenge" (G13) | dados acessíveis; ferramenta emergy a escrever | `04-REPOSITORIOS`; `07-FONTES` G12–G14 |

## 2. Direções férteis (rank por impacto × proximidade da evidência)

1. **Operacionalizar $P_{use}$ e submeter à bancada de testes física** (`otra.md` §3.3 / `P02` L2-M1) — é a porta de entrada: desbloqueia L1, L3 e L5 (`08-SINTESE` §4, passo 1).
2. **Não-comutatividade de rotas de agregação (Q13)** — maior chance de resultado inédito por menor esforço; a busca negativa já foi feita duas vezes.
3. **Fechar o laço $\tau\to B(\tau)\to\dot\tau$** — janela institucional declarada pela própria comunidade emergy ("insufficient dynamic modeling capabilities", [E01]); sem precedente localizado.
4. **Saturação da fronteira de Pareto TUR como H4 reenquadrado** — substitui um postulado por uma métrica observável ($Q$ vs. $2k_BT$).
5. **$\Delta_{hid}$ ancorado em pares reais ENA** — ferramenta pronta, lacuna de aplicação confirmada (L10).

> **Antiduplicação (regra dos `04-REPOSITORIOS`)**: nenhuma direção acima corresponde a algo já existente. enaR/Rpath/Ecobase entram apenas como **fornecedores de dados** (F5/F6 de `05-LACUNAS`), nunca como "inovação"; `organistica fisiologica/prototipo_operador.py` é o **baseline** de L4, não o resultado (G16).

## 3. Tese de inovação (uma frase por pilar)

> **Tese:** o programa pode converter suas duas lacunas bloqueantes (G-A: $P_{use}$; G-B: H4) em dois *objetos mensuráveis* — uma **corrente útil bilinear observável** e um **índice de saturação de fronteira** — usando a mesma rede de Markov; e, em paralelo, colher dois resultados possivelmente inéditos (Q13 e o laço $\tau$ endógeno) com simulação em Python puro.

| Pilar | O que vira objeto mensurável | Lacuna que ataca | Marco do `P02` |
|---|---|---|---|
| P1 — Potência útil | $P_{use}=e\,\alpha\,x_1 x_2$ (modelo 2 níveis já verificado) + protocolo Ecopath $P_{use}=\sum_i P_i$ | G-A / L1 | **L2-M1** |
| P2 — Seleção | $S=2k_BT/Q_{\text{TUR}}\in(0,1]$ (grau de saturação da cota) | G-B / L2 | L1-M3 (insumo) |
| P3 — Estrutura como estado | laço $\tau\to B(\tau)\to\mathcal D\to\rho(B+\mathcal D)$ verificado em rede 2–5 compartimentos | L8 / G-B parcial | L3-M1 |
| P4 — Escala | distância $d(\mathcal R_{C_2}\circ\mathcal R_{C_1},\mathcal R_{C_2\circ C_1})$ e $\Delta_{hid}$ com sinal verificado | L4, L6, L10 | L4-M1, L4-M4 |

## 4. Mapa das 5 hipóteses desta rodada (detalhe em `01-HIPOTESES.md`)

> **Aviso de nomenclatura:** uso **HF1–HF5** ("hipóteses da Fome") para **não** colidir com **H4** (reinvestimento) e **H5** (separação de escalas) do `P00`/`P02`.

| ID | Hipótese (resumo) | Eixo do briefing | Prioridade | Esforço | Experimento |
|---|---|---|---|---|---|
| **HF1** | $P_{use}=e\,\alpha x_1x_2$ operacionaliza Q1 e sobrevive aos 5 contra-exemplos | H1 | **MÁXIMA** | 3–5 d | E1 |
| **HF2** | H4 = saturação da fronteira de Pareto TUR ($S\to1$) | H2 | ALTA | 5–10 d (sim) / 2–3 sem (Ecopath) | E2 |
| **HF3** | laço $\tau\to B(\tau)\to\dot\tau$ é viável e estável $\iff\rho(B+\mathcal D)<1$ | H3 | ALTA | 5–8 d | E3 |
| **HF4** | $\Delta_{hid}\ge0$ e é calibrável com pares reais ENA (fina × agregada) | H4 | MÉDIA-ALTA | 7–12 d | E4 |
| **HF5** | $\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne\mathcal R_{C_2\circ C_1}$ quando a etapa intermédia é aproximada | H5 | **ALTA (inédito)** | 2–4 d | E5 |

## 5. Restrições herdadas (valem para tudo em `docs/ideas/`)

1. **Python 3.13, stdlib apenas** (sem numpy/scipy); Windows; ambiente do `P03` (30 verificações, zero falhas) é a **baseline** — todo código novo deve poder ser conferido contra `P04`.
2. Nenhuma referência inventada; ID = `07-FONTES.md`; nada de IA como evidência (`P00` §7.6).
3. Todo resultado numérico recebe rótulo **[N]**; refutar hipótese é resultado legítimo (`P02` §5.1).
4. Antes de alegar novidade: matriz comparativa obrigatória (`P00` §7.7) — em especial Iwasa [N14,N25], Buchholz [N13], MacKay [N15], Michel & Siegle [N16] (L4) e Gingrich–Rotskoff–Horowitz/Bisker [T22,T23] (Δ_hid).
5. Nenhum baseline deliberadamente fraco (`P02` §5.3).
