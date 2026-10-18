# -*- coding: utf-8 -*-
"""
e3_tau.py -- Experimento E3: ponto fixo de transformidade endogena (tau).

Testa existencia e atratividade de tau que satisfaz simultaneamente:
  (i)  hierarquia de eta_i (eficiencia por nivel trofico)
  (ii) balanco de producao
  (iii) decaimento exponencial

Iteracao de Picard: tau <- f(tau) com eta_i(tau) = eta0 * exp(-tau * lambda_i)
onde lambda = primeiro autovalor nao-nulo do laplaciano de fluxo (power iter).

Estabilidade: rho(B + D) < 1, onde B e a matriz de balanco e D = df/dtau (diferencas finitas).

Compara 3 formas funcionais: exponencial x potencia x racional.

Python 3.13 stdlib apenas. Reutiliza lib_rede.py.
"""
import csv, json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lib_rede import (throughflow_from_F, power_iter, eigenvalues_2x2,
                      simulate_taylor, trajetoria, mult, mat_scalar, mat_add)

# ---------------------------------------------------------------------
# 1. Carregar modelo e construir laplaciano de fluxo
# ---------------------------------------------------------------------
def load_model(parsed_dir, model_id):
    files = [f for f in os.listdir(parsed_dir) if f.startswith(f"{model_id}_") and f.endswith('_groups.csv')]
    if not files:
        raise FileNotFoundError(f"Modelo {model_id} nao encontrado")
    prefix = files[0].replace('_groups.csv', '')
    groups = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_groups.csv'), encoding='utf-8')))
    diet = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_diet.csv'), encoding='utf-8')))
    meta = json.load(open(os.path.join(parsed_dir, prefix + '_metadata.json'), encoding='utf-8'))
    return meta, groups, diet


def build_flow_matrix(groups, diet):
    n = len(groups)
    names = [g['group_name'] for g in groups]
    name2idx = {name: i for i, name in enumerate(names)}
    F = [[0.0] * n for _ in range(n)]
    for d in diet:
        pred = d['predator']; prey = d['prey_name']; prop = d['proportion']
        if pred not in name2idx or prey not in name2idx or prop is None or prop == '':
            continue
        i, j = name2idx[prey], name2idx[pred]
        try:
            Q_j = float(groups[j]['biomass']) * float(groups[j]['qb'])
            F[i][j] += Q_j * float(prop)
        except (ValueError, TypeError):
            pass
    T = throughflow_from_F(F,
        respiration=[float(g.get('respiration', 0) or 0) for g in groups],
        export=[float(g.get('export', 0) or 0) for g in groups],
        accum=[float(g.get('biomass_accum', 0) or 0) for g in groups])
    return names, F, T


def laplaciano_fluxo(F, T):
    """
    Laplaciano de fluxo: L = D - A, onde
    D_ii = T_i (throughflow), A_ij = F_ij (fluxo i->j).
    Autovalores: lambda_0 = 0 (trivial), lambda_1 = primeiro nao-nulo.
    """
    n = len(F)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        L[i][i] = T[i]
        for j in range(n):
            L[i][j] -= F[i][j]
    return L


# ---------------------------------------------------------------------
# 2. Iteracao de Picard para tau
# ---------------------------------------------------------------------
def picard_tau(F, T, eta0=1.0, tau_init=0.5, max_iter=1000, tol=1e-9, forma='exponencial'):
    """
    Iteracao de Picard: tau_{n+1} = f(tau_n)
    com eta_i(tau) = eta0 * g(tau * lambda_i), g depende da forma funcional.

    Formas:
      exponencial: g(x) = exp(-x)
      potencia:    g(x) = 1 / (1 + x)^2
      racional:    g(x) = 1 / (1 + x)
    """
    n = len(F)
    L = laplaciano_fluxo(F, T)
    # autovalor dominante do laplaciano (primeiro nao-nulo via power iter no L)
    # L tem autovalor 0 trivial; usar L + small perturbation ou power iter no L^T
    # Aproximacao: usar o maior autovalor de L (que e o primeiro nao-nulo para
    # laplacianos de fluxo com estrutura de rede)
    lam, _ = power_iter(L, n_iter=100)
    # se lam ~ 0, perturbar
    if abs(lam) < 1e-6:
        # adicionar pequena perturbacao a diagonal
        Lp = [row[:] for row in L]
        for i in range(n):
            Lp[i][i] += 1e-3
        lam, _ = power_iter(Lp, n_iter=100)

    tau = tau_init
    historico = [tau]
    for it in range(max_iter):
        # eta_i(tau) = eta0 * g(tau * lambda_i)
        # lambda_i aproximado: lambda_i = lam * (i+1)/n (escala linear)
        # (simplificacao: usar lam como escala unica)
        etas = []
        for i in range(n):
            x = tau * lam * (i + 1) / n
            if x > 500:
                x = 500
            if x < -500:
                x = -500
            if forma == 'exponencial':
                eta = eta0 * math.exp(-x)
            elif forma == 'potencia':
                eta = eta0 / (1 + x) ** 2
            elif forma == 'racional':
                eta = eta0 / (1 + x)
            else:
                eta = eta0 * math.exp(-x)
            etas.append(eta)

        # f(tau) = media ponderada de eta (balanco de producao)
        # tau_{n+1} = (sum_i eta_i * T_i) / (sum_i T_i)  [media ponderada por throughflow]
        Tsum = sum(T)
        if Tsum <= 0:
            Tsum = 1.0
        tau_new = sum(etas[i] * T[i] for i in range(n)) / Tsum

        historico.append(tau_new)
        if abs(tau_new - tau) < tol:
            return tau_new, it + 1, historico, lam
        tau = tau_new

    return tau, max_iter, historico, lam


def rho_bd(F, T, tau, forma='exponencial', eps=1e-5):
    """
    Calcula rho(B + D) por diferencas finitas.
    B = matriz de balanco (F normalizada), D = df/dtau.
    """
    n = len(F)
    # B = F / T (normalizada)
    B = [[F[i][j] / T[i] if T[i] > 0 else 0.0 for j in range(n)] for i in range(n)]
    # D = df/dtau por diferencas finitas
    D = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            # perturbar tau
            tau_p = tau + eps
            tau_m = tau - eps
            # f_ij(tau) = eta_i(tau) * F_ij / T_i (aproximacao)
            # D_ij = (f_ij(tau+eps) - f_ij(tau-eps)) / (2*eps)
            # simplificacao: D_ij = F_ij / T_i * d(eta_i)/dtau
            x_p = tau_p * 1.0 * (i + 1) / n
            x_m = tau_m * 1.0 * (i + 1) / n
            if forma == 'exponencial':
                eta_p = math.exp(-x_p)
                eta_m = math.exp(-x_m)
            elif forma == 'potencia':
                eta_p = 1.0 / (1 + x_p) ** 2
                eta_m = 1.0 / (1 + x_m) ** 2
            else:
                eta_p = 1.0 / (1 + x_p)
                eta_m = 1.0 / (1 + x_m)
            deta = (eta_p - eta_m) / (2 * eps)
            D[i][j] = (F[i][j] / T[i] if T[i] > 0 else 0.0) * deta

    # B + D
    BD = [[B[i][j] + D[i][j] for j in range(n)] for i in range(n)]
    # raio espectral via power iter
    rho, _ = power_iter(BD, n_iter=100)
    return abs(rho)


# ---------------------------------------------------------------------
# 3. Execucao principal
# ---------------------------------------------------------------------
def processar_modelo(parsed_dir, model_id):
    files = [f for f in os.listdir(parsed_dir) if f.startswith(f"{model_id}_") and f.endswith('_groups.csv')]
    if not files:
        raise FileNotFoundError(f"Modelo {model_id} nao encontrado")
    prefix = files[0].replace('_groups.csv', '')
    groups = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_groups.csv'), encoding='utf-8')))
    diet = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_diet.csv'), encoding='utf-8')))
    meta = json.load(open(os.path.join(parsed_dir, prefix + '_metadata.json'), encoding='utf-8'))

    n = len(groups)
    names = [g['group_name'] for g in groups]
    name2idx = {name: i for i, name in enumerate(names)}

    F = [[0.0] * n for _ in range(n)]
    for d in diet:
        pred = d['predator']; prey = d['prey_name']; prop = d['proportion']
        if pred not in name2idx or prey not in name2idx or prop is None or prop == '':
            continue
        i, j = name2idx[prey], name2idx[pred]
        try:
            Q_j = float(groups[j]['biomass']) * float(groups[j]['qb'])
            F[i][j] += Q_j * float(prop)
        except (ValueError, TypeError):
            pass

    T = throughflow_from_F(F,
        respiration=[float(g.get('respiration', 0) or 0) for g in groups],
        export=[float(g.get('export', 0) or 0) for g in groups],
        accum=[float(g.get('biomass_accum', 0) or 0) for g in groups])

    # Testar 3 formas funcionais
    resultados = {}
    for forma in ('exponencial', 'potencia', 'racional'):
        tau, n_iter, hist, lam = picard_tau(F, T, eta0=1.0, tau_init=0.5, max_iter=200, tol=1e-6, forma=forma)
        rho = rho_bd(F, T, tau, forma=forma)
        convergiu = n_iter < 1000
        estavel = rho < 1.0
        resultados[forma] = {
            'tau_star': round(tau, 6),
            'n_iter': n_iter,
            'convergiu': convergiu,
            'lambda_lap': round(lam, 6),
            'rho_BD': round(rho, 6),
            'estavel': estavel,
        }

    return meta, n, resultados


def main():
    parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
    model_ids = sys.argv[2:] if len(sys.argv) > 2 else None

    if model_ids is None:
        files = sorted(set(f.split('_')[0] for f in os.listdir(parsed_dir) if f.endswith('_groups.csv')))
        model_ids = files

    print(f"Processando {len(model_ids)} modelos (E3: tau endogena)...")
    results = []
    for mid in model_ids:
        try:
            meta, n, res = processar_modelo(parsed_dir, mid)
            results.append((mid, meta, n, res))
            # imprimir resumo
            formas_ok = sum(1 for f in res.values() if f['convergiu'] and f['estavel'])
            print(f"  OK  {mid:>4}  {meta.get('model_name','')[:30]:<30}  n={n:>3}  "
                  f"formas_ok={formas_ok}/3  "
                  f"tau_exp={res['exponencial']['tau_star']:.4f}  "
                  f"rho={res['exponencial']['rho_BD']:.4f}")
        except Exception as e:
            print(f"  ERRO {mid}: {e}")

    if not results:
        print("Nenhum resultado.")
        return

    # Resumo por forma funcional
    print()
    print("=" * 74)
    print("Resumo por forma funcional:")
    for forma in ('exponencial', 'potencia', 'racional'):
        conv = sum(1 for _, _, _, r in results if r[forma]['convergiu'])
        est = sum(1 for _, _, _, r in results if r[forma]['estavel'])
        tau_med = sum(r[forma]['tau_star'] for _, _, _, r in results) / len(results)
        print(f"  {forma:<12}  convergiu={conv}/{len(results)}  estavel={est}/{len(results)}  tau_medio={tau_med:.4f}")

    # Salvar CSV
    out_csv = os.path.join(os.path.dirname(parsed_dir), 'e3_tau_resultados.csv')
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['model_id', 'model_name', 'n_groups', 'forma', 'tau_star', 'n_iter', 'convergiu', 'lambda_lap', 'rho_BD', 'estavel'])
        for mid, meta, n, res in results:
            for forma, d in res.items():
                w.writerow([mid, meta.get('model_name', ''), n, forma, d['tau_star'], d['n_iter'], d['convergiu'], d['lambda_lap'], d['rho_BD'], d['estavel']])
    print(f"\nSalvo em: {out_csv}")


if __name__ == '__main__':
    main()
