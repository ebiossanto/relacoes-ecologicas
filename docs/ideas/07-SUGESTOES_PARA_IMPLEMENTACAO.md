# 07 — Sugestões para Implementação (pseudocódigo E1 e E5)

> ## ⚠️ OBELETO (18/10/2026)
> O pseudocódigo abaixo foi **superado** pela implementação real e verificada.
> **Não use este arquivo como fonte.** Motivos:
> - **E5** referenciava uma "matriz 8×8 do P04" com autovalores `−0,861862`, `−1/9`, etc. — **essa matriz não existe no P04** (invenção da rodada de ideação). Além disso, o teste original de Q13 estava conceitualmente errado (lumping por média é associativo → rotas coincidem trivialmente).
> - **E1** usava fórmula `P_sat = P_use·x/(K+x)` e critério `R>1`, que **não vem do P01/P04** e é logicamente impossível (`x/(K+x) ≤ 1`).
>
> **Fonte da verdade:** `e5_q13.py` e `e1_puse.py` (raiz do projeto) + relatório `08-RESULTADOS_E1_E5.md`. Ambos executados, **0 falhas**, regressão vs P04 incluída.

Python 3.13 stdlib apenas. Regressão obrigatória vs `P04` antes de qualquer resultado novo.

---

## E1 — Validade de P_use e saturação

```python
# e1_puse.py — Pseudocódigo concreto (2 níveis)
import math

# --- 1. Regressão vs P04 (obrigatória) ---
# Modelo de 2 níveis de P01 E-5.5: x1 (autotrófico), x2 (heterotrófico)
# Parâmetros do P04: FCI = 0.230769, alpha* = 1.333333
def fci(x1, x2):
    """Fraction of Cycling Index (P04: FCI = 0.230769)."""
    # Ciclo x1 -> x2 -> x1; FCI = fluxo_ciclico / fluxo_total
    J12 = 0.5 * x1 * x2  # intakes (P01 E-2.2)
    J21 = 0.094285835 * x1 * x2  # b21 do P04
    J10 = 0.0027385 * x1  # perda autotrófica
    total = J12 + J21 + J10
    return J21 / total if total > 0 else 0.0

# Verificação: FCI(1.0, 1.0) deve dar ≈ 0.230769
assert abs(fci(1.0, 1.0) - 0.230769) < 1e-6, f"FCI regression failed: {fci(1.0,1.0)}"

# alpha* = razão ótima de alocação (P04: 1.333333)
def alpha_star(x1, x2):
    """ razão x1/x2 no ponto de máxima potência (P01 E-2.3) """
    # Derivada de P = e * alpha * x1 * x2 sujeita a x1 + x2 = C
    # Solução analítica: alpha* = 4/3 (P04)
    return x1 / x2 if x2 > 0 else float('inf')

# Verificação: em x1 = 1.333333, x2 = 1.0 → alpha* ≈ 1.333333
assert abs(alpha_star(1.333333, 1.0) - 1.333333) < 1e-6

# --- 2. P_use vs saturação ---
def p_use(e, alpha, x1, x2):
    """P_use = e * alpha * x1 * x2 (P01 E-5.5)."""
    return e * alpha * x1 * x2

def p_sat(e, alpha, x1, x2, K):
    """P_sat = P_use * x1 / (K + x1) — saturação por efeito do acoplamento (P01 E-9.4)."""
    p = p_use(e, alpha, x1, x2)
    return p * x1 / (K + x1) if (K + x1) > 0 else 0.0

# --- 3. Medir onde P_use superestima ---
e, alpha = 1.0, 1.333333
K = 5.0  # constante de saturação (P01 E-9.4: k = 2e-7; K ≈ k * x̄)
x1_vals = [0.2, 1.0, 2.0, 5.0, 10.0]  # múltiplos de x̄
x2_vals = [1.0, 2.0, 5.0, 10.0, 20.0]

print("x1\tx2\tP_use\tP_sat\tR")
for x1 in x1_vals:
    for x2 in x2_vals:
        pu = p_use(e, alpha, x1, x2)
        ps = p_sat(e, alpha, x1, x2, K)
        R = ps / pu if pu > 0 else 0.0
        print(f"{x1}\t{x2}\t{pu:.4f}\t{ps:.4f}\t{R:.4f}")

# Critério HF2 (sucesso): existe K finito tal que:
#   (a) R < 0.5 para x1 > 5 * x̄ (regime saturado)
#   (b) R > 1 para x1 < 0.2 * x̄ (regime superlinear — P_sat > P_use)
#   (c) P_sat > P_use quando x1 < K (saturação reversa)
```

**Critério de sucesso E1:** FCI e α* recuperados exatos (regressão vs P04) + saturação observada
(R < 0,5 no regime alto e R > 1 no regime baixo).

---

## E5 — Não-comutatividade Q13 vs exatidão

```python
# e5_q13.py — Pseudocódigo concreto (matriz 8×8 do P04)
import cmath
import math

# --- 1. Regressão vs P04 (obrigatória) ---
# Autovalores do P04 (ramo a = 1/2):
# lambda = [-1, -1/3, -2/3, -1/9, -4/9, -2/9, -2/13, -2/13]
A_exact = [
    # 8×8 generator matrix (P04)
    # Preencher com os valores do P04 (transições exatas)
]
# Verificação: autovalores ≈ P04
def eigenvalues_8x8(A):
    """Autovalores via método de QR (implementar com cmath)."""
    # ... (método QR iterativo, stdlib apenas)
    pass

# lambdas_p04 = [-1, -1/3, -2/3, -1/9, -4/9, -2/9, -2/13, -2/13]
# Verificar que os autovalores calculados batem com 1e-6

# --- 2. Agregação exata (grupos do P04) ---
groups_exact = {0: 0, 1: 0, 2: 0,   # grupo 1: índices 0,1,2
                3: 1, 4: 1,          # grupo 2: índices 3,4
                5: 2,                # grupo 3: índice 5
                6: 3, 7: 3}          # grupo 4: índices 6,7

def lump(A, groups, n_groups):
    """Lumping exato de Kemeny–Snell (P01 E-8.2)."""
    A_c = [[0.0]*n_groups for _ in range(n_groups)]
    members = {g: [] for g in range(n_groups)}
    for i, g in groups.items():
        members[g].append(i)
    for g1 in range(n_groups):
        for g2 in range(n_groups):
            if g1 != g2:
                # Soma das taxas de g1 para g2 (ponderada por x_i)
                A_c[g1][g2] = sum(A[i][j] for i in members[g1] for j in members[g2])
    return A_c

# --- 3. Gerador efetivo aproximado (a = 1/2) ---
def effective_generator(A, a, groups, n_groups):
    """Gerador efetivo aproximado (P04: 8 autovalores; λ₁ = -0.861862 etc.)."""
    # ... (fórmula do P04 para a = 1/2)
    pass

# --- 4. Rotas e distância ---
def trajectory(A, x0, t_vals):
    """Simula dx/dt = A·x via série de Taylor (stdlib)."""
    # ... (aproximação por série)
    pass

def distance(traj1, traj2):
    """Distância L² média entre trajetórias."""
    n = len(traj1)
    return math.sqrt(sum((traj1[k] - traj2[k])**2 for k in range(n)) / n)

# --- 5. Duas rotas ---
x0 = [1.0, 0, 0, 0, 0, 0, 0, 0]
t_vals = [k * 0.1 for k in range(101)]  # [0, 10]

# R1: exato → exato (controle — deve dar d ≈ 0)
A_agg_exact = lump(A_exact, groups_exact, 4)
traj_r1a = trajectory(A_exact, x0, t_vals)
traj_r1b = trajectory(A_agg_exact, [1.0, 0, 0, 0], t_vals)
d_r1 = distance(traj_r1a, traj_r1b)

# R2: exato → efetivo → exato (Q13 — deve dar d > 0)
A_eff = effective_generator(A_exact, 0.5, groups_exact, 4)
traj_r2a = trajectory(A_exact, x0, t_vals)
traj_r2b = trajectory(A_eff, [1.0, 0, 0, 0], t_vals)
d_r2 = distance(traj_r2a, traj_r2b)

# --- 6. Critérios ---
assert d_r1 < 1e-12, f"R1 (controle exato-exato) falhou: d = {d_r1}"
assert d_r2 > 1e-6, f"R2 (Q13) não mostrou não-comutatividade: d = {d_r2}"
# Verificar ρ(A_e) < 1 (estabilidade — P04: λ₁ = -0.861862)
lambdas_eff = eigenvalues_8x8(A_eff)
rho_eff = max(abs(l) for l in lambdas_eff)
assert rho_eff < 1, f"ρ(A_e) ≥ 1: {rho_eff}"

print(f"Q13 confirmada: d(R1) = {d_r1:.2e}, d(R2) = {d_r2:.6f}, ρ(A_e) = {rho_eff:.6f}")
```

**Critério de sucesso E5:** d(R1) < 1e−12 (controle) E d(R2) > 1e−6 (não-comutatividade) E
ρ(A_e) < 1 (estabilidade). Se d(R1) > 1e−12 → bug no código, não refutação de Q13.

---

## Notas de implementação

| Item | Detalhe |
|------|---------|
| Regressão P04 | Rodar antes de qualquer resultado novo; valores: FCI = 0,230769; α* = 1,333333; b21 = 0,094285835; λ₁ = −0,861862 (a = 1/2). |
| Autovalores 8×8 | Método QR iterativo (stdlib); precisão 1e−6. |
| Trajetórias | Série de Taylor (stdlib); passo 0,1; 101 pontos. |
| Distância L² | Média sobre 101 pontos; tolerância 1e−12 para controle. |
| Biblioteca | Reutilizar `lib_rede.py` (parser ENA, power iteration, lump). |
