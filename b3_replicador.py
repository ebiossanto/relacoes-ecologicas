# -*- coding: utf-8 -*-
"""
b3_replicador.py -- Verificacao numerica da derivacao de H4 (Teoremas B1 e B2).

Verifica:
  1. Teorema B1: com homogeneidade (eta/c e m constantes), o replicador
     reduz-se ao Teorema 5 (Fisher-Odum): dot p_k = p_k * gamma * (P_k - P_bar).
  2. Teorema B2: condicao de falha do MPP — projeto com maior P pode ser
     selecionado contra se eta*P/c < eta_j*P_j/c_j.
  3. Contraexemplo numerico explicito (Teorema B2).

Python 3.13 stdlib apenas.
"""
import math

sep = "=" * 74
falhas = 0


def ok(nome, num, ana, tol=1e-9):
    global falhas
    d = abs(num - ana)
    bom = d <= tol
    if not bom:
        falhas += 1
    print(f"{'OK  ' if bom else 'FALHA'}  {nome:<52} num={num:.9g}  ana={ana:.9g}")


def check(cond, msg):
    global falhas
    if not cond:
        falhas += 1
    print(f"{'OK  ' if cond else 'FALHA'}  {msg}")


# ---------------------------------------------------------------------
# 1. Teorema B1: homogeneidade -> Teorema 5 (Fisher-Odum)
# ---------------------------------------------------------------------
print(sep)
print("B3.1  Teorema B1: homogeneidade recupera Teorema 5")
print(sep)

# Parametros homogeneos: eta/c = gamma, m = m para todos
gamma = 0.5
m = 0.1
P = [3.0, 5.0, 2.0]  # potencias brutas dos 3 projetos
n = len(P)

# f_k = gamma * P_k - m  (Teorema B1)
f = [gamma * Pk - m for Pk in P]
# p_k inicial
p = [0.3, 0.5, 0.2]
# f_bar = sum p_j f_j
f_bar = sum(p[j] * f[j] for j in range(n))
# replicador geral: dot p_k = p_k (f_k - f_bar)
dotp_geral = [p[k] * (f[k] - f_bar) for k in range(n)]
# Teorema 5: dot p_k = p_k * gamma * (P_k - P_bar)
P_bar = sum(p[j] * P[j] for j in range(n))
dotp_teorema5 = [p[k] * gamma * (P[k] - P_bar) for k in range(n)]

print("  f_k = gamma*P_k - m:", [round(x, 4) for x in f])
print("  f_bar:", round(f_bar, 6), "  gamma*P_bar - m:", round(gamma * P_bar - m, 6))
ok("f_bar = gamma*P_bar - m", f_bar, gamma * P_bar - m)

for k in range(n):
    ok(f"dot p_{k} (geral) = dot p_{k} (Teorema 5)", dotp_geral[k], dotp_teorema5[k])

# Verificar que a soma dos dot p_k = 0 (conservacao de probabilidade)
ok("sum dot p_k = 0 (conservacao)", sum(dotp_geral), 0.0)

# ---------------------------------------------------------------------
# 2. Teorema B2: condicao de falha do MPP
# ---------------------------------------------------------------------
print()
print(sep)
print("B3.2  Teorema B2: condicao de falha do MPP")
print(sep)

# Caso 1: homogeneo -> MPP valido (maior P selecionado)
print("  Caso 1: homogeneo (eta/c e m iguais)")
eta = [0.5, 0.5]
c = [1.0, 1.0]
m = [0.1, 0.1]
P = [3.0, 5.0]  # P_1 < P_2
f = [eta[k] * P[k] / c[k] - m[k] for k in range(2)]
print(f"    P = {P}, f = {[round(x, 4) for x in f]}")
check(f[1] > f[0], "Projeto com maior P (P_2=5) tem maior f -> MPP VALIDO")

# Caso 2: heterogeneo -> MPP falha
print("  Caso 2: heterogeneo (eta/c e m diferentes)")
eta = [0.3, 0.8]
c = [2.0, 1.0]
m = [0.5, 0.1]
P = [10.0, 5.0]  # P_1 > P_2 (maior potencia bruta)
f = [eta[k] * P[k] / c[k] - m[k] for k in range(2)]
print(f"    P = {P}, f = {[round(x, 4) for x in f]}")
check(f[0] < f[1], "Projeto com menor P (P_2=5) tem maior f -> MPP FALHA (Teorema B2)")
check(P[0] > P[1], "P_1 > P_2 (maior potencia bruta) mas f_1 < f_2 (selecionado eh o 2)")

# ---------------------------------------------------------------------
# 3. Contraexemplo numerico explicito
# ---------------------------------------------------------------------
print()
print(sep)
print("B3.3  Contraexemplo numerico explicito (Teorema B2)")
print(sep)

# Contraexemplo do P06: P_i=10, P_j=5, mas f_j > f_i
eta_i, c_i, m_i, P_i = 0.3, 2.0, 0.5, 10.0
eta_j, c_j, m_j, P_j = 0.8, 1.0, 0.1, 5.0
f_i = eta_i * P_i / c_i - m_i
f_j = eta_j * P_j / c_j - m_j
print(f"  Projeto i: P={P_i}, eta={eta_i}, c={c_i}, m={m_i} -> f_i={f_i:.4f}")
print(f"  Projeto j: P={P_j}, eta={eta_j}, c={c_j}, m={m_j} -> f_j={f_j:.4f}")
check(P_i > P_j, "P_i > P_j (maior potencia bruta)")
check(f_j > f_i, "f_j > f_i (projeto j selecionado apesar de menor P)")
ok("f_i", f_i, 1.0)
ok("f_j", f_j, 3.9)

# ---------------------------------------------------------------------
# 4. Simulacao do replicador (2 projetos, heterogeneos)
# ---------------------------------------------------------------------
print()
print(sep)
print("B3.4  Simulacao do replicador (2 projetos heterogeneos)")
print(sep)

eta = [0.3, 0.8]
c = [2.0, 1.0]
m = [0.5, 0.1]
P = [10.0, 5.0]
f = [eta[k] * P[k] / c[k] - m[k] for k in range(2)]

# dinamica: dot z_k = z_k (f_k - C(Z)), C(Z) = 0.1 * Z (competicao)
# Simular por Euler
z = [1.0, 1.0]  # abundancias iniciais iguais
dt = 0.01
n_steps = 10000
for step in range(n_steps):
    Z = z[0] + z[1]
    C = 0.1 * Z
    dz = [z[k] * (f[k] - C) for k in range(2)]
    z = [z[k] + dt * dz[k] for k in range(2)]
    # garantir nao-negatividade
    z = [max(z[k], 0.0) for k in range(2)]

Z_final = z[0] + z[1]
p_final = [z[k] / Z_final for k in range(2)]
print(f"  Abundancias finais: z_1={z[0]:.4f}, z_2={z[1]:.4f}")
print(f"  Proporcoes finais: p_1={p_final[0]:.4f}, p_2={p_final[1]:.4f}")
check(p_final[1] > p_final[0], "Projeto 2 (menor P) domina no equilibrio (MPP falha)")
check(z[0] > 0 and z[1] > 0, "Ambos os projetos persistem (coexistencia)")

# ---------------------------------------------------------------------
# 5. Simulacao com homogeneidade (Teorema 5)
# ---------------------------------------------------------------------
print()
print(sep)
print("B3.5  Simulacao com homogeneidade (Teorema 5 recuperado)")
print(sep)

eta = [0.5, 0.5]
c = [1.0, 1.0]
m = [0.1, 0.1]
P = [3.0, 5.0]
f = [eta[k] * P[k] / c[k] - m[k] for k in range(2)]

z = [1.0, 1.0]
dt = 0.01
n_steps = 10000
for step in range(n_steps):
    Z = z[0] + z[1]
    C = 0.1 * Z
    dz = [z[k] * (f[k] - C) for k in range(2)]
    z = [z[k] + dt * dz[k] for k in range(2)]
    z = [max(z[k], 0.0) for k in range(2)]

Z_final = z[0] + z[1]
p_final = [z[k] / Z_final for k in range(2)]
print(f"  Abundancias finais: z_1={z[0]:.4f}, z_2={z[1]:.4f}")
print(f"  Proporcoes finais: p_1={p_final[0]:.4f}, p_2={p_final[1]:.4f}")
check(p_final[1] > p_final[0], "Projeto com maior P (P_2=5) domina (MPP valido sob homogeneidade)")

print()
print(sep)
if falhas == 0:
    print("B3 CONCLUIDO -- todos os testes passaram (0 falhas)")
    print("  Teorema B1: homogeneidade -> Teorema 5 (Fisher-Odum) recuperado")
    print("  Teorema B2: condicao de falha do MPP demonstrada com contraexemplo")
    print("  Simulacao: MPP falha sob heterogeneidade, valida sob homogeneidade")
else:
    print(f"B3 CONCLUIDO -- {falhas} FALHA(S): investigar antes de interpretar")
print(sep)
