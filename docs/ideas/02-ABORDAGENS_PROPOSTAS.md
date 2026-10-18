# 02 — Abordagens propostas (arquitetura, etapas, trade-offs, viabilidade)

> **Documento `docs/ideas/02`** · agente *fome-ideador* · 18/10/2026 · complementa `01-HIPOTESES.md`.
> Tudo em **Python 3.13 stdlib** (sem numpy/scipy), Windows. IDs → `07-FONTES.md`.

## A1 — Abordagem de HF1: "bancada de testes físicos" para $P_{use}$

**Arquitetura.** Três camadas empilhadas, cada uma com verificação própria:

```
[camada 1] modelo 2 níveis (Euler, dt<Δt_max)          → invariantes: balanço, positividade
[camada 2] banco de 5 testes de outra.md §3.3           → pass/fail por trajetória
[camada 3] protocolo Ecopath (colunas P/Q/R/B)          → testa observabilidade da definição
```

**Etapas.**
1. Implementar cadeia 2 níveis (`P01` E-3.2 + logística da presa) com $P_{cap}=\alpha x_1x_2$, $P_{use}=e\alpha x_1x_2$, $P_{maint}=m x_2$, $D=(1-e)\alpha x_1x_2+r x_2^2$ (declaração de particionamento — a soma deve fechar exatamente).
2. Banco de testes (critério L2-M1 do `P02`): (T1) $a_{ij}\ge0$ sempre; (T2) $\alpha x_1x_2\le$ energia disponível (inflow + estoque da presa); (T3) $d(\sum x)/dt=$ entradas − saídas (criação de biomassa); (T4) $\sum_i a_{ij}\le B_j$; (T5) sem colapso: $\min_t x_i>x_{crit}$ e sem especialização degenerada ($\alpha\to\infty$ barrado pelo orçamento).
3. Varredura de $4$ parâmetros ($\alpha,e,r_1,K$) com $10^4$ trajetórias; registrar violações.
4. Matriz sintética 4 compartimentos no formato Ecopath (biomassa, produção, consumo, respiração, egestão) → testar que $P_{use}=\sum P_i$ e $D=$ egestão+respiração separam-se das demais colunas.

**Trade-offs.**
| Pró | Contra | Mitigação |
|---|---|---|
| Horas de trabalho, risco muito baixo (`08-SINTESE` §4) | Modelo 2 níveis é pobre para generalização | escalar para 4–5 compartimentos só **depois** do passe 2 |
| O balanço fecha por construção (teste é da codificação) | Testa a definição, não a ecologia real | camada 3 (Ecopath) traz o contato com dados |
| $P_{adapt}=0$ é honesto (rede fixa) | Não cobre a linha L1 | declarar na nota; L1 usa o mesmo ledger |

**Viabilidade.** Dados: nenhum externo nas camadas 1–2; camada 3 usa matriz sintética (formato documentado nos livros-texto EwE [G08, X06]). Ferramentas: stdlib puro. Risco residual: **baixo**.

---

## A2 — Abordagem de HF2: "saturação da cota" com hierarquia de bounds

**Arquitetura.**

```
[gerador] Gillespie/uniformização da cadeia 2 níveis (Markov, LDB declarada)
[medidor] J(t), Var(J), σ_obs  →  S_TUR = 2k_BT·⟨J⟩²/(σ·Var(J))
[hierarquia] bound termodinâmico (T01) × bound cinético (T12) — medir os DOIS
[controles] 20 redes aleatórias com mesma massa de biomassa e mesmos estoques
[seleção] variantes "adaptativas" (α que maximiza P₂; replicador E-6.1) vs fixas
```

**Etapas.**
1. Rede 2 níveis como CTMC discretizada (uniformização com taxa de escape $q=\max_j\sum_k L_{jk}$).
2. Corrente $J$ = contagem de encontros predador–presa; simular $N=10^5$ eventos; estimar $\langle J\rangle$, $\mathrm{Var}(J)$ por blocos (ergodicidade).
3. $\sigma_{obs} = $ dissipação estimada das taxas forward/backward (se afinidades desconhecidas, registrar o **cota inferior** — `R03` §2.3(ii)).
4. Repetir para variantes selecionadas (busca de $\alpha$ por grade, `P01` E-5.5: $\alpha^*=1{,}333333$) e 20 controles aleatórios → teste de randomização.
5. (Fase 2) 1 rede Ecopath real: $J$ = corrente de produção de um compartimento; bounds via FCI [T22] para a parte oculta.

**Trade-offs.**
| Pró | Contra | Mitigação |
|---|---|---|
| Converte H4 (postulado) em métrica (`R03` §2.5) | Afinidades não medidas em campo → só cota inferior | declarar; usar 2 estimativas (inferior e cinética) |
| Falsificável nos dois sentidos (violação e não-saturação) | LDB e ausência de memória exigidas | declarar hipóteses; citar [T24]/[T08] como rota de extensão |
| Reusa o mesmo modelo de HF1 (economia) | "Bound ≠ ótimo" é a norma [T13, T17] | é exatamente isso que se mede: o desvio é o resultado |

**Viabilidade.** Dados: simulados (fase 1); Ecopath (fase 2, **depende de E1 + download com hash**, F10 de `05-LACUNAS`). Ferramentas: stdlib (`random`, `math`, `statistics`). Esforço: 5–10 d + 2–3 semanas. Risco: **médio** (a métrica pode não ter poder estatístico — mitigação: N grande + randomização exata).

---

## A3 — Abordagem de HF3: "picard + espectral" para o laço τ endógeno

**Arquitetura.**

```
[rede] 2 compartimentos (E-7.8 verificado) → 5 compartimentos (prod/herb/carn/det/decom)
[operador] B(Y) = B⁰·exp(K·θ)·exp(−γ(C−C₀));  θ = ln(Y/Q) − ln(τ⁰)
[solver]   Picard com damping: Y ← (1−ω)Y + ω[e + B(Y)Y]
[espectral] ρ(B+𝒟) por iteração de potência; conferência analítica no caso 2×2
[formas]   exponencial × potência × racional — mesmo nº de parâmetros (risco L3)
[saida]    mapa (K,γ) → estável/instável + Δτ vs. modelo linear
```

**Etapas.**
1. Reproduzir o exemplo verificado de `P01` E-7.8 ($\tau_2/\tau_1=10\times$) e E-9.1 ($b_{21}=0{,}094285835$) como **teste de regressão** antes de qualquer coisa nova.
2. Implementar $\mathcal D_{jk}=\frac{1}{Y_k}\sum_i f_{ji}K_{jik}$ (E-9.3) e conferir $DF=-(I-B-\mathcal D)$ por diferenças finitas (passo $10^{-6}$, erro esperado $O(10^{-9})$).
3. Varredura $K_{211}\in[-1,1]\times\gamma\in[-1,1]$ (grade $101\times101$): classificar estável ($\rho<1$), medir volume da região estável.
4. Correção espectral de 1ª ordem (E-9.3): conferir $\rho(B+\mathcal D)\approx\rho(B)+u^\top\mathcal Dv/u^\top v$ — sinal de $u^\top\mathcal Dv$ = efeito da endogeneia.
5. Repetir passo 3 com as 3 formas funcionais; comparar $\Delta\tau$ e tamanho da região estável (escolha de modelagem explícita).

**Trade-offs.**
| Pró | Contra | Mitigação |
|---|---|---|
| Sem precedente = possível inédito [E09, E10] | "emergy não é estado observável" [E04] — a τ é **construída** | declarar: é por construção; liberdade e alerta epistemológico (C3 de `06-CRUZAMENTOS`) |
| Base do compêndio já está numericamente verificada (P03 B9) | Forma exponencial é escolha, não teorema | comparar ≥2 alternativas com mesmo nº de parâmetros |
| Critério $\rho<1$ é barato e exato no 2×2 | Em redes maiores $\rho$ exige álgebra linear própria | implementar iteração de potência (stdlib, 50 linhas) |

**Viabilidade.** Dados: sintéticos (fase 1); reais depois (redes com emergia — F3/F8 de `05-LACUNAS` dependem da tabela β [N04] e da errata [N21]). Ferramentas: stdlib. Esforço: 5–8 d. Risco: **médio**.

---

## A4 — Abordagem de HF4: "pontes ENA" — do sintético conhecido ao par real

**Arquitetura.**

```
[fase 0] rede sintética 6→3→2 com gerador micro CONHECIDO   → Ṡ_micro exato (E-11.8)
[fase 1] índices ENA em Python puro: TST, H, I, A (E-8.1…E-8.3), N=(I−G)⁻¹ e FCI (E-8.4/E-8.5)
[fase 2] 1 par real: enaR example dataset [G01] OU Ecobase [G09]  (baixar + hash, F10)
[ledger]  (i) Ṡ_micro (ii) Ṡ_macro (iii) Δ_hid (iv) incerteza de inferência  — regra de E-11.8
```

**Etapas.**
1. Codificar ENA básica e **conferir contra `P03`**: FCI cadeia = 0; FCI ciclo = 0,230769; $A/C=0{,}611407$; $H=1{,}332245$. Zero tolerância a divergência.
2. Gerador sintético 6 estados (extensão do 4×4 de E-11.6) com agregação $6\to3\to2$: $\dot S_{micro}$ exato; $\dot S_{macro}$ sob Markovização declarada.
3. Agregações progressivas (mistura de pares): medir $\Delta$FCI, $\Delta A$, $\Delta$TST, $\Delta_{hid}$.
4. 1 par real (mesma fronteira, agregação documentada — [N29]–[N31] são o protótipo); repetir passo 3.

**Trade-offs.**
| Pró | Contra | Mitigação |
|---|---|---|
| Ferramenta pronta (T22/T23), lacuna de aplicação confirmada (L10) | Concorrente direto: Gingrich–Rotskoff–Horowitz/Bisker — matriz comparativa **obrigatória** | preencher matriz objeto/hipótese/teoremas/limitações/diferença-real antes de escrever novidade |
| Dados reais existem e são acessíveis [G01, G09] | Markovização é hipótese forte | rótulo [N] sob hipótese; fase 0 dá a âncora com $\dot S$ exato |
| Complementa F5/F6/F7 de `05-LACUNAS` | Web of Life caiu [G10] → dados frágeis | snapshot local com hash (F10) |

**Viabilidade.** Dados: 1 download (enaR ou Ecobase). Ferramentas: stdlib (`csv`, `math`); inversa matricial por eliminação de Gauss (30 linhas). Esforço: 7–12 d. Risco: **médio** (L4 risco de originalidade — mitigado pela matriz).

---

## A5 — Abordagem de HF5: "duas rotas, um controle" (o experimento mais barato do programa)

**Arquitetura.**

```
[base]     gerador 8×8 (família do 4×4 verificado de E-11.6, com spread s variável)
[rotas]    A: C₁ (8→4) depois C₂ (4→2)   |   B: C₂∘C₁ (8→2) direto
[etapa exata]    lumpability forte (E-11.5) → gerador macro exato
[etapa aprox.]   gerador efetivo L_eff por mínimos quadrados (rótulo "aproximado")
[controle]       A(exato,exato) vs B(exato)   → d deve ser ≈0   (validação do código)
[sinal]          A(aprox,exato) vs B           → d deve ser >0  (a conjectura)
```

**Etapas.**
1. Validar gerador (linhas nulas, fora-diagonal ≥0) — mesmo checklist de `P03` B11.
2. Controle exato-exato: 8 estados com lumpability forte em cascata → $d\le10^{-9}$ obrigatório.
3. Caso aproximado: variar o `spread` (assimetria) de E-11.6 e a janela $\Delta t$; medir $d_{rel}$ e erro de trajetória.
4. Definir **operacionalmente** a métrica $d$ (aberta em `P01` E-11.11) e reportar a sensibilidade à escolha (norma-máxima × erro de trajetória × diferença de $\dot S$).
5. Matriz comparativa com Iwasa [N14, N25], Buchholz [N13], MacKay [N15], Michel & Siegle [N16], Cardelli [N27].

**Trade-offs.**
| Pró | Contra | Mitigação |
|---|---|---|
| 2–4 dias; maior inédito possível (`08-SINTESE` §3.1 nº 1) | Busca negativa = "não verificado por busca incompleta" (`05-LACUNAS` L6) | manter a marcação até nova verificação |
| Controle exato-exato protege contra falso positivo | Se d≈0 sempre, a hipótese morre na classe testada | teorema negativo também é publicável |
| Usa o mesmo código-base do E4 (ENA/lumping) | Norma de $d$ é arbitrária | reportar 3 métricas, não uma só (`P02` §5.2) |

**Viabilidade.** Dados: nenhum (sintético). Ferramentas: stdlib. Esforço: **2–4 d**. Risco: **baixo-médio**.

---

## Nota de integração: um só núcleo de código

As cinco abordagens compartilham três utilitários que devem ser escritos **uma vez** em um módulo comum (`docs/ideas/lib_rede.py`): (i) álgebra de matrizes `list[list[float]]` (produto, soma, inversa/Gauss, norma); (ii) iteração de potência para $\rho$; (iii) gerador/simulador de trajetórias com semente declarada. Isso reduz ~40% do esforço total e garante que toda verificação de `P03` seja reutilizável como teste de regressão (regra 3 de `docs/ideas/00`).
