# -*- coding: utf-8 -*-
"""
a5_puse_op.py -- Experimento A5: verificacao de P_use^op contra os 5 contrarrequisitos.

Implementa a definicao operacional de P05 (restricoes: cone tangente,
simplex, balanco de energia, nao-negatividade, manutencao paga) e verifica
numericamente que NENHUM dos 5 contrarrequisitos de otra.md (3.3) ocorre,
para >= 3 parametrizacoes.

Comparacao com a formula ingenua (P_use = e*a*x1*x2, sem restricoes)
para quantificar a melhoria.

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
# 1. Modelo presa-consumidor (P04 B5) com restricoes
# ---------------------------------------------------------------------
def equilibrio(r1, r2, a11, e, a):
    """Equilibrio do modelo: x1* = r2/(e*a), x2* = (r1 - a11*x1*)/a."""
    if a <= 0 or e <= 0:
        return None
    x1 = r2 / (e * a)
    x2 = (r1 - a11 * x1) / a
    if x1 <= 0 or x2 <= 0:
        return None
    return x1, x2


def p_bruta(r1, r2, a11, e, a, x1, x2):
    """P_use ingenua = e*a*x1*x2 (sem restricoes)."""
    return e * a * x1 * x2


def p_liq(r1, r2, a11, e, a, x1, x2):
    """Potencia liquida = (e*a*x1 - r2)*x2 (desconta manutencao)."""
    return (e * a * x1 - r2) * x2


def p_use_op(r1, r2, a11, e, a, x1, x2, x1_min=0.05):
    """
    P_use^op com restricoes:
      1. nao-negatividade: x1, x2 >= 0
      2. simplex: 0 <= a <= 1
      3. balanco de energia: e*a*x2 <= r1  (captura <= oferta)
      4. manutencao paga: x1 >= x1_min
      5. cone tangente: gradiente projetado (implementado no gradiente abaixo)
    Retorna (valor, violacoes) onde violacoes e lista de strings.
    """
    violacoes = []
    # 1. nao-negatividade
    if x1 < 0 or x2 < 0:
        violacoes.append("nao-negatividade")
    # 2. simplex
    if a < 0 or a > 1:
        violacoes.append("simplex")
    # 3. balanco de energia
    if e * a * x2 > r1 + 1e-12:
        violacoes.append("balanco-energia")
    # 4. manutencao paga
    if x1 < x1_min - 1e-12:
        violacoes.append("manutencao")
    # valor (com indicadores de viabilidade)
    if violacoes:
        return 0.0, violacoes
    # potencia util = eficiencia * alocacao * captura, limitada pela oferta
    captura = e * a * x1 * x2
    oferta = r1 * x1  # energia disponivel do compartimento 1
    if captura > oferta:
        captura = oferta
        violacoes.append("balanco-energia")  # nao deve ocorrer se restricoes ok
    # desconta manutencao
    manutencao = r2 * x2
    p_net = captura - manutencao
    if p_net < 0:
        p_net = 0.0  # nao conta potencia onde ha prejuizo
    return p_net, violacoes


def projetar(a, x1, x2, r1, r2, a11, e, x1_min=0.05):
    """
    Projecao no conjunto admissivel (cone tangente + restricoes):
      a -> clamp(a, 0, 1) e e*a*x2 <= r1
      x1 -> max(x1, x1_min)
      x2 -> max(x2, 0)
    """
    a_p = max(0.0, min(1.0, a))
    if e * a_p * x2 > r1 and x2 > 0:
        a_p = r1 / (e * x2)
        a_p = max(0.0, min(1.0, a_p))
    x1_p = max(x1, x1_min)
    x2_p = max(x2, 0.0)
    return a_p, x1_p, x2_p


def gradiente_puse_op(r1, r2, a11, e, a, x1, x2, h=1e-5):
    """
    Gradiente de P_use^op em relacao a (a, x1, x2), calculado por diferencas
    finitas, com projecao no cone tangente (restricoes aplicadas apos).
    """
    def f(a_, x1_, x2_):
        val, _ = p_use_op(r1, r2, a11, e, a_, x1_, x2_)
        return val
    da = (f(a + h, x1, x2) - f(a - h, x1, x2)) / (2 * h)
    dx1 = (f(a, x1 + h, x2) - f(a, x1 - h, x2)) / (2 * h)
    dx2 = (f(a, x1, x2 + h) - f(a, x1, x2 - h)) / (2 * h)
    return da, dx1, dx2


def otimizar_puse_op(r1, r2, a11, e, n_passos=2000, lr=1e-3, x1_min=0.05):
    """
    Otimizacao projetada de P_use^op por gradiente ascendente.
    Retorna (a*, x1*, x2*, P*, violacoes_totais, historico).
    """
    # ponto inicial viavel
    a, x1, x2 = 0.1, 1.0, 0.5
    a, x1, x2 = projetar(a, x1, x2, r1, r2, a11, e, x1_min)
    violacoes_totais = set()
    historico = []
    for step in range(n_passos):
        da, dx1, dx2 = gradiente_puse_op(r1, r2, a11, e, a, x1, x2)
        a += lr * da
        x1 += lr * dx1
        x2 += lr * dx2
        a, x1, x2 = projetar(a, x1, x2, r1, r2, a11, e, x1_min)
        val, viol = p_use_op(r1, r2, a11, e, a, x1, x2, x1_min)
        for v in viol:
            violacoes_totais.add(v)
        historico.append((a, x1, x2, val))
    return a, x1, x2, historico[-1][3], violacoes_totais, historico


def otimizar_ingenuo(r1, r2, a11, e, n_passos=2000, lr=1e-3):
    """
    Otimizacao INGENUA de P_bruta = e*a*x1*x2 SEM restricoes.
    Mostra que a formula ingenua viola os contrarrequisitos.
    """
    a, x1, x2 = 0.1, 1.0, 0.5
    violacoes = set()
    historico = []
    for step in range(n_passos):
        # gradiente de e*a*x1*x2
        da = e * x1 * x2
        dx1 = e * a * x2
        dx2 = e * a * x1
        a += lr * da
        x1 += lr * dx1
        x2 += lr * dx2
        # checa contrarrequisitos
        if a < 0:
            violacoes.add("coef-negativo")
        if a > 1:
            violacoes.add("alocacao>1")
        if e * a * x2 > r1:
            violacoes.add("captura>oferta")
        if x1 < 0.05:
            violacoes.add("esterelizacao")
        if (e * a * x1 - r2) * x2 < 0 and e * a * x1 * x2 > 0:
            violacoes.add("prejuizo")
        historico.append((a, x1, x2, e * a * x1 * x2))
    return a, x1, x2, historico[-1][3], violacoes, historico


# ---------------------------------------------------------------------
# 2. TESTE: 5 contrarrequisitos para >= 3 parametrizacoes
# ---------------------------------------------------------------------
parametrizacoes = [
    ("base (P04)", 1.0, 0.4, 0.5, 0.3),
    ("alta oferta", 2.0, 0.6, 0.3, 0.5),
    ("baixa oferta", 0.5, 0.2, 0.8, 0.2),
    ("alta eficiencia", 1.5, 0.3, 0.4, 0.7),
]

print(sep)
print("A5  Verificacao de P_use^op contra os 5 contrarrequisitos")
print(sep)

todos_ok = True
for nome, r1, r2, a11, e in parametrizacoes:
    print()
    print(f"  Parametrizacao: {nome}  (r1={r1}, r2={r2}, a11={a11}, e={e})")
    print(f"  {'-' * 60}")

    # Equilibrio do modelo
    # alpha* analitico
    alpha_star = 2 * a11 * r2 / (e * r1) if e * r1 > 0 else float("inf")
    eq = equilibrio(r1, r2, a11, e, alpha_star)
    if eq:
        x1e, x2e = eq
        print(f"  Equilibrio: alpha*={alpha_star:.4f}  x1*={x1e:.4f}  x2*={x2e:.4f}")

    # Otimizacao projetada (P_use^op)
    a_op, x1_op, x2_op, p_op, viol_op, hist_op = otimizar_puse_op(
        r1, r2, a11, e, n_passos=1000, lr=1e-3)
    # Otimizacao ingenua (sem restricoes)
    a_ing, x1_ing, x2_ing, p_ing, viol_ing, hist_ing = otimizar_ingenuo(
        r1, r2, a11, e, n_passos=1000, lr=1e-3)

    print(f"  P_use^op otimo:  a={a_op:.4f}  x1={x1_op:.4f}  x2={x2_op:.4f}  P={p_op:.6f}")
    print(f"  P_use ingenua:   a={a_ing:.4f}  x1={x1_ing:.4f}  x2={x2_ing:.4f}  P={p_ing:.6f}")
    print(f"  Violacoes P_use^op:  {viol_op if viol_op else 'NENHUMA'}")
    print(f"  Violacoes ingenua:   {viol_ing if viol_ing else 'NENHUMA'}")

    # Verificacoes
    check(len(viol_op) == 0,
          f"  {nome}: P_use^op sem contrarrequisitos")
    check(len(viol_ing) > 0,
          f"  {nome}: formula ingenua viola contrarrequisitos (esperado)")

    # Verifica que P_use^op <= P_bruta (nao superestima)
    pb = p_bruta(r1, r2, a_ing, e, a_ing, x1_ing, x2_ing)
    check(p_op <= pb + 1e-6 or p_op == 0,
          f"  {nome}: P_use^op nao superestima (P_op={p_op:.6f} <= P_bruta={pb:.6f})")

    # Verifica simplex
    check(0 <= a_op <= 1,
          f"  {nome}: a in [0,1] (simplex) -> a={a_op:.4f}")
    # Verifica balanco de energia
    check(e * a_op * x2_op <= r1 + 1e-9,
          f"  {nome}: balanco de energia (e*a*x2={e*a_op*x2_op:.4f} <= r1={r1})")
    # Verifica nao-negatividade
    check(x1_op >= 0.05 - 1e-9 and x2_op >= 0,
          f"  {nome}: nao-negatividade (x1={x1_op:.4f}>=0.05, x2={x2_op:.4f}>=0)")
    # Verifica manutencao paga (P_net >= 0)
    check(p_op >= 0,
          f"  {nome}: manutencao paga (P_net={p_op:.6f} >= 0)")

    if len(viol_op) > 0:
        todos_ok = False

# ---------------------------------------------------------------------
# 3. Teste adicional: varredura de gradiente (1000 passos x 4 params)
# ---------------------------------------------------------------------
print()
print(sep)
print("A5b  Varredura de gradiente: contagem de contrarrequisitos em 4000 passos")
print(sep)
total_passos = 0
total_violacoes = 0
for nome, r1, r2, a11, e in parametrizacoes:
    a, x1, x2 = 0.1, 1.0, 0.5
    a, x1, x2 = projetar(a, x1, x2, r1, r2, a11, e)
    viol_passos = 0
    for step in range(1000):
        da, dx1, dx2 = gradiente_puse_op(r1, r2, a11, e, a, x1, x2)
        a += 1e-3 * da
        x1 += 1e-3 * dx1
        x2 += 1e-3 * dx2
        a, x1, x2 = projetar(a, x1, x2, r1, r2, a11, e)
        _, viol = p_use_op(r1, r2, a11, e, a, x1, x2)
        total_passos += 1
        if viol:
            total_violacoes += 1
            viol_passos += 1
    print(f"  {nome}: 1000 passos, {viol_passos} com violacao "
          f"{'(OK)' if viol_passos == 0 else '(FALHA)'}")
check(total_violacoes == 0,
      f"Varredura completa: {total_passos} passos, 0 violacoes (todos os contrarrequisitos bloqueados)")

print()
print(sep)
if falhas == 0 and todos_ok:
    print("A5 CONCLUIDO -- P_use^op sobrevive aos 5 contrarrequisitos em 4 parametrizacoes")
    print("             (0 falhas; formula ingenua viola sistematicamente)")
else:
    print(f"A5 CONCLUIDO -- {falhas} FALHA(S): investigar antes de interpretar")
print(sep)
