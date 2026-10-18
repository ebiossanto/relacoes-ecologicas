# -*- coding: utf-8 -*-
"""
e5_q13.py -- Experimento E5: nao-comutatividade das reducoes (Q13) vs exatidao.

NOTA DE HONESTIDADE (reescrita apos o 1orodape):
O pseudocodigo de docs/ideas/07 referenciava uma "matriz 8x8 do P04" com
autovalores "-0.861862" etc. Essa matriz NAO EXISTE no P04 -- foi invencao
da rodada de ideacao. O P04 contem apenas o contraexemplo 4x4 (B11) e
rho(B+D) = 0.273861. Aqui tudo e construido e verificado explicitamente.

RESULTADO TEORICO QUE MOTIVOU O REDESENO:
lumping por media uniforme (e por media ponderada consistente) e
ASSOCIATIVO -- rotas etapa-a-etapa e direta coincidem trivialmente.
Nao-comutatividade genuina exige um passo de reducao NAO-ASSOCIATIVO.
O passo nao-associativo natural e o ajuste (minimos quadrados) de um
gerador macro a uma trajetória simulada. Este script testa Q13 assim:

  Rota A (etapa-a-etapa): 8 -> 4 (lumping medio) -> simular -> ajustar 2x2
  Rota B (direta):        simular 8 exato -> agregar -> ajustar 2x2
  Controle s = 0 (lumpability forte exata): as duas rotas coincidem.
  s != 0: as rotas divergem (Q13), e a rota direta fica mais perto da
  verdade (erro compoe na rota com passo intermediario).

Python 3.13 stdlib apenas. Regressao vs P04 (B11) obrigatoria.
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
    print(f"{'OK  ' if bom else 'FALHA'}  {nome:<48} num={num:.9g}  ana={ana:.9g}")


def check(cond, msg):
    global falhas
    if not cond:
        falhas += 1
    print(f"{'OK  ' if cond else 'FALHA'}  {msg}")


# ---------------------------------------------------------------------
# 1. REGRESSAO vs P04 (bloco B11 / P01 E-11.6): contraexemplo 4x4
# ---------------------------------------------------------------------
print(sep)
print("E5.1  Regressao vs P04 (B11): gerador 4x4 verificado")
print(sep)
L4 = [[-1.0, 0.0, 1.0, 0.0],
      [0.0, -4.0, 0.0, 4.0],
      [1.0, 0.0, -1.0, 0.0],
      [0.0, 1.0, 0.0, -1.0]]
taxas_A = [L4[0][2] + L4[0][3], L4[1][2] + L4[1][3]]   # A={0,1} -> B={2,3}
ok("taxa x0 -> B (P04: 1)", taxas_A[0], 1.0)
ok("taxa x1 -> B (P04: 4)", taxas_A[1], 4.0)
ok("spread = 3 (P04)", taxas_A[1] - taxas_A[0], 3.0)
check(all(abs(sum(r)) < 1e-12 for r in L4), "L4: linhas somam zero (geradora valida)")
check(all(L4[a][b] >= 0 for a in range(4) for b in range(4) if a != b),
      "L4: fora da diagonal nao negativa")


# ---------------------------------------------------------------------
# 2. FAMILIA 8x8 com spread variavel s (generalizacao de E-11.6)
# ---------------------------------------------------------------------
# 8 microestados, 4 grupos G1..G4 em anel com retorno (preserva o ciclo
# do 4x4). Microestado PAR sai com t*(1+s); IMPPAR com t*(1-s).
#   s = 0 -> lumpability forte exata em todo nivel (controle).
#   s>0   -> spread de saida intra-grupo = 4s (analogo do spread=3).
T_BASE = {
    (0, 1): 1.0, (1, 0): 1.0,
    (1, 2): 4.0, (2, 1): 1.0,
    (2, 3): 1.0, (3, 2): 1.0,
    (3, 0): 1.0, (0, 3): 1.0,
}


def gerador8(s):
    L = [[0.0] * 8 for _ in range(8)]
    for (a, b), t in T_BASE.items():
        for m in (0, 1):
            i, j = 2 * a + m, 2 * b + m          # par->par, impar->impar
            L[i][j] += t * (1.0 + s if m == 0 else 1.0 - s)
    for i in range(8):
        L[i][i] = -sum(L[i][j] for j in range(8) if j != i)
    return L


def eh_geradora(L, n, tol=1e-12):
    return (all(abs(sum(L[i])) <= tol for i in range(n))
            and all(L[i][j] >= -tol for i in range(n) for j in range(n) if i != j))


def lump_medio(L, grupos, n_grupos):
    """Lumping por media uniforme dos fluxos entre grupos."""
    membros = {g: [] for g in range(n_grupos)}
    for idx, g in grupos.items():
        membros[g].append(idx)
    C = [[0.0] * n_grupos for _ in range(n_grupos)]
    for ga in range(n_grupos):
        for gb in range(n_grupos):
            if ga == gb:
                continue
            for i in membros[ga]:
                for j in membros[gb]:
                    C[ga][gb] += L[i][j]
            C[ga][gb] /= len(membros[ga])
        C[ga][ga] = -sum(C[ga][gb] for gb in range(n_grupos) if gb != ga)
    return C


def expm_seriesa(A, x0, t, tol=1e-15, tmax=600):
    """x(t) = exp(At) x0 por serie de Taylor (stdlib)."""
    out = list(x0)
    termo = list(x0)
    for k in range(1, tmax + 1):
        novo = [0.0] * len(x0)
        for i in range(len(x0)):
            acc = 0.0
            for j in range(len(x0)):
                acc += A[i][j] * termo[j]
            novo[i] = acc * t / k
        termo = novo
        out = [o + te for o, te in zip(out, termo)]
        if sum(abs(v) for v in termo) < tol:
            break
    return out


def trajetoria(L, x0, passo=0.01, n_passos=1000):
    """Amostras de 0 a T=10 com passo 0.01 (1001 pontos)."""
    x = list(x0)
    traj = [list(x)]
    for _ in range(n_passos):
        x = expm_seriesa(L, x, passo)
        traj.append(list(x))
    return traj


def ajusta_gerador_2x2(traj, dt):
    """Ajuste LS de C (2x2, linhas somam zero) a dp1/dt = -k p1 + h p2.

    Retorna (k, h) com k = taxa S1->S2 e h = taxa S2->S1.
    dp1/dt por diferencas centrais; LS linear nas amostras.
    """
    n = len(traj)
    # derivadas centrais de p1
    dp = [(traj[i + 1][0] - traj[i - 1][0]) / (2 * dt) for i in range(1, n - 1)]
    p1 = [traj[i][0] for i in range(1, n - 1)]
    p2 = [traj[i][1] for i in range(1, n - 1)]
    # sistema normal 2x2 para min sum (dp + k p1 - h p2)^2
    a11 = sum(v * v for v in p1)
    a12 = -sum(u * v for u, v in zip(p1, p2))
    a22 = sum(v * v for v in p2)
    b1 = -sum(u * v for u, v in zip(p1, dp))
    b2 = sum(u * v for u, v in zip(p2, dp))
    det = a11 * a22 - a12 * a12
    k = (b1 * a22 - b2 * a12) / det
    h = (a11 * b2 - a12 * b1) / det
    return k, h


def simula_2x2(k, h, p1_0, passo=0.01, n_passos=1000):
    C = [[-k, k], [h, -h]]
    return trajetoria(C, [p1_0, 1.0 - p1_0], passo, n_passos)


def dist_traj(traj_a, traj_b, idx=0):
    return math.sqrt(sum((ta[idx] - tb[idx]) ** 2 for ta, tb in zip(traj_a, traj_b))
                     / len(traj_a))


# ---------------------------------------------------------------------
# 3. TESTE CENTRAL DE Q13: rotas com ajuste nao-associativo
# ---------------------------------------------------------------------
G1 = {i: i // 2 for i in range(8)}        # 8 -> 4
G2 = {i: i // 4 for i in range(8)}        # 8 -> 2 direto

x0_enviesado = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]   # massa so em x0 (par)
# NOTA: a distribuicao uniforme 0.125*8 e ESTACIONARIA neste anel (s=0),
# dando trajetoria constante e ajuste singular. Usa-se um caso misto
# nao-degenerado: metade da massa em x0 (S1), metade em x4 (S2).
x0_misto = [0.5, 0.0, 0.0, 0.0, 0.5, 0.0, 0.0, 0.0]

for s in (0.0, 0.25, 0.75):
    print()
    print(sep)
    print(f"E5.2  Familia 8x8 com s = {s}")
    print(sep)
    L8 = gerador8(s)
    check(eh_geradora(L8, 8), "L8: geradora valida (linhas somam 0, off-diag >= 0)")

    # spread intra-grupo: saida total de x0 (par) menos x1 (impar) em G1
    saida_par = -L8[0][0]
    saida_impar = -L8[1][1]
    ok("spread intra-grupo G1 = 4s", saida_par - saida_impar, 4.0 * s)

    C4 = lump_medio(L8, G1, 4)
    check(eh_geradora(C4, 4), "C4 (8->4 medio): geradora valida")

    for nome_ic, x0 in (("enviesado", x0_enviesado), ("misto", x0_misto)):
        # Rota B (direta): simular 8 exato -> agregar para S1=x0..x3, S2=x4..x7
        traj_verdade = trajetoria(L8, x0)
        traj_agg = [[sum(t[0:4]), sum(t[4:8])] for t in traj_verdade]
        k_d, h_d = ajusta_gerador_2x2(traj_agg, 0.01)

        # Rota A (etapa a etapa): simular C4 -> agregar G1+G2 vs G3+G4 -> ajustar
        x0_4 = [sum(x0[2 * g:2 * g + 2]) for g in range(4)]
        traj4 = trajetoria(C4, x0_4)
        traj4_agg = [[t[0] + t[1], t[2] + t[3]] for t in traj4]
        k_e, h_e = ajusta_gerador_2x2(traj4_agg, 0.01)

        d_rotas = abs(k_d - k_e) + abs(h_d - h_e)

        # simulacoes dos geradores ajustados (a partir da mesma condicao)
        p1_0 = sum(x0[0:4])
        traj_kd = simula_2x2(k_d, h_d, p1_0)
        traj_ke = simula_2x2(k_e, h_e, p1_0)
        d_traj = dist_traj(traj_kd, traj_ke)

        # erro de cada rota contra a verdade agregada
        err_direta = dist_traj(simula_2x2(k_d, h_d, p1_0), traj_agg)
        err_etapas = dist_traj(simula_2x2(k_e, h_e, p1_0), traj_agg)

        print(f"    [{nome_ic}] rota direta : k={k_d:.6f} h={h_d:.6f} "
              f"(erro vs verdade = {err_direta:.6f})")
        print(f"    [{nome_ic}] rota etapas: k={k_e:.6f} h={h_e:.6f} "
              f"(erro vs verdade = {err_etapas:.6f})")
        print(f"    [{nome_ic}] d(rotas, |dk|+|dh|) = {d_rotas:.9f}   "
              f"d(trajetorias) = {d_traj:.9f}")

        if s == 0.0:
            check(d_rotas < 1e-6,
                  f"s=0, x0 {nome_ic}: ajustes coincidem (controle exato)")
        elif nome_ic == "enviesado":
            check(d_rotas > 1e-6,
                  f"s={s}, x0 enviesado: NAO-COMUTATIVIDADE (Q13)")
            check(err_direta < err_etapas,
                  f"s={s}: rota direta mais perto da verdade "
                  "(erro compoe no passo intermediario)")

# ---------------------------------------------------------------------
# 4. NAO-MARKOVIANIDADE (teste OPERACIONAL, fiel a E-11.6)
# ---------------------------------------------------------------------
# Enunciado de E-11.6: "se o sistema acabou de entrar em A por um caminho
# que favorece x0, a probabilidade de sair difere daquela apos uma historia
# que favorece x1. O macroestado A, sozinho, nao contem informacao
# suficiente para prever a proxima transicao."
#
# Teste: mesmo estado macro (toda a massa no grupo G1), porem distribuicao
# interna PAR (rapido) vs IMPAR (lento). Se a evolucao macro futura difere,
# o macroestado nao determina o futuro -> nao-Markoviano.
# Controle s=0: par e impar tem a mesma taxa de saida -> macro evolucao
# identica -> Markoviano.
#
# (Descartado: ajustar um C constante a trajetoria agregada. A trajetoria
# agregada vive numa curva 1D no simplex, tornando o ajuste sub-determinado
# -- res_iduo ~ 0 mesmo quando nao-Markoviano. Artefato, nao fisica.)
print()
print(sep)
print("E5.3  Nao-Markovianidade operacional: par vs impar no mesmo macroestado")
print(sep)
G1 = {i: i // 2 for i in range(8)}
for s in (0.0, 0.25, 0.75):
    L8 = gerador8(s)
    # macro: todo o Grupo 1 (prob 1). Micro: (A) toda em x0=par, (B) toda em x1=impar.
    x0_par = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    x0_impar = [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    tA = trajetoria(L8, x0_par)
    tB = trajetoria(L8, x0_impar)
    # probabilidade macro de ainda estar em G1 = p(x0)+p(x1); comparar nos 1os passos
    macro_A = [t[0] + t[1] for t in tA]
    macro_B = [t[0] + t[1] for t in tB]
    d_macro = max(abs(a - b) for a, b in zip(macro_A, macro_B))

    # taxa de saida micro (para calibrar): par vs impar em G1
    saida_par = -L8[0][0]
    saida_impar = -L8[1][1]
    print(f"    s={s}: taxa saida G1 par={saida_par:.4f} impar={saida_impar:.4f}  "
          f"||macro_A - macro_B||_inf = {d_macro:.9f}")
    if s == 0.0:
        check(abs(saida_par - saida_impar) < 1e-12,
              "s=0: par e impar tem a mesma taxa de saida (lumpable)")
        check(d_macro < 1e-9,
              "s=0: mesmo macroestado -> mesma evolucao macro (Markoviano)")
    else:
        check(abs(saida_par - saida_impar) > 1e-9,
              f"s={s}: par != impar (lumpability forte violada)")
        check(d_macro > 1e-6,
              f"s={s}: mesmo macroestado mas evolucoes DIFEREM (nao-Markoviano -- E-11.6)")

print()
print(sep)
if falhas == 0:
    print("E5 CONCLUIDO -- todos os controles e testes passaram (0 falhas)")
else:
    print(f"E5 CONCLUIDO -- {falhas} FALHA(S): investigar antes de interpretar")
print(sep)
