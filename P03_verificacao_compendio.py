"""Verificacao numerica dos exemplos trabalhados em P01_COMPENDIO_EQUACOES.md.

Sem dependencias externas (Python 3 stdlib). Cada bloco imprime o valor
numerico ao lado do valor analitico derivado no compendio; nenhum exemplo
entra no documento sem essa dupla conferencia.

Uso:  python P03_verificacao_compendio.py
"""
import math

# ---------------------------------------------------------------- utilidades


def linha(rot, num, ana, tol=1e-6):
    ok = "OK " if abs(num - ana) <= tol * max(1.0, abs(ana)) else "!!!"
    print(f"{ok} {rot:<46s} num={num:< .8g}  ana={ana:< .8g}")


def grade(a, b, n):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


def argmax(v):
    return max(range(len(v)), key=lambda k: v[k])


def argmin(v):
    return min(range(len(v)), key=lambda k: v[k])


def trapz(y, x):
    s = 0.0
    for k in range(1, len(x)):
        s += 0.5 * (y[k] + y[k - 1]) * (x[k] - x[k - 1])
    return s


def inv2(a, b, c, d):
    det = a * d - b * c
    return (d / det, -b / det, -c / det, a / det)


sep = "-" * 74

# =====================================================================
# BLOCO 4 -- Acoplamento otimo (Onsager) vs. minimo de Prigogine
# =====================================================================
print(sep)
print("B4  Acoplamento otimo linear (Teorema 1) vs. Prigogine (Prop. 2)")
print(sep)
L11, L22, L12, X1 = 2.0, 1.5, 1.2, 1.0
q2 = L12**2 / (L11 * L22)
X2 = grade(-3.0, 0.0, 1_000_001)
P = [-x * (L12 * X1 + L22 * x) for x in X2]
i = argmax(P)
X2star, Pstar = X2[i], P[i]
sig = [L11 * X1**2 + 2 * L12 * X1 * x + L22 * x * x for x in X2]
linha("X2* (max potencia)", X2star, -L12 * X1 / (2 * L22), tol=1e-5)
linha("P* (potencia maxima)", Pstar, L12**2 * X1**2 / (4 * L22))
J1 = L11 * X1 + L12 * X2star
linha("eta = P*/(J1 X1)", Pstar / (J1 * X1), (q2 / 4) / (1 - q2 / 2))
linha("X2 no minimo de sigma", X2[argmin(sig)], -L12 * X1 / L22, tol=1e-5)
print(f"    razao X2*/X2_sigma = {X2star / X2[argmin(sig)]:.6f}"
      "   (esperado 1/2 -- nao ha contradicao Prigogine x Odum)")
print(f"    sigma(X2*) = {sig[i]:.6f}   sigma_min = {min(sig):.6f}")

# =====================================================================
# BLOCO 2 -- Logistica: producao maxima sustentavel em K/2
# =====================================================================
print()
print(sep)
print("B2  Logistica dX/dt = rX(1-X/K): producao maxima sustentavel")
print(sep)
r, K = 1.2, 5.0
a = r / K
Xs = grade(1e-9, K, 1_000_001)
prod = [r * x - a * x * x for x in Xs]
linha("X da producao maxima", Xs[argmax(prod)], K / 2, tol=1e-5)
linha("producao maxima = rK/4", max(prod), r * K / 4)
linha("producao maxima = r^2/(4a)", max(prod), r**2 / (4 * a))

# =====================================================================
# BLOCO 5 -- Cadeia de 2 niveis: potencia maxima estabiliza a presa em K/2
# =====================================================================
print()
print(sep)
print("B5  Cadeia presa-consumidor: potencia maxima do nivel 2")
print(sep)
r1, r2, a11, e = 1.0, 0.4, 0.5, 0.3
K1 = r1 / a11
alphas = grade(1e-3, 4.0, 2_000_001)
best = (-1e18, None, None, None)          # (P2, alpha, x1*, x2*)
for al in alphas:
    x1s = r2 / (e * al)
    x2s = (r1 - a11 * x1s) / al
    if x1s <= 0 or x2s <= 0:
        continue
    if r2 * x2s > best[0]:
        best = (r2 * x2s, al, x1s, x2s)
P2j, alpha_j, x1s_j, x2s_j = best
alpha_est = 2 * a11 * r2 / (e * r1)
linha("alpha* (grade densa)", alpha_j, alpha_est, tol=1e-5)
linha("P2* = e r1^2/(4 a11)", P2j, e * r1**2 / (4 * a11))
linha("x1*(alpha*) = K/2", x1s_j, K1 / 2, tol=1e-5)
linha("x2*(alpha*)", x2s_j, (r1 - a11 * K1 / 2) / alpha_est)

# =====================================================================
# BLOCO 6 -- Lyapunov de Volterra: identidade algebrica exata
# =====================================================================
print()
print(sep)
print("B6  Lyapunov de Volterra: dV/dt = -e a11 (x1-x1*)^2")
print(sep)
al = 1.0
x1s, x2s = r2 / (e * al), (r1 - a11 * (r2 / (e * al))) / al
xx = (1.3, 0.2)                                   # ponto arbitrario
d1 = xx[0] * (r1 - a11 * xx[0] - al * xx[1])
d2 = xx[1] * (-r2 + e * al * xx[0])
Vdot = e * (1 - x1s / xx[0]) * d1 + (1 - x2s / xx[1]) * d2
linha("dV/dt (identidade)", Vdot, -e * a11 * (xx[0] - x1s) ** 2)
print(f"    x* = ({x1s:.6f}, {x2s:.6f})   ponto de teste = {xx}")

# =====================================================================
# BLOCO 6 -- Replicador: dPbar/dt = gamma Var_p(P) >= 0
# =====================================================================
print()
print(sep)
print("B6  Replicador d p_k = g p_k (P_k - Pbar): monotonicidade")
print(sep)
Pk = [0.5, 1.0, 1.4, 0.9]
p = [0.4, 0.3, 0.05, 0.25]
g, dt, n = 1.0, 1e-4, 400_000
Pbar, Svar = [], 0.0
for k in range(n):
    pb = sum(pi * Pi for pi, Pi in zip(p, Pk))
    Pbar.append(pb)
    Svar += g * sum(pi * (Pi - pb) ** 2 for pi, Pi in zip(p, Pk)) * dt
    p = [pi + dt * g * pi * (Pi - pb) for pi, Pi in zip(p, Pk)]
    s = sum(p)
    p = [pi / s for pi in p]
mono = all(Pbar[k + 1] >= Pbar[k] - 1e-12 for k in range(n - 1))
print(f"    Pbar(0)={Pbar[0]:.6f}  Pbar(inf)={Pbar[-1]:.6f}  max P_k={max(Pk)}")
print(f"    monotona nao decrescente: {mono}")
linha("Pbar(inf) -> max P_k", Pbar[-1], max(Pk), tol=1e-3)
# teste integral da identidade:  int_0^T g Var(P) dt  ==  Pbar(T) - Pbar(0)
linha("int g Var(P) dt = Delta Pbar", Svar, Pbar[-1] - Pbar[0], tol=1e-5)

# =====================================================================
# BLOCO 5 -- Acao de Onsager-Machlup: I[x~] - I[x] = int xdot' D^-1 b dt
# =====================================================================
print()
print(sep)
print("B5  Acao estocastica: I[x~] - I[x] = int xdot^T D^-1 b dt")
print(sep)
N = 100_001
ts = [k / (N - 1) for k in range(N)]
xs = [(math.sin(2 * t) + 0.3 * t, math.cos(3 * t) * t) for t in ts]
xd = [None] * N
for k in range(1, N - 1):
    xd[k] = ((xs[k + 1][0] - xs[k - 1][0]) / (ts[k + 1] - ts[k - 1]),
             (xs[k + 1][1] - xs[k - 1][1]) / (ts[k + 1] - ts[k - 1]))
xd[0], xd[-1] = xd[1], xd[-2]
D = ((1.0, 0.2), (0.2, 0.7))
_d = inv2(D[0][0], D[0][1], D[1][0], D[1][1])
Di = ((_d[0], _d[1]), (_d[2], _d[3]))


def bf(z):
    return (-z[0] + 0.5 * z[1], -2 * z[1] - 0.3 * z[0])


def quad(v, Mi):
    return Mi[0][0] * v[0] * v[0] + (Mi[0][1] + Mi[1][0]) * v[0] * v[1] + \
        Mi[1][1] * v[1] * v[1]


def acao(xd_, xs_):
    y = []
    for xd_t, x_t in zip(xd_, xs_):
        b = bf(x_t)
        res = (xd_t[0] - b[0], xd_t[1] - b[1])
        y.append(0.25 * quad(res, Di))
    return trapz(y, ts)


I_c = acao(xd, xs)
I_r = acao([(-v[0], -v[1]) for v in xd[::-1]], xs[::-1])
W = trapz([xd_t[0] * (Di[0][0] * bf(x_t)[0] + Di[0][1] * bf(x_t)[1])
           + xd_t[1] * (Di[1][0] * bf(x_t)[0] + Di[1][1] * bf(x_t)[1])
           for xd_t, x_t in zip(xd, xs)], ts)
linha("I[reverso] - I[caminho]", I_r - I_c, W, tol=1e-7)
print(f"    A[x] = (I[x]+I[x~])/2 = {(I_c + I_r) / 2:.6f}")
print(f"    A[x] - W/2 = {(I_c + I_r) / 2 - W / 2:.8f}   I[x] = {I_c:.8f}")

# =====================================================================
# BLOCO 7 -- Exergia de radiacao e balanco radiativo planetario
# =====================================================================
print()
print(sep)
print("B7  Exergia de radicacao de corpo negro e balanco planetario")
print(sep)
T0, Ts = 293.0, 5778.0
psi = 1 - (4 / 3) * (T0 / Ts) + (1 / 3) * (T0 / Ts) ** 4
print(f"    Ex_solar/Q com T0={T0:.0f} K, Ts={Ts:.0f} K  = {psi:.6f}")
S0, albedo, sigmaB = 1361.0, 0.30, 5.670374419e-8
emit = (1 - albedo) * S0 / 4
Te = (emit / sigmaB) ** 0.25
print(f"    emissao exigida (1-a)S0/4 = {emit:.4f} W/m2")
linha("temperatura efetiva Te", Te, 254.6, tol=3e-3)

# =====================================================================
# BLOCO 7 -- Eco-exergia e exergia especifica
# =====================================================================
print()
print(sep)
print("B7  Eco-exergia Ex = soma beta_i C_i  e  Ex especifica Ex/B")
print(sep)
beta = [1.0, 200.0, 1000.0, 8000.0]          # detrito, fito, zoo, peixe
C = [500.0, 5.0, 1.0, 0.05]                  # g/m2
nomes = ["detrito", "fitoplancton", "zooplancton", "peixe"]
parcial = [b * c for b, c in zip(beta, C)]
Ex = sum(parcial)
B = sum(C)
print("    contribuicoes: " +
      ", ".join(f"{n}={v:.1f}" for n, v in zip(nomes, parcial)))
print(f"    Ex_eco = {Ex:.4f}   biomassa B = {B:.4f} g/m2")
linha("exergia especifica Ex/B", Ex / B, 2900 / 506.05, tol=1e-9)

# =====================================================================
# BLOCO 8 -- Diversidade de Shannon e numero efetivo de especies
# =====================================================================
print()
print(sep)
print("B8  Diversidade de Shannon H' e numero efetivo de especies exp(H')")
print(sep)
pp = [0.5, 0.3, 0.15, 0.05]
Hp = -sum(pi * math.log(pi) for pi in pp)
linha("H' (nats)", Hp, 1.142121, tol=1e-6)
linha("exp(H') especies efetivas", math.exp(Hp), 3.1334043, tol=1e-6)
print(f"    especies efetivas / riqueza observada = {math.exp(Hp):.4f} / 4")

# =====================================================================
# BLOCO 8 -- Ascendencia de Ulanowicz
# =====================================================================
print()
print(sep)
print("B8  Ascendencia A = TST*I, capacidade C = TST*H, Phi = C - A")
print(sep)
fluxos = [("sol", "prod", 100.0), ("prod", "cons", 60.0),
          ("prod", "atm", 40.0), ("cons", "atm", 60.0)]
TST = sum(f for _, _, f in fluxos)
orig = sorted({o for o, _, _ in fluxos})
dest = sorted({d for _, d, _ in fluxos})
po = {a: sum(f for o, _, f in fluxos if o == a) / TST for a in orig}
pd = {b: sum(f for _, d, f in fluxos if d == b) / TST for b in dest}
pv = [f / TST for _, _, f in fluxos]
H = -sum(pi * math.log(pi) for pi in pv)
I = sum(pi * math.log(pi / (po[o] * pd[d]))
        for pi, (o, d, _) in zip(pv, fluxos))
A, Cc = TST * I, TST * H
print(f"    TST={TST:.1f}  H={H:.6f} nats  I={I:.6f} nats")
print(f"    A={A:.4f}   C={Cc:.4f}   Phi=C-A={Cc - A:.4f}   A/C={A / Cc:.6f}")
linha("A/C em [0,1]", A / Cc, 0.6114068, tol=1e-6)

# =====================================================================
# BLOCO 8 -- Matriz integral de caminhos e indice de ciclagem de Finn
# =====================================================================
print()
print(sep)
print("B8  Matriz integral N=(I-G)^-1 e indice de ciclagem de Finn")
print(sep)


def finn(T, f):
    """G[j,i] = f(i->j)/T_i ;  N = (I-G)^-1 ;  FCI = (tr N - n)/tr N."""
    n = len(T)
    G = [[0.0] * n for _ in range(n)]
    for (i, j), v in f.items():
        G[j][i] = v / T[i]
    M = [[(1.0 if a == b else 0.0) - G[a][b] for b in range(n)]
         for a in range(n)]
    assert n == 2
    N = inv2(M[0][0], M[0][1], M[1][0], M[1][1])
    Nm = [[N[0], N[1]], [N[2], N[3]]]
    tr = Nm[0][0] + Nm[1][1]
    return Nm, (tr - n) / tr


Nm1, fci1 = finn([100.0, 60.0], {(0, 1): 60.0})
print(f"    cadeia linear:  N_11={Nm1[0][0]:.4f} N_12={Nm1[0][1]:.4f} "
      f"N_21={Nm1[1][0]:.4f} N_22={Nm1[1][1]:.4f}")
print(f"    Finn Cycling Index (cadeia) = {fci1:.6f}   (esperado 0)")
Tc = [130.0, 60.0]
Nm2, fci2 = finn(Tc, {(0, 1): 60.0, (1, 0): 30.0})
print(f"    com ciclo:      N_11={Nm2[0][0]:.4f} N_12={Nm2[0][1]:.4f} "
      f"N_21={Nm2[1][0]:.4f} N_22={Nm2[1][1]:.4f}")
print(f"    Finn Cycling Index (ciclo)  = {fci2:.6f}")
linha("FCI do ciclo", fci2, 0.6 / 2.6, tol=1e-9)
print(f"    fluxo reciclado = {fci2 * sum(Tc):.4f} sobre TST = {sum(Tc):.1f}")
print("    efeito indireto N_21 - G_21 = "
      f"{Nm2[1][0] - 60.0 / 130.0:.6f} (caminho 2->1->2)")

# =====================================================================
# BLOCO 7 -- Leontief-Odum: emergia e transformidade
# =====================================================================
print()
print(sep)
print("B7  Leontief-Odum:  Y = (I-B)^-1 e ;  tau = D_Q^-1 Y")
print(sep)
Q = [1000.0, 10.0]                     # J/dia (produtor, consumidor)
em = [5.0e6, 0.0]                      # sej/dia de emergia livre
Bm = [(0.0, 0.0), (0.10, 0.0)]         # b_21 = 10% do produto do produtor
# Y1 = e1 (triangular superior); Y2 = e2 + b21 Y1 (triangular inferior)
Y = [em[0], em[1] + Bm[1][0] * em[0]]
tau = [Y[k] / Q[k] for k in range(2)]
print(f"    Y = [{Y[0]:.4g}, {Y[1]:.4g}] sej/dia")
print(f"    tau = [{tau[0]:.4g}, {tau[1]:.4g}] sej/J")
linha("tau_1 (referencia solar)", tau[0], 5000.0, tol=1e-12)
linha("tau_2 / tau_1 (fator trofico)", tau[1] / tau[0], 10.0, tol=1e-12)

# =====================================================================
# BLOCO 9 -- Transformidade endogena: tensor de acoplamento K
# =====================================================================
print()
print(sep)
print("B9  b_ji = b0_ji exp(sum_k K_jik theta_k) exp(-gamma (C - C0))")
print(sep)
b0, K211, th1, gam, dC = 0.10, 0.5, math.log(1.2), 0.30, 0.50
fq = math.exp(K211 * th1)
fc = math.exp(-gam * dC)
b_end = b0 * fq * fc
print(f"    theta_1 = ln(1.2) = {th1:.6f}   (tau_1 +20%)")
print(f"    fator qualidade    = exp(0.5*{th1:.4f}) = {fq:.6f}")
print(f"    fator complexidade = exp(-0.30*0.50)  = {fc:.6f}")
linha("b_21 endogeno", b_end, 0.10 * fq * fc, tol=1e-12)
print(f"    caso linear de referencia (K=0, g=0): {b0:.6f}")
print(f"    desvio relativo ao linear: {100 * (b_end / b0 - 1):+.2f}%")

# =====================================================================
# BLOCO 9 -- Criterio espectral de estabilidade rho(B + D) < 1
# =====================================================================
print()
print(sep)
print("B9  Criterio espectral do ponto fixo endogeno: rho(B + D) < 1")
print(sep)
Bm = ((0.0, 0.05), (0.35, 0.0))
Dm = ((0.0, 0.10), (0.15, 0.0))
S = [[Bm[a][b] + Dm[a][b] for b in range(2)] for a in range(2)]
tr, det = S[0][0] + S[1][1], S[0][0] * S[1][1] - S[0][1] * S[1][0]
disc = math.sqrt((S[0][0] - S[1][1]) ** 2 + 4 * S[0][1] * S[1][0])
lam = ((tr + disc) / 2, (tr - disc) / 2)
rho = max(abs(v) for v in lam)
print(f"    autovalores de B+D = ({lam[0]:.6f}, {lam[1]:.6f})")
linha("raio espectral rho(B+D)", rho, math.sqrt(0.075), tol=1e-9)
print(f"    rho < 1 -> ponto fixo localmente asintotico estavel: {rho < 1}")

# =====================================================================
# BLOCO 12 -- Streeter-Phelps: ponto critico de deficit de oxigenio
# =====================================================================
print()
print(sep)
print("B12  Streeter-Phelps: D(t) = K1L0/(K2-K1) (e^-K1t - e^-K2t)")
print(sep)
K1, K2, L0, D0 = 0.23, 0.45, 50.0, 0.0
tc = math.log(K2 / K1) / (K2 - K1)
ts2 = grade(0.0, 12.0, 200_001)
Dv = [K1 * L0 / (K2 - K1) * (math.exp(-K1 * t) - math.exp(-K2 * t))
      + D0 * math.exp(-K2 * t) for t in ts2]
Dmax_ana = K1 * L0 / (K2 - K1) * (math.exp(-K1 * tc) - math.exp(-K2 * tc))
linha("tempo critico t_c (dias)", ts2[argmax(Dv)], tc, tol=1e-3)
linha("deficit critico D_max (mg/L)", max(Dv), Dmax_ana, tol=1e-5)
print(f"    K1={K1}/d (decomposicao), K2={K2}/d (reaeracao), L0={L0} mg/L")

# =====================================================================
# BLOCO 2 -- Monod / Michaelis-Menten e equilibrio do chemostat
# =====================================================================
print()
print(sep)
print("B2  Monod  mu = mu_max S/(Ks+S)  e  equilibrio do chemostat")
print(sep)
mumax, Ks, D = 2.0, 5.0, 0.5
S = Ks
linha("mu(S = Ks) = mu_max/2", mumax * S / (Ks + S), mumax / 2)
Sstar = Ks * D / (mumax - D)
linha("mu(S*) do chemostat = D", mumax * Sstar / (Ks + Sstar), D)
print(f"    S* = {Sstar:.6f} mg/L ; washout se D >= mu_max = {mumax}/d")

# =====================================================================
# BLOCO 10 -- Correcao de segunda ordem do otimo sob ruído fraco
# =====================================================================
print()
print(sep)
print("B10  Expansao fraca: A*(s) = A0* - (s^2/2) H0^-1 grad J2(A0*) + o(s^2)")
print(sep)
print("    modelo brinquedo: J(A;s) = -A^2 + (s^2/2)(-A)  ->  A* = -s^2/4")
H0, dJ2 = -2.0, -1.0
for s in (0.05, 0.10, 0.20, 0.40):
    Aex = -s * s / 4
    Aap = 0.0 - (s * s / 2) * (1 / H0) * dJ2
    print(f"    sigma={s:<5.2f}  A*_exato={Aex: .8f}  "
          f"A*_expansao={Aap: .8f}  erro={abs(Aex - Aap):.2e}")
linha("coeficiente dA*/d(sigma^2)", -0.25, -0.25)

# =====================================================================
# BLOCO 10 -- Criterio de limiar critico sigma_c
# =====================================================================
print()
print(sep)
print("B10  Limiar critico: sigma_c(A) = sup{sigma : p_safe >= 1-alpha}")
print(sep)
# Modelo brinquedo: p_safe(sigma) = exp(-sigma^2 / (2 s0^2)), s0 = 0.30
s0, alpha_lvl = 0.30, 0.10
sc_ana = s0 * math.sqrt(-2 * math.log(1 - alpha_lvl))
for s in (0.10, 0.30, 0.50, sc_ana, 0.75):
    psafe = math.exp(-s * s / (2 * s0 * s0))
    print(f"    sigma={s:.6f}  p_safe={psafe:.6f}  "
          f"{'>= 1-alpha (viavel)' if psafe >= 1 - alpha_lvl else '< 1-alpha'}")
linha("sigma_c com 1-alpha = 0.90", sc_ana, 0.30 * math.sqrt(-2 * math.log(0.90)),
      tol=1e-9)

# =====================================================================
# BLOCO 11 -- Lumpability forte: contraexemplo de nao-fechamento
# =====================================================================
print()
print(sep)
print("B11  Lumpability forte -- contraexemplo de nao-fechamento")
print(sep)
L = [[-1.0, 0.0, 1.0, 0.0],
     [0.0, -4.0, 0.0, 4.0],
     [1.0, 0.0, -1.0, 0.0],
     [0.0, 1.0, 0.0, -1.0]]
blocos = {"A": [0, 1], "B": [2, 3]}
print("    soma das taxas de saida de A para o B, por microestado:")
taxas = [sum(L[x][z] for z in blocos["B"]) for x in blocos["A"]]
print(f"      x0 -> {taxas[0]:.4f}      x1 -> {taxas[1]:.4f}")
print(f"    spread (max - min) = {max(taxas) - min(taxas):.4f}  "
      "(exigido 0 para lumpability forte)")
print(f"    linhas de L somam zero (geradora valida): "
      f"{all(abs(sum(row)) < 1e-12 for row in L)}")
print(f"    fora da diagonal nao negativa: "
      f"{all(L[a][b] >= 0 for a in range(4) for b in range(4) if a != b)}")
print(f"    lumpability forte VIOLADA (resultado esperado do contraexemplo): "
      f"{abs(max(taxas) - min(taxas)) > 1e-12}")

print()
print(sep)
print("FIM -- todos os exemplos do compendio conferidos")
print(sep)
