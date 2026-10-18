# -*- coding: utf-8 -*-
"""
e2_saturacao.py -- Experimento E2: indice de saturacao S em modelos EcoBase.

Calcula S = 2 * <J>^2 / (sigma * Var(J)) para cada modelo, onde:
  J_ij = k_ij * x_i * x_j  (fluxo)
  k_ij = f_ij / x_i  (taxa topologica, conjetura de Markovizacao)
  <J> = media dos J_ij
  Var(J) = variancia dos J_ij
  sigma = desvio padrao dos J_ij

Testa correlacao de Spearman entre S e biomassa total.

Python 3.13 stdlib apenas.
"""
import csv, json, os, sys, math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def load_model(parsed_dir, model_id):
    files = [f for f in os.listdir(parsed_dir) if f.startswith(f"{model_id}_") and f.endswith('_groups.csv')]
    if not files:
        raise FileNotFoundError(f"Modelo {model_id} nao encontrado")
    prefix = files[0].replace('_groups.csv', '')
    groups = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_groups.csv'), encoding='utf-8')))
    diet = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_diet.csv'), encoding='utf-8')))
    meta = json.load(open(os.path.join(parsed_dir, prefix + '_metadata.json'), encoding='utf-8'))
    return meta, groups, diet


def spearman_rho(x, y):
    """Correlacao de Spearman (implementacao manual, sem scipy)."""
    n = len(x)
    if n < 3:
        return 0.0
    # rank
    def rank(vals):
        indexed = sorted(enumerate(vals), key=lambda t: t[1])
        ranks = [0.0] * len(vals)
        i = 0
        while i < len(vals):
            j = i
            while j + 1 < len(vals) and indexed[j+1][1] == indexed[i][1]:
                j += 1
            avg_rank = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                ranks[indexed[k][0]] = avg_rank
            i = j + 1
        return ranks
    rx = rank(x)
    ry = rank(y)
    mx = sum(rx) / n
    my = sum(ry) / n
    num = sum((rx[i] - mx) * (ry[i] - my) for i in range(n))
    dx = math.sqrt(sum((rx[i] - mx)**2 for i in range(n)))
    dy = math.sqrt(sum((ry[i] - my)**2 for i in range(n)))
    if dx == 0 or dy == 0:
        return 0.0
    return num / (dx * dy)


def processar_modelo(parsed_dir, model_id):
    meta, groups, diet = load_model(parsed_dir, model_id)
    n = len(groups)
    names = [g['group_name'] for g in groups]
    name2idx = {name: i for i, name in enumerate(names)}

    # Biomassa por grupo
    biomass = []
    for g in groups:
        try:
            biomass.append(float(g['biomass']))
        except (ValueError, TypeError):
            biomass.append(0.0)

    # Fluxos F_ij = Q_j * diet_ij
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

    # J_ij = k_ij * x_i * x_j com k_ij = F_ij / x_i (topologico)
    # e k_ij = F_ij / (x_i * x_j) (do banco de dados)
    J_topo = []  # J usando k topologico
    J_flow = []  # J usando k do banco
    for i in range(n):
        for j in range(n):
            if F[i][j] > 0 and biomass[i] > 0 and biomass[j] > 0:
                xi, xj = biomass[i], biomass[j]
                # k topologico = F_ij / x_i
                k_topo = F[i][j] / xi
                J_topo.append(k_topo * xi * xj)
                # k do banco = F_ij / (x_i * x_j)
                k_flow = F[i][j] / (xi * xj)
                J_flow.append(k_flow * xi * xj)

    if len(J_topo) < 3:
        return None

    def calc_S(J_vals):
        nJ = len(J_vals)
        mean_J = sum(J_vals) / nJ
        var_J = sum((j - mean_J)**2 for j in J_vals) / nJ
        if var_J == 0:
            return 0.0, mean_J, var_J
        sigma = math.sqrt(var_J)
        # S = 2 * <J>^2 / (sigma * Var(J))  (P01 E-9.6)
        # simplificado: S = 2 * mean_J**2 / (sigma * var_J)
        S = 2.0 * mean_J**2 / (sigma * var_J) if var_J > 0 else 0.0
        return S, mean_J, var_J

    S_topo, mean_topo, var_topo = calc_S(J_topo)
    S_flow, mean_flow, var_flow = calc_S(J_flow)

    # Biomassa total
    bio_total = sum(biomass)

    # S por guilda (agrupar por tipo de compartimento)
    # Guildas simples: produtores (pb alto, qb baixo) vs consumidores
    S_by_guild = {}
    J_by_guild = {'produtor': [], 'consumidor': []}
    for i in range(n):
        for j in range(n):
            if F[i][j] > 0 and biomass[i] > 0 and biomass[j] > 0:
                xi, xj = biomass[i], biomass[j]
                k_topo = F[i][j] / xi
                J_val = k_topo * xi * xj
                # classificar por pb (produtores tem pb alto)
                try:
                    pb_i = float(groups[i]['pb'])
                except (ValueError, TypeError):
                    pb_i = 1.0
                guild = 'produtor' if pb_i > 5 else 'consumidor'
                J_by_guild[guild].append(J_val)

    S_prod, _, _ = calc_S(J_by_guild['produtor']) if len(J_by_guild['produtor']) >= 3 else (0, 0, 0)
    S_cons, _, _ = calc_S(J_by_guild['consumidor']) if len(J_by_guild['consumidor']) >= 3 else (0, 0, 0)

    return {
        'model_id': model_id,
        'model_name': meta.get('model_name', ''),
        'ecosystem_type': meta.get('ecosystem_type', ''),
        'n_groups': n,
        'n_fluxos': len(J_topo),
        'bio_total': round(bio_total, 2),
        'S_topo': round(S_topo, 4),
        'S_flow': round(S_flow, 4),
        'mean_J_topo': round(mean_topo, 4),
        'var_J_topo': round(var_topo, 4),
        'S_produtor': round(S_prod, 4),
        'S_consumidor': round(S_cons, 4),
    }


def main():
    parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
    model_ids = sys.argv[2:] if len(sys.argv) > 2 else None

    if model_ids is None:
        files = sorted(set(f.split('_')[0] for f in os.listdir(parsed_dir) if f.endswith('_groups.csv')))
        model_ids = files

    print(f"Processando {len(model_ids)} modelos (E2: saturacao S)...")
    results = []
    for mid in model_ids:
        try:
            r = processar_modelo(parsed_dir, mid)
            if r is None:
                print(f"  SKIP {mid}: poucos fluxos")
                continue
            results.append(r)
            print(f"  OK  {mid:>4}  {r['model_name'][:30]:<30}  S_topo={r['S_topo']:>8.4f}  S_flow={r['S_flow']:>8.4f}  n_fluxos={r['n_fluxos']}")
        except Exception as e:
            print(f"  ERRO {mid}: {e}")

    if not results:
        print("Nenhum resultado.")
        return

    # Correlacao de Spearman entre S e biomassa total
    S_vals = [r['S_topo'] for r in results]
    bio_vals = [r['bio_total'] for r in results]
    rho = spearman_rho(S_vals, bio_vals)
    print(f"\nCorrelacao de Spearman(S_topo, biomassa_total) = {rho:.4f}")
    if rho < -0.4:
        print("  -> S cai onde ha dominancia (sucesso: previsao confirmada)")
    elif rho > -0.1:
        print("  -> S nao correlaciona com biomassa (falha)")
    else:
        print("  -> correlacao fraca (inconclusivo)")

    # S por guilda
    S_prod = [r['S_produtor'] for r in results if r['S_produtor'] != 0]
    S_cons = [r['S_consumidor'] for r in results if r['S_consumidor'] != 0]
    if S_prod and S_cons:
        print(f"\nS medio (produtores):    {sum(S_prod)/len(S_prod):.4f} (n={len(S_prod)})")
        print(f"S medio (consumidores):  {sum(S_cons)/len(S_cons):.4f} (n={len(S_cons)})")
        if sum(S_cons)/len(S_cons) < sum(S_prod)/len(S_prod):
            print("  -> S(consumidor) < S(produtor): previsao de saturacao confirmada")
        else:
            print("  -> S(consumidor) >= S(produtor): previsao nao confirmada")

    out_csv = os.path.join(os.path.dirname(parsed_dir), 'e2_saturacao_resultados.csv')
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        w.writeheader()
        for r in results:
            w.writerow(r)
    print(f"\nSalvo em: {out_csv}")
    print(f"Total: {len(results)} modelos processados")


if __name__ == '__main__':
    main()
