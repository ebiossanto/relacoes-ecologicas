# -*- coding: utf-8 -*-
"""
lib_rede.py -- Biblioteca compartilhada para experimentos E2/E3/E4.

Funcoes:
  - mult(A, x): multiplicacao matriz-vetor
  - mat_mult(A, B): multiplicacao de matrizes
  - mat_add(A, B): soma de matrizes
  - mat_scalar(A, c): multiplicacao por escalar
  - identidade(n): matriz identidade
  - power_iter(A, x0, n_iter): autovalor dominante (Perron) + autovetor
  - eigenvalues_2x2(A): autovalores de matriz 2x2 (formula fechada)
  - simulate_euler(A, x0, dt, n_steps): integracao Euler de dx/dt = A x
  - simulate_taylor(A, x0, t): x(t) = exp(At) x0 via serie de Taylor
  - lump(L, groups, n_groups): lumping por media uniforme (Kemeny-Snell medio)
  - throughflow(T_list, F): calcula throughflow de cada compartimento
  - fci(T, F): Finn Cycling Index
  - ascendencia(T, F): ascendencia de Ulanowicz
  - stat_dist(A): distribuicao estacionaria (resolve pi A = 0)
  - parse_ena_csv(path): parser de rede ENA em CSV

Python 3.13 stdlib apenas.
"""
import math, csv, os


# ---------------------------------------------------------------------
# Algebra linear basica
# ---------------------------------------------------------------------
def mult(A, x):
    """Multiplicacao matriz-vetor: (A x)_i = sum_j A[i][j] * x[j]."""
    n = len(A)
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(n)]


def mat_mult(A, B):
    """Multiplicacao de matrizes A (m x n) * B (n x p)."""
    m = len(A)
    n = len(B[0]) if B else 0
    p = len(B)
    C = [[0.0] * n for _ in range(m)]
    for i in range(m):
        for k in range(p):
            if A[i][k] != 0:
                aik = A[i][k]
                for j in range(n):
                    C[i][j] += aik * B[k][j]
    return C


def mat_add(A, B):
    """Soma de matrizes."""
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scalar(A, c):
    """Multiplicacao por escalar."""
    return [[A[i][j] * c for j in range(len(A[0]))] for i in range(len(A))]


def identidade(n):
    """Matriz identidade n x n."""
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def transposta(A):
    """Transposta de A."""
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


# ---------------------------------------------------------------------
# Autovalores
# ---------------------------------------------------------------------
def eigenvalues_2x2(A):
    """Autovalores de matriz 2x2 via formula fechada."""
    a, b = A[0][0], A[0][1]
    c, d = A[1][0], A[1][1]
    tr = a + d
    det = a * d - b * c
    disc = tr * tr - 4 * det
    if disc >= 0:
        sq = math.sqrt(disc)
        return (tr + sq) / 2.0, (tr - sq) / 2.0
    else:
        sq = math.sqrt(-disc)
        return complex(tr / 2.0, sq / 2.0), complex(tr / 2.0, -sq / 2.0)


def power_iter(A, x0=None, n_iter=1000, tol=1e-12):
    """
    Iteracao de potencia: retorna (autovalor_dominante, autovetor).
    Para matrizes com autovalor dominante real positivo.
    """
    n = len(A)
    if x0 is None:
        x0 = [1.0] * n
    x = [v for v in x0]
    # normalizar
    norm = math.sqrt(sum(v * v for v in x))
    x = [v / norm for v in x]
    lam = 0.0
    for _ in range(n_iter):
        y = mult(A, x)
        new_norm = math.sqrt(sum(v * v for v in y))
        if new_norm < 1e-15:
            return 0.0, x
        x_new = [v / new_norm for v in y]
        # estimar autovalor via Rayleigh quotient
        lam_new = sum(x[i] * mult(A, x)[i] for i in range(n)) / sum(x[i] * x[i] for i in range(n))
        if abs(lam_new - lam) < tol:
            lam = lam_new
            x = x_new
            break
        lam = lam_new
        x = x_new
    return lam, x


def spectral_radius(A):
    """Raio espectral via power iteration (aproximacao para autovalor dominante)."""
    lam, _ = power_iter(A)
    return abs(lam)


# ---------------------------------------------------------------------
# Integracao de ODE: dx/dt = A x
# ---------------------------------------------------------------------
def simulate_euler(A, x0, dt, n_steps):
    """Integracao de Euler: x_{k+1} = x_k + dt * A x_k."""
    x = [v for v in x0]
    traj = [list(x)]
    for _ in range(n_steps):
        dx = mult(A, x)
        x = [x[i] + dt * dx[i] for i in range(len(x))]
        traj.append(list(x))
    return traj


def simulate_taylor(A, x0, t, tol=1e-15, tmax=500):
    """x(t) = exp(At) x0 via serie de Taylor com truncamento adaptativo."""
    x = [v for v in x0]
    out = [v for v in x0]
    termo = [v for v in x0]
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


def trajetoria(A, x0, passo=0.01, n_passos=1000):
    """Trajetoria de 0 a T com passo uniforme, via Taylor por passo."""
    x = [v for v in x0]
    traj = [list(x)]
    for _ in range(n_passos):
        x = simulate_taylor(A, x, passo)
        traj.append(list(x))
    return traj


# ---------------------------------------------------------------------
# Lumping (Kemeny-Snell medio)
# ---------------------------------------------------------------------
def lump(L, grupos, n_grupos):
    """
    Lumping por media uniforme dos fluxos entre grupos.
    grupos: dict {indice_micro: indice_grupo}
    """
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


def lump_ponderado(L, grupos, n_grupos, pesos):
    """
    Lumping ponderado por distribuicao de pesos.
    C[ga][gb] = (sum_i pesos[i]*sum_j L[i][j]) / (sum_i pesos[i]) para i in ga, j in gb
    """
    membros = {g: [] for g in range(n_grupos)}
    for idx, g in grupos.items():
        membros[g].append(idx)
    C = [[0.0] * n_grupos for _ in range(n_grupos)]
    for ga in range(n_grupos):
        w_ga = sum(pesos[i] for i in membros[ga])
        if w_ga == 0:
            w_ga = 1.0
        for gb in range(n_grupos):
            if ga == gb:
                continue
            acc = 0.0
            for i in membros[ga]:
                for j in membros[gb]:
                    acc += pesos[i] * L[i][j]
            C[ga][gb] = acc / w_ga
        C[ga][ga] = -sum(C[ga][gb] for gb in range(n_grupos) if gb != ga)
    return C


# ---------------------------------------------------------------------
# Throughflow e indices de rede
# ---------------------------------------------------------------------
def throughflow_from_F(F, respiration=None, export=None, accum=None):
    """
    Throughflow T_i = sum_j F_ij + R_i + E_i + BA_i
    (soma de saidas como presa + respiracao + exportacao + acumulacao).
    """
    n = len(F)
    T = [0.0] * n
    for i in range(n):
        T[i] = sum(F[i][j] for j in range(n))
        if respiration:
            T[i] += respiration[i]
        if export:
            T[i] += export[i]
        if accum:
            T[i] += accum[i]
        if T[i] <= 0:
            T[i] = 1.0
    return T


def fci(T, F):
    """
    Finn Cycling Index: FCI = (tr(N) - n) / tr(N), N = (I - G)^-1
    G[j,i] = F_ij / T_i
    """
    n = len(T)
    G = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if T[i] > 0:
                G[j][i] = F[i][j] / T[i]
    M = [[(1.0 if i == j else 0.0) - G[i][j] for j in range(n)] for i in range(n)]
    # inversao Gauss-Jordan
    aug = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        if abs(pv) < 1e-12:
            return None
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r != col:
                f = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= f * aug[col][j]
    N = [row[n:] for row in aug]
    tr = sum(N[i][i] for i in range(n))
    return (tr - n) / tr if tr != 0 else 0.0


def ascendencia(T, F):
    """
    Ascendencia de Ulanowicz: A = TST * I
    I = sum_ij (F_ij/TST) * log(F_ij * TST / (T_i * T_j))
    TST = sum_ij F_ij
    """
    n = len(T)
    TST = sum(F[i][j] for i in range(n) for j in range(n))
    if TST <= 0:
        return 0.0, 0.0, 0.0
    I = 0.0
    for i in range(n):
        for j in range(n):
            if F[i][j] > 0 and T[i] > 0 and T[j] > 0:
                I += (F[i][j] / TST) * math.log(F[i][j] * TST / (T[i] * T[j]))
    A = TST * I
    # capacidade C = TST * H, H = -sum (T_i/TST) log(T_i/TST)
    H = 0.0
    for i in range(n):
        if T[i] > 0:
            p = T[i] / TST
            H -= p * math.log(p)
    C = TST * H
    Phi = C - A
    return A, C, Phi


# ---------------------------------------------------------------------
# Distribuicao estacionaria
# ---------------------------------------------------------------------
def stat_dist(A):
    """
    Resolve pi A = 0, sum(pi) = 1 (distribuicao estacionaria).
    Sistema linear: A^T pi^T = 0 com restricao sum pi = 1.
    """
    n = len(A)
    # montar sistema: n equacoes (n-1 de A^T + 1 de soma)
    M = []
    for j in range(n - 1):
        row = [A[i][j] for i in range(n)] + [0.0]  # pi . coluna j de A = 0
        M.append(row)
    M.append([1.0] * n + [1.0])  # sum pi = 1
    # resolver por Gauss-Jordan
    aug = [row[:] for row in M]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]) if col < len(aug[r]) else 0)
        if col >= len(aug):
            break
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        if abs(pv) < 1e-15:
            continue
        for j in range(n + 1):
            aug[col][j] /= pv
        for r in range(n):
            if r != col:
                f = aug[r][col]
                for j in range(n + 1):
                    aug[r][j] -= f * aug[col][j]
    pi = [aug[i][n] for i in range(n)]
    # normalizar
    s = sum(pi)
    if s != 0:
        pi = [p / s for p in pi]
    return pi


# ---------------------------------------------------------------------
# Parser ENA (CSV simples)
# ---------------------------------------------------------------------
def parse_ena_csv(path):
    """
    Le uma rede ENA em formato CSV com colunas: from, to, flow.
    Retorna (nodes, flows_dict).
    """
    nodes = set()
    flows = {}
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            src = row['from'].strip()
            dst = row['to'].strip()
            val = float(row['flow'])
            nodes.add(src)
            nodes.add(dst)
            flows[(src, dst)] = flows.get((src, dst), 0.0) + val
    node_list = sorted(nodes)
    idx = {name: i for i, name in enumerate(node_list)}
    n = len(node_list)
    F = [[0.0] * n for _ in range(n)]
    for (src, dst), val in flows.items():
        F[idx[src]][idx[dst]] = val
    return node_list, F


# ---------------------------------------------------------------------
# Utilitarios
# ---------------------------------------------------------------------
def mat_norm(A):
    """Norma de Frobenius."""
    return math.sqrt(sum(A[i][j] ** 2 for i in range(len(A)) for j in range(len(A[0]))))


def dist_matrices(A, B):
    """Distancia de Frobenius entre duas matrizes."""
    return math.sqrt(sum((A[i][j] - B[i][j]) ** 2 for i in range(len(A)) for j in range(len(A[0]))))
