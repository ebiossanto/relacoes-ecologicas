# -*- coding: utf-8 -*-
"""
e4_lump.py -- Experimento E4: distância de lumpability ΔHid em redes reais.

Mede o custo de agregação hierárquica (Markovização + lumping) em modelos
EcoBase reais. Agrega grupos por guilda funcional (produtores, consumidores
primários, secundários, etc.) e mede a diferença entre a dinâmica fina e
a dinâmica agregada.

ΔHid = S_micro - S_macro (produção de entropia estocástica, E-11.8)
Critério: ΔHid >= 0 em todos os níveis (não-negatividade da perda de informação).

Python 3.13 stdlib apenas. Reutiliza lib_rede.py.
"""
import csv, json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # project root
from lib_rede import (throughflow_from_F, fci, ascendencia, lump, stat_dist,
                      mult, simulate_taylor, trajetoria, dist_matrices)

# ---------------------------------------------------------------------
# 1. Carregar modelo EcoBase e construir matriz de fluxos
# ---------------------------------------------------------------------
def load_ecobase(parsed_dir, model_id):
    files = [f for f in os.listdir(parsed_dir) if f.startswith(f"{model_id}_") and f.endswith('_groups.csv')]
    if not files:
        raise FileNotFoundError(f"Modelo {model_id} nao encontrado")
    prefix = files[0].replace('_groups.csv', '')
    groups = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_groups.csv'), encoding='utf-8')))
    diet = list(csv.DictReader(open(os.path.join(parsed_dir, prefix + '_diet.csv'), encoding='utf-8')))
    meta = json.load(open(os.path.join(parsed_dir, prefix + '_metadata.json'), encoding='utf-8'))
    return meta, groups, diet


def build_flow_matrix(groups, diet):
    """Constrói matriz de fluxos F (n×n) a partir de grupos e dieta."""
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
    # throughflow
    T = throughflow_from_F(F,
        respiration=[float(g.get('respiration', 0) or 0) for g in groups],
        export=[float(g.get('export', 0) or 0) for g in groups],
        accum=[float(g.get('biomass_accum', 0) or 0) for g in groups])
    return names, F, T


# ---------------------------------------------------------------------
# 2. Agregação por guilda funcional
# ---------------------------------------------------------------------
def guild_from_name(name):
    """Classifica um grupo em guilda funcional (heurística por nome)."""
    name_l = name.lower()
    if any(k in name_l for k in ['phyto', 'primary prod', 'macroalg', 'seaweed', 'detritus']):
        return 'produtor'
    if any(k in name_l for k in ['zooplankton', 'mesozoo', 'microzoo', 'marozoo']):
        return 'consumidor_primario'
    if any(k in name_l for k in ['bacteria', 'decomp', 'deposit feed', 'suspension feed', 'echinoderm']):
        return 'decompositor'
    if any(k in name_l for k in ['fish', 'cod', 'hake', 'herring', 'mackerel', 'pilchard', 'scad', 'sprat', 'whiting', 'sole', 'plaice', 'dab', 'gurnard', 'mullet', 'pollock', 'sandeel']):
        return 'consumidor_secundario'
    if any(k in name_l for k in ['shark', 'seal', 'bird', 'cetacean', 'whale', 'dolphin', 'mammal', 'predator']):
        return 'topo'
    return 'outro'


def aggregate_by_guild(names, F, T):
    """Agrega grupos por guilda. Retorna (guild_names, F_guild, T_guild, mapping)."""
    guilds = [guild_from_name(n) for n in names]
    unique = sorted(set(guilds))
    g2idx = {g: i for i, g in enumerate(unique)}
    mapping = [g2idx[g] for g in guilds]
    ng = len(unique)
    Fg = [[0.0] * ng for _ in range(ng)]
    for i in range(len(names)):
        for j in range(len(names)):
            Fg[mapping[i]][mapping[j]] += F[i][j]
    Tg = [0.0] * ng
    for g in range(ng):
        Tg[g] = sum(Fg[g][j] for j in range(ng))
        # adicionar throughflow residual (respiracao, export, accum) proporcional
        for i in range(len(names)):
            if mapping[i] == g:
                # adicionar residuo
                resid = T[i] - sum(F[i][j] for j in range(len(names)))
                Tg[g] += resid
        if Tg[g] <= 0:
            Tg[g] = 1.0
    return unique, Fg, Tg, mapping


# ---------------------------------------------------------------------
# 3. Entropia de producao estocastica (E-11.8)
# ---------------------------------------------------------------------
def entropia_producao(F, T, n):
    """
    S_dot = sum_{i<j} (F_ij - F_ji) * log(F_ij / F_ji)
    (producao de entropia estocastica para processo de Markov).
    Capado para evitar overflow.
    """
    S = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            fij = F[i][j]
            fji = F[j][i]
            if fij > 0 and fji > 0:
                ratio = fij / fji
                if ratio > 1e6:
                    ratio = 1e6
                if ratio < 1e-6:
                    ratio = 1e-6
                S += (fij - fji) * math.log(ratio)
            elif fij > 0 and fji == 0:
                S += fij * math.log(1e6)  # fluxo fortemente irreversivel
            elif fji > 0 and fij == 0:
                S -= fji * math.log(1e6)
    return S


# ---------------------------------------------------------------------
# 4. Teste de lumpability forte (Kemeny-Snell)
# ---------------------------------------------------------------------
def lumpability_strong(L, groups, n_groups):
    """
    Verifica lumpability forte: para cada par de grupos (a,b),
    a taxa de saida de qualquer microestado em 'a' para 'b' deve ser igual.
    Retorna (violada, spread_max).
    """
    membros = {g: [] for g in range(n_groups)}
    for idx, g in groups.items():
        membros[g].append(idx)
    max_spread = 0.0
    for ga in range(n_groups):
        for gb in range(n_groups):
            if ga == gb:
                continue
            taxas = []
            for i in membros[ga]:
                taxa = sum(L[i][j] for j in membros[gb])
                taxas.append(taxa)
            if len(taxas) > 1:
                spread = max(taxas) - min(taxas)
                max_spread = max(max_spread, spread)
    violada = max_spread > 1e-9
    return violada, max_spread


# ---------------------------------------------------------------------
# 5. Execucao principal
# ---------------------------------------------------------------------
def processar_modelo(parsed_dir, model_id):
    meta, groups, diet = load_ecobase(parsed_dir, model_id)
    names, F, T = build_flow_matrix(groups, diet)
    n = len(names)

    # FCI original
    fci_orig = fci(T, F)

    # Ascendencia original
    A, C, Phi = ascendencia(T, F)

    # Entropia de producao original
    S_micro = entropia_producao(F, T, n)

    # Agregacao por guilda
    guild_names, Fg, Tg, mapping = aggregate_by_guild(names, F, T)
    ng = len(guild_names)

    # FCI agregado
    fci_agg = fci(Tg, Fg)

    # Entropia de producao agregada
    S_macro = entropia_producao(Fg, Tg, ng)

    # Delta_hid
    delta_hid = S_micro - S_macro

    # Lumpability forte no nivel micro (grupos individuais -> guildas)
    groups_dict = {i: mapping[i] for i in range(n)}
    violada, spread = lumpability_strong(F, groups_dict, ng)

    # Distancia entre dinamica fina e agregada (trajetoria) - normalizada
    # Normalizar F para evitar overflow na exponencial matricial
    maxF = max(F[i][j] for i in range(n) for j in range(n)) if any(F[i][j] != 0 for i in range(n) for j in range(n)) else 1.0
    if maxF <= 0:
        maxF = 1.0
    Fn = [[F[i][j] / maxF for j in range(n)] for i in range(n)]
    Fgn = [[Fg[i][j] / maxF for j in range(ng)] for i in range(ng)]
    Tn = [t / maxF for t in T]
    Tgn = [t / maxF for t in Tg]

    d_traj = -1.0
    try:
        x0_fine = [1.0 / n] * n
        x0_agg = [sum(x0_fine[i] for i in range(n) if mapping[i] == g) for g in range(ng)]
        traj_fine = trajetoria(Fn, x0_fine, passo=0.005, n_passos=50)
        traj_agg = trajetoria(Fgn, x0_agg, passo=0.005, n_passos=50)
        traj_fine_agg = [[sum(traj_fine[t][i] for i in range(n) if mapping[i] == g) for g in range(ng)] for t in range(len(traj_fine))]
        d_traj = math.sqrt(sum(sum((traj_fine_agg[t][g] - traj_agg[t][g])**2 for g in range(ng)) for t in range(len(traj_fine))) / len(traj_fine))
    except Exception:
        d_traj = -1.0

    return {
        'model_id': model_id,
        'model_name': meta.get('model_name', ''),
        'ecosystem_type': meta.get('ecosystem_type', ''),
        'n_groups': n,
        'n_guilds': ng,
        'guilds': ';'.join(guild_names),
        'FCI_fine': round(fci_orig, 6),
        'FCI_agg': round(fci_agg, 6),
        'TST': round(sum(T), 2),
        'Ascendencia': round(A, 2),
        'Phi': round(Phi, 2),
        'S_micro': round(S_micro, 4),
        'S_macro': round(S_macro, 4),
        'Delta_hid': round(delta_hid, 4),
        'Delta_hid_negativo': 'SIM' if delta_hid < 0 else 'nao',
        'lumpability_violada': 'SIM' if violada else 'nao',
        'spread_max': round(spread, 6),
        'd_traj': round(d_traj, 6),
    }


def main():
    parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
    model_ids = sys.argv[2:] if len(sys.argv) > 2 else None

    if model_ids is None:
        # processar todos
        files = sorted(set(f.split('_')[0] for f in os.listdir(parsed_dir) if f.endswith('_groups.csv')))
        model_ids = files

    print(f"Processando {len(model_ids)} modelos...")
    results = []
    for mid in model_ids:
        try:
            r = processar_modelo(parsed_dir, mid)
            results.append(r)
            print(f"  OK  {mid:>4}  {r['model_name'][:30]:<30}  n={r['n_groups']:>3}  guilds={r['n_guilds']}  "
                  f"FCI={r['FCI_fine']:.4f}  dHid={r['Delta_hid']:.4f}  lump_viol={r['lumpability_violada']}")
        except Exception as e:
            print(f"  ERRO {mid}: {e}")

    if not results:
        print("Nenhum resultado.")
        return

    out_csv = os.path.join(os.path.dirname(parsed_dir), 'e4_lump_resultados.csv')
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        w.writeheader()
        for r in results:
            w.writerow(r)

    print(f"\nTotal: {len(results)} modelos")
    neg = sum(1 for r in results if r['Delta_hid_negativo'] == 'SIM')
    viol = sum(1 for r in results if r['lumpability_violada'] == 'SIM')
    print(f"Delta_hid < 0: {neg}/{len(results)}")
    print(f"Lumpability violada: {viol}/{len(results)}")
    print(f"d_traj medio: {sum(r['d_traj'] for r in results)/len(results):.6f}")
    print(f"Salvo em: {out_csv}")


if __name__ == '__main__':
    main()
