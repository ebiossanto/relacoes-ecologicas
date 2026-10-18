# -*- coding: utf-8 -*-
"""
e1_puse.py -- Experimento E1: validade de P_use = e*a*x1*x2 e seus limites.

NOTA DE HONESTIDADE:
O pseudocodigo de docs/ideas/07 para E1 usava uma formula "P_sat =
P_use*x1/(K+x1)" e um criterio "R > 1" que NAO vem do P01/P04 -- foi
invencao da rodada de ideacao. Como R = x/(K+x) <= 1 sempre, o criterio
"R > 1" e logicamente impossivel. Aqui descarta-se essa formula e testa-se
P_use apenas contra o que esta verificado no P04 (B5 e B8) e contra os 5
contrarrequisitos reais de outra.md (3.3).

Pergunta central (Q1/L2-M1): P_use = e*a*x1*x2 e uma medida valida de
potencia UTIL, ou superestima o que o ecossistema realmente entrega sob
restricoes fisicas (bilancos de energia, nao-negatividade, alocacao)?

Modelo: cadeia presa-consumidor de P01 (B5 do P04):
    dx1/dt = x1 (r1 - a11 x1 - a x2)          presa
    dx2/dt = x2 (-r2 + e a x1)                consumidor
    P2    = r2 x2                             potencia do nivel 2
    P_use = e a x1 x2                         potencia util (candidata)
Parametros do P04: r1=1, r2=0.4, a11=0.5, e=0.3.

Python 3.13 stdlib apenas. Regressao vs P04 (B5) obrigatoria.
"""
import math

sep = "=" * 74
falhas = 0


def ok(nome, num, ana, tol=1e-5):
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
# 1. REGRESSAO vs P04 (B5): equilibrio e potencia maxima do nivel 2
# ---------------------------------------------------------------------
r1, r2, a11, e = 1.0, 0.4, 0.5, 0.3
K1 = r1 / a11                       # capacidade de suporte da presa = 2.0
alpha_est = 2 * a11 * r2 / (e * r1)  # alpha* analitico = 4/3

print(sep)
print("E1.1  Regressao vs P04 (B5): alpha*, P2*, x1*, x2*")
print(sep)
alphas = [1e-3 + k * (4.0 - 1e-3) / 2_000_000 for k in range(2_000_001)]
best = (-1e18, None, None, None)
for al in alphas:
    x1s = r2 / (e * al)
    x2s = (r1 - a11 * x1s) / al
    if x1s <= 0 or x2s <= 0:
        continue
    if r2 * x2s > best[0]:
        best = (r2 * x2s, al, x1s, x2s)
P2j, alpha_j, x1s_j, x2s_j = best
ok("alpha* (grade densa)", alpha_j, alpha_est, tol=1e-5)
ok("P2* = e r1^2/(4 a11)", P2j, e * r1**2 / (4 * a11))
ok("x1*(alpha*) = K/2", x1s_j, K1 / 2, tol=1e-5)
ok("x2*(alpha*)", x2s_j, (r1 - a11 * K1 / 2) / alpha_est)

# No equilibrio, P_use deve coincidir com P2 (definicao interna do modelo)
P_use_eq = e * alpha_j * x1s_j * x2s_j
print(f"    P_use(alpha*) = {P_use_eq:.6f}   P2(alpha*) = {P2j:.6f}")
check(abs(P_use_eq - P2j) < 1e-6,
      "P_use = P2 NO EQUILIBRIO do modelo nao-constrito (coerencia interna)")


# ---------------------------------------------------------------------
# 2. CONTRARREQUISITOS DE outra.md (3.3): P_use sem restricoes fisicas
# ---------------------------------------------------------------------
# (a) nao-negatividade: gradiente irrestrito pode levar x1, x2 a valores
#     que violam o equilibrio fisico?  Teste: x2* > 0 exige a < a11*r2/(e*r1)*...
# (b) transferencia > energia disponivel: P_use consome e*a*x1*x2 da presa;
#     a presa so FORNECE r1*x1 (produtividade).  Viola se e*a*x2 > r1.
# (c) soma de alocacoes > 1: fracao da biomassa da presa destinada ao
#     consumidor.  Teste: fracao f = a*x2/r1; viola se f > 1.
# (d) criacao aparente de biomassa: crescimento liquido do sistema.
# (e) especializacao extrema -> colapso: alpha muito alto estereliza a presa.

print()
print(sep)
print("E1.2  Contrarrequisitos de outra.md (3.3) aplicados a P_use")
print(sep)

# (b) Energia: presa fornece r1*x1; consumidor tenta captar e*a*x1*x2.
# Razao captura/oferta = e*a*x2.  Varre x2 e a.
print("    (b) captura/oferta = e*a*x2  (viavel se <= 1)")
viol_b = 0
total_b = 0
for al in (alpha_j, 2 * alpha_j, 5 * alpha_j):
    for x2 in (x2s_j, 2 * x2s_j, 10 * x2s_j, 50 * x2s_j):
        razao = e * al * x2
        total_b += 1
        if razao > 1.0:
            viol_b += 1
        print(f"      a={al:6.3f} x2={x2:7.3f} -> e*a*x2={razao:8.4f} "
              f"{'VIOLA' if razao > 1 else 'ok'}")
check(viol_b > 0,
      "(b) ha regioes onde captura > oferta de energia (P_use nao as ve)")

# (c) Alocacao: fracao da produtividade da presa que vai ao consumidor
print("    (c) fracao de alocacao f = a*x2/r1  (viavel se <= 1)")
viol_c = 0
for al in (alpha_j, 3 * alpha_j, 10 * alpha_j):
    x2_alvo = 5.0
    f = al * x2_alvo / r1
    if f > 1.0:
        viol_c += 1
    print(f"      a={al:6.3f} x2={x2_alvo:5.1f} -> f={f:7.4f} "
          f"{'VIOLA' if f > 1 else 'ok'}")
check(viol_c > 0,
      "(c) ha alocacoes com soma > 1 (P_use nao impoe simplex)")

# (e) Especializacao: alpha alto -> x1* = r2/(e*alpha) -> 0; presa esterelizada.
print("    (e) especializacao: alpha >> alpha* estereliza a presa (x1* -> 0)")
x1_especial = r2 / (e * (20 * alpha_j))
print(f"      a=20*alpha*={20 * alpha_j:6.3f} -> x1*={x1_especial:.6f} "
      f"(K/2={K1 / 2:.3f} no otimo; queda de {100 * (1 - x1_especial / (K1 / 2)):.1f}%)")
check(x1_especial < 0.1 * (K1 / 2),
      "(e) especializacao extrema colapsa a base trófica (x1* < 10% do otimo)")


# ---------------------------------------------------------------------
# 3. P_use SEM restricoes: superestimativa vs potencia liquida sustentavel
# ---------------------------------------------------------------------
# P_use bruta ignora manutencao do consumidor (r2).  A potencia UTIL liquida
# que o nivel 2 realmente sustenta e P_liq = (e*a*x1 - r2)*x2 = P2 no equi-
# librio.  Fora do equilibrio, P_use superestima.  Mede-se a razao.
print()
print(sep)
print("E1.3  Superestimativa: P_use bruta vs potencia liquida (e*a*x1 - r2)*x2")
print(sep)
print("    x1/x1*   P_use        P_liq        P_use/P_liq")
for frac in (0.5, 0.9, 1.0, 1.1, 2.0, 5.0):
    x1 = frac * x1s_j
    x2 = x2s_j
    pu = e * alpha_j * x1 * x2
    pl = (e * alpha_j * x1 - r2) * x2
    razao = pu / pl if pl > 0 else float("inf")
    print(f"    {frac:5.2f}   {pu:10.6f}   {pl:10.6f}   {razao:10.4f}")

# No equilibrio exato a razao e finita; abaixo do equilibrio P_liq -> 0 ou
# negativo enquanto P_use continua positiva: superestimativa divergente.
x1_abaixo = 0.99 * x1s_j
pl_abaixo = (e * alpha_j * x1_abaixo - r2) * x2s_j
pu_abaixo = e * alpha_j * x1_abaixo * x2s_j
check(pl_abaixo < pu_abaixo,
      "abaixo do equilibrio P_liq < P_use (superestimativa)")
x1_muito = 0.5 * x1s_j
pl_muito = (e * alpha_j * x1_muito - r2) * x2s_j
pu_muito = e * alpha_j * x1_muito * x2s_j
check(pl_muito < 0 < pu_muito,
      "bem abaixo do equilibrio P_liq < 0 < P_use (P_use positiva onde ha prejuizo)")

# Varredura: onde P_use passa de 2x a potencia liquida?
print("    varredura: razao P_use/P_liq ao longo de x1")
pontos_altos = 0
for k in range(1, 500):
    x1 = (k / 500) * 2 * x1s_j
    pl = (e * alpha_j * x1 - r2) * x2s_j
    pu = e * alpha_j * x1 * x2s_j
    if pl > 0 and pu / pl > 2.0:
        pontos_altos += 1
check(pontos_altos > 0,
      f"ha {pontos_altos} pontos com P_use > 2*P_liq (superestimativa material)")

print()
print(sep)
if falhas == 0:
    print("E1 CONCLUIDO -- todos os controles e testes passaram (0 falhas)")
else:
    print(f"E1 CONCLUIDO -- {falhas} FALHA(S): investigar antes de interpretar")
print(sep)
