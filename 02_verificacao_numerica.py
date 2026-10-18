"""Verificação numérica dos resultados do documento 01 (MPP de Odum)."""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(0)

# --- Teorema 1: acoplamento ótimo ------------------------------------------
L11, L22, L12, X1 = 2.0, 1.5, 1.2, 1.0
X2 = np.linspace(-3, 0, 300001)
P = -X2 * (L12 * X1 + L22 * X2)
i = P.argmax()
q2 = L12**2 / (L11 * L22)
print("T1  X2* num/analit:", X2[i], -L12 * X1 / (2 * L22))
print("T1  P*  num/analit:", P[i], L12**2 * X1**2 / (4 * L22))
eta = P[i] / ((L11 * X1 + L12 * X2[i]) * X1)
print("T1  eta num/analit:", eta, (q2 / 4) / (1 - q2 / 2))

# --- Proposição 2: Prigogine (min sigma) vs MPP -----------------------------
sig = L11 * X1**2 + 2 * L12 * X1 * X2 + L22 * X2**2
print("P2  argmin sigma:", X2[sig.argmin()], " -L12X1/L22 =", -L12 * X1 / L22)

# --- Teorema 3: identidade I[rev]-I[x] = int xdot D^-1 b dt -----------------
t = np.linspace(0, 1, 20001)
x = np.stack([np.sin(2 * t) + 0.3 * t, np.cos(3 * t) * t], 1)
xd = np.gradient(x, t, axis=0)
Dm = np.array([[1.0, 0.2], [0.2, 0.7]])
Di = np.linalg.inv(Dm)
b = lambda x: np.stack([-x[:, 0] + 0.5 * x[:, 1], -2 * x[:, 1] - 0.3 * x[:, 0]], 1)
def I(xd, x):
    r = xd - b(x)
    return 0.25 * np.trapezoid(np.einsum('ti,ij,tj->t', r, Di, r), t)
Irev = I(-xd[::-1], x[::-1])
W = np.trapezoid(np.einsum('ti,ij,tj->t', xd, Di, b(x)), t)
print("T3  I[rev]-I[x] =", Irev - I(xd, x), " W =", W)

# --- Seção 5: Lotka-Volterra, Lyapunov e potência máxima -------------------
r1, r2, a11, e = 1.0, 0.4, 0.5, 0.3
def run(alpha):
    f = lambda t, y: [y[0] * (r1 - a11 * y[0] - alpha * y[1]),
                      y[1] * (-r2 + e * alpha * y[0])]
    s = solve_ivp(f, [0, 4000], [1.0, 1.0], rtol=1e-9, atol=1e-12)
    return s.y[:, -1], s
alphas = np.linspace(0.1, 3, 60)
P2 = []
for a in alphas:
    (y1, y2), _ = run(a)
    P2.append(r2 * y2)
P2 = np.array(P2)
aopt = 2 * a11 * r2 / (e * r1)
print("S5  alpha* teórico:", aopt, " numérico (grade):", alphas[P2.argmax()])
print("S5  P2* teórico:", e * r1**2 / (4 * a11), " numérico:", P2.max())
(y1, y2), _ = run(aopt)
print("S5  x1*(alpha*) =", y1, " K/2 =", r1 / (2 * a11))

# Volterra: Vdot <= 0 ao longo da trajetória
alpha = 1.0
(y1s, y2s), sol = run(alpha)
Vf = lambda y: e * (y[0] - y1s - y1s * np.log(y[0] / y1s)) + (y[1] - y2s - y2s * np.log(y[1] / y2s))
sol2 = solve_ivp(lambda t, y: [y[0] * (r1 - a11 * y[0] - alpha * y[1]),
                               y[1] * (-r2 + e * alpha * y[0])],
                 [0, 200], [1.0, 1.0], t_eval=np.linspace(0, 200, 4001), rtol=1e-10)
V = np.array([Vf(sol2.y[:, k]) for k in range(sol2.y.shape[1])])
print("S5  max dV/dt (deve ser <= 0):", np.max(np.diff(V)))

# --- Teorema 5: replicador, dP/dt = gamma Var(P) ---------------------------
Pk = np.array([0.5, 1.0, 1.4, 0.9]); g = 1.0
p = np.array([0.4, 0.3, 0.05, 0.25])
dt = 1e-3; Pbar = []
for _ in range(20000):
    pb = p @ Pk
    Pbar.append(pb)
    p = p + dt * g * p * (Pk - pb)
    p /= p.sum()
Pbar = np.array(Pbar)
print("T5  P̄ monótona:", np.all(np.diff(Pbar) >= -1e-12),
      " P̄ final:", Pbar[-1], " max P_k:", Pk.max())
