# 03 — Experimentos Mínimos Viáveis (E1–E5)

Cada experimento: objetivo → dados → implementação → métrica → critério de sucesso/falha → esforço
→ dependências. **Python 3.13 stdlib apenas** (math, itertools, random, statistics, cmath, typing).
Referências `[ID]` conforme `docs/research/07-FONTES.md`.

| ID | Experimento | Hipótese | Dias | Dado externo? | Prioridade |
|----|-------------|----------|------|---------------|------------|
| E1 | Validade de P_use em 5 contrarrequisitos + saturação | HF1+HF2 | 3–5 | Não (analítico) | ★★★★★ |
| E2 | Índice de saturação S = 2k_BT⟨J⟩²/(σ Var J) em malha OTTO×EN | HF2 | 3–4 | Sim (EN16/EN10) | ★★★★ |
| E3 | Ponto-fixo τ endógena: Picard + autovalores | HF3 | 4–6 | Sim (EN16/EN09) | ★★★★ |
| E4 | ΔHid em pares fina×agregada (ENA) | HF4 | 2–4 | Sim (EN09/EN10) | ★★★★ |
| E5 | Não-comutatividade Q13 vs exatidão | HF5 | 2–3 | Não (P04) | ★★★★★ |

Biblioteca compartilhada `lib_rede.py`: matriz esparsa por dicionário, `mult(A,x)`, `power_iter`,
`simulate`, `lump(A, groups)` (ver §`lib_rede` em 02 e pseudocódigo em 07).

---

## E1 — Validade de P_use e saturação de potência

| Campo | Conteúdo |
|-------|----------|
| Objetivo | Mostrar que P_use = e·α·x₁·x₂ falha em 5 mecanismos físicos e satura em 1 contra-exemplo; medir exatamente onde [P02 Q13, §3.3]. |
| Dados | Nenhum externo. Modelos de 2 níveis de P01 (E-5.5) + os 5 contrarrequisitos de `otra.md` §3.3 (transferência > energia disponível; criação de biomassa; soma de alocações > 1; especialização-extremo→colapso). |
| Implementação | (a) reproduzir FCI = 0,230769 e α* = 1,333333 (regressão vs P04). (b) Para cada contrarrequisito: variar parâmetro e registrar quando P_use superestima o limite físico. (c) Saturação: P_sat(x) = P_use·x/(K+x) com K ≈ k·x̄ (efeito do acoplamento). Métrica: razão R = P_sat/P_use nos extremos e ponto de inflexão. |
| Métricas | (i) FCI exato; (ii) α* exato; (iii) R(K) para x ∈ [0,10]·x̄; (iv) erro relativo de P_use vs P_sat em regime saturado. |
| Critério sucesso | HF1: FCI e α* recuperados exatos. HF2: existe K finito tal que R < 0,5 para x > 5x̄ e P_sat > P_use para x < 0,2x̄ (regime superlinear). Ambos em 1 modelo. |
| Critério falha | Não reproduzir os valores de P04; ou R ≡ 1 para todo K (sem saturação). |
| Riscos | Contrarrequisitos mal formalizados → documentar cada caso como proposição em pseudocódigo. |
| Esforço | 3–5 dias. Dependências: nenhuma. |

## E2 — Índice de saturação S em malha empírica

| Campo | Conteúdo |
|-------|----------|
| Objetivo | Testar se S = 2k_BT·⟨J⟩²/(σ·Var(J)) se correlaciona com biomassa em malha OTTO×EN e se cai antes do colapso numérico [P01 E-9.6]. |
| Dados | EN16 (OTTO 422 espécies, 2.058 links; CSV do repositório Zenodo — arquivar com hash, F10) + EN10 (biomassas). |
| Implementação | (a) Ler ENA de CSV (sem scipy). (b) Calcular J_ij = k_ij·x_i·x_j com k de duas escolhas: (i) topológica k_ij = f_ij/x_i [conjetura, sob hipótese de Markovização] e (ii) a partir do fluxo do banco de dados. (c) Calcular ⟨J⟩, Var(J), σ via P01 E-9.2–E-9.3. (d) S por subgrafo e correlação de Spearman (implementar manualmente, n = 422). |
| Métricas | ρ_spearman(S, biomassa); S médio por guilda (autotrófico vs heterotrófico); S de subgrafos truncados. |
| Critério sucesso | ρ_spearman < −0,4 (S cai onde há dominância) E S(heterotrófico) < S(autotrófico) — previsão da saturação de potência em consumidores. |
| Critério falha | ρ_spearman > −0,1; ou S constante entre guildas. |
| Riscos | EN10 pode não ter biomassa por espécie para todas as 422 (usar subconjunto documentado); Markovização é [N]. |
| Esforço | 3–4 dias. Dependências: lib_rede (parser ENA). |

## E3 — Ponto-fixo τ endógena (Picard + autovalores)

| Campo | Conteúdo |
|-------|----------|
| Objetivo | Testar existência e atratividade de τ que satisfaz simultaneamente (i) hierarquia de η_i, (ii) balanço de produção, (iii) decaimento exponencial [P02 Q9]. |
| Dados | Malha de 2 níveis calibrada (P04) + ENA empírica (EN16/EN09) para teste secundário. |
| Implementação | (a) Iteração de Picard: τ ← f(τ) com η_i(τ) = η₀·exp(−τ·λ_i) e λ = primeiro autovalor não-nulo do laplaciano de fluxo (power iteration). (b) Critério de parada: ‖τ_{n+1} − τ_n‖/‖τ_n‖ < 1e−9. (c) Convergência = ponto fixo. (d) Estabilidade: ρ(B + D) < 1 com B de P01 E-9.1 e D = ∂f/∂τ (estimar por diferenças finitas). (e) Comparar formas funcionais: exponencial × potência × racional, mesmo nº de parâmetros (P02 L3). |
| Métricas | τ* (ponto fixo); ρ(B+D); nº de iterações de Picard; r² dos 3 ajustes em dados empíricos. |
| Critério sucesso | Picard converge em < 100 iterações E ρ(B+D) < 1 E um dos modelos tem r² > 0,8 no balanço de produção. |
| Critério falha | Ciclo (|τ_{n+1}−τ_n| oscila com amplitude constante); ou divergência; ou ρ(B+D) ≥ 1 para todas as formas. |
| Riscos | Estimar ∂f/∂τ numericamente pode ser instável → usar passo adaptativo. |
| Esforço | 4–6 dias. Dependências: lib_rede (power iteration). |

## E4 — Distância de lumpability ΔHid

| Campo | Conteúdo |
|-------|----------|
| Objetivo | Medir o custo de Markovização + agregação hierárquica e se existe barreira de escalas (H5 do programa) [P02 Q17]. |
| Dados | EN09 (rede anel 25 espécies) + EN10 (rede empírica); para cada, gerar agregações: (a) por guilda funcional, (b) por módulo de alta densidade (código de Louvain simplificado em stdlib), (c) níveis de η de P01 E-5.4/E-5.5. |
| Implementação | (a) Markovização k_ij = f_ij/x_i [N]. (b) Gerador fine-grained A (25×25 ou n×n). (c) Grupos de agregação → matriz coarsened A_c (Lump de Kemeny–Snell). (d) Comparar: (i) rotas exatas (A→A_c) vs (ii) rotas com passo intermediário aproximado. (e) ΔHid via P01 E-8.1–E-8.3 (custo de lumping) e distância de Kullback–Leibler empírica (implementar com math.log). |
| Métricas | ΔHid (fine→coarse); ΔHid por nível de agregação; distância de Markov entre distribuição simulada e distribuição lumpada. |
| Critério sucesso | ΔHid ≥ 0 em todos os níveis E ΔHid cresce com a profundidade da agregação E as rotas coincidem no caso exato (controle — P01 E-8.4: se não coincidem, o código está errado). |
| Critério falha | ΔHid < 0 (viola a desigualdade de Kemeny–Snell → bug); ou ΔHid = 0 para agregações muito distintas (agregação perde informação relevante → barreira de escalas fraca). |
| Riscos | Markovização é [N]; não afirmar ΔHid ≥ 0 para o modelo empírico sem os dados de biomassa. |
| Esforço | 2–4 dias. Dependências: lib_rede (lump). |

## E5 — Não-comutatividade Q13 vs exatidão (com controle exato–exato)

| Campo | Conteúdo |
|-------|----------|
| Objetivo | Verificar que Q13 (não-comutatividade coarse↔detail) é específico do passo aproximado e não da agregação em si. Pergunta aberta assumida [P02 Q13]. Controle: dois passos exatos ⇒ d = 0. |
| Dados | Matriz 8×8 do P04 (autovalores λ = −1, −1/3, −2/3, −1/9, −4/9, −2/9, −2/13, −2/13) e ramos de θ(a) verificados. |
| Implementação | (a) Gerador exato A (8×8) + agregação exata (grupos {2,3,6}, {4,5}, {7,8} de P04). (b) Construir gerador efetivo aproximado A_e(a) para a = 1/2 (P04: 8 autovalores; λ₁ −0,861862 etc.). (c) Duas rotas: R1 = exato→exato (controle); R2 = exato→efetivo→exato (Q13). (d) d = média das distâncias entre trajetórias (L² sobre [0,10]). |
| Métricas | d(R1) [deve ser ≈ 0]; d(R2) [> 0]; ρ(A_e) [deve ser < 1]; autovalores vs P04 (regressão). |
| Critério sucesso | d(R1) < 1e−12 E d(R2) > 1e−6 E ρ(A_e) < 1. Se d(R1) > 1e−12 → bug no código, não refutação de Q13. |
| Critério falha | d(R2) ≈ 0 (não há não-comutatividade → Q13 não se sustenta neste modelo); ou ρ(A_e) ≥ 1. |
| Riscos | Escolha de a sensível (a = 1/2 calibrado; testar a ∈ {0,25; 0,5; 0,75}). |
| Esforço | 2–3 dias. Dependências: nenhuma (matriz do P04). |

---

## Ordem recomendada por custo-benefício

| Ordem | Experimento | Razão |
|-------|-------------|-------|
| 1º | E5 | 2–3 dias, sem dado externo, regressão direta vs P04, resultado: "Q13 confirmada/refutada" publicável. |
| 2º | E1 | 3–5 dias, sem dado externo, resolve a lacuna crítica L1 e a P_use. |
| 3º | E3 | 4–6 dias, resolve o gargalo central Q9, prepara o modelo para E2/E4. |
| 4º | E2 | 3–4 dias, primeiro resultado empírico com EN16. |
| 5º | E4 | 2–4 dias, mais barato mas depende de E1 (só funciona com P_use válida). |
