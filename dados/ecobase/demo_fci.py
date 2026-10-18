# -*- coding: utf-8 -*-
"""
demo_fci_ecobase.py -- Calcula FCI (Finn Cycling Index) para um modelo EcoBase.

Demonstra o uso dos dados coletados: le um modelo parseado e calcula
o indice de ciclagem de Finn (P01 E-8.5, P03 bloco B8).

FCI = (tr(N) - n) / tr(N),  N = (I - G)^-1,  G[j,i] = F_ij / T_i
onde F_ij = fluxo i->j (presa i consumida por predador j),
      T_i = throughflow do compartimento i.

Python 3.13 stdlib apenas.
"""
import csv, json, os, sys

def load_model(parsed_dir, model_id):
    files = [f for f in os.listdir(parsed_dir) if f.startswith(f"{model_id}_") and f.endswith('_groups.csv')]
    if not files:
        raise FileNotFoundError(f"Modelo {model_id} nao encontrado")
    prefix = files[0].replace('_groups.csv', '')
    groups = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_groups.csv'), encoding='utf-8')))
    diet = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_diet.csv'), encoding='utf-8')))
    meta = json.load(open(os.path.join(parsed_dir, prefix + '_metadata.json'), encoding='utf-8'))
    return meta, groups, diet


def compute_fci(groups, diet):
    n = len(groups)
    names = [g['group_name'] for g in groups]
    name2idx = {name: i for i, name in enumerate(names)}

    # Fluxos F_ij = Q_j * proporcao_ij (presa i -> predador j)
    F = [[0.0] * n for _ in range(n)]
    for d in diet:
        pred = d['predator']
        prey = d['prey_name']
        prop = d['proportion']
        if pred not in name2idx or prey not in name2idx:
            continue
        if prop is None or prop == '':
            continue
        i = name2idx[prey]
        j = name2idx[pred]
        try:
            b_j = float(groups[j]['biomass'])
            qb_j = float(groups[j]['qb'])
            Q_j = b_j * qb_j
            F[i][j] += Q_j * float(prop)
        except (ValueError, TypeError):
            pass

    # Throughflow T_i = sum_j F_ij (saidas como presa) + respiration + export + accum
    T = [0.0] * n
    for i in range(n):
        T[i] = sum(F[i][j] for j in range(n))
        for field in ('respiration', 'export', 'biomass_accum'):
            try:
                T[i] += float(groups[i].get(field, 0) or 0)
            except (ValueError, TypeError):
                pass
        if T[i] <= 0:
            try:
                b = float(groups[i]['biomass'])
                pb = float(groups[i]['pb'])
                T[i] = b * pb
            except (ValueError, TypeError):
                T[i] = 1.0
        if T[i] <= 0:
            T[i] = 1.0

    # G[j,i] = F_ij / T_i
    G = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if T[i] > 0:
                G[j][i] = F[i][j] / T[i]

    # N = (I - G)^-1
    M = [[(1.0 if i == j else 0.0) - G[i][j] for j in range(n)] for i in range(n)]
    aug = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        if abs(pv) < 1e-12:
            return None, "matriz singular", n, 0
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r != col:
                f = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= f * aug[col][j]
    N = [row[n:] for row in aug]

    tr = sum(N[i][i] for i in range(n))
    fci = (tr - n) / tr if tr != 0 else 0.0
    tst = sum(T)
    return fci, tst, n, tr


def main():
    parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
    model_id = sys.argv[2] if len(sys.argv) > 2 else '2'
    meta, groups, diet = load_model(parsed_dir, model_id)
    print(f"Modelo: {meta.get('model_name')} ({meta.get('model_number')})")
    print(f"  Tipo: {meta.get('ecosystem_type')} | Pais: {meta.get('country')}")
    print(f"  Grupos: {len(groups)} | Entradas de dieta: {len(diet)}")
    print('  Referencia:', meta.get('reference', '')[:80].encode('ascii','replace').decode())
    fci, tst, n, tr = compute_fci(groups, diet)
    if fci is None:
        print(f"  ERRO: {tst}")
        return
    print(f"\n  Resultados:")
    print(f"    n (grupos)     = {n}")
    print(f"    TST            = {tst:.4f}")
    print(f"    tr(N)          = {tr:.4f}")
    print(f"    FCI            = {fci:.6f}")
    print(f"    (FCI do P04 ciclo de 2 niveis = 0.230769 para referencia)")


if __name__ == '__main__':
    main()
