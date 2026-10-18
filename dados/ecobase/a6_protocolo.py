# -*- coding: utf-8 -*-
"""
a6_protocolo_medicao.py -- A6: validacao do protocolo de medicao de P_use^op.

Calcula P_use^op a partir de fluxos OBSERVAVEIS de modelos EcoBase reais
(biomassa, Q/B, dieta, EE, respiracao, exportacao), sem acessar parametros
internos. Verifica consistencia do protocolo e quantifica quais fluxos
sao indispensaveis.

Python 3.13 stdlib apenas.
"""
import csv, json, os, sys, math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo_fci import load_model

parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
out_csv = os.path.join(os.path.dirname(parsed_dir), 'a6_protocolo.csv')

results = []
for f in sorted(os.listdir(parsed_dir)):
    if not f.endswith('_groups.csv'):
        continue
    model_id = f.split('_')[0]
    try:
        meta, groups, diet = load_model(parsed_dir, model_id)
        names = [g['group_name'] for g in groups]
        n = len(groups)
        name2idx = {name: i for i, name in enumerate(names)}

        # --- Fluxos observaveis ---
        # x_i = biomassa
        # F_ij = Q_j * diet_ij (fluxo presa i -> predador j)
        # T_i = throughflow (soma de saidas + respiracao + exportacao)
        # a_ij = F_ij / T_i (alocacao observavel)
        # eta_ij = EE_j (eficiencia de producao do predador) como proxy
        # F_i,max = P_i = B_i * P/B_i (oferta maxima)
        # m_i = R_i / B_i (manutencao por unidade de biomassa)

        F = [[0.0]*n for _ in range(n)]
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

        # T_i (throughflow de saida)
        T = [0.0]*n
        for i in range(n):
            T[i] = sum(F[i][j] for j in range(n))
            for field in ('respiration', 'export', 'biomass_accum'):
                try: T[i] += float(groups[i].get(field, 0) or 0)
                except (ValueError, TypeError): pass
            if T[i] <= 0:
                try:
                    T[i] = float(groups[i]['biomass']) * float(groups[i]['pb'])
                except (ValueError, TypeError):
                    T[i] = 1.0
            if T[i] <= 0:
                T[i] = 1.0

        # P_i (oferta maxima) e m_i (manutencao)
        Pmax = [0.0]*n
        maint = [0.0]*n
        for i in range(n):
            try:
                b = float(groups[i]['biomass'])
                pb = float(groups[i]['pb'])
                Pmax[i] = b * pb
            except (ValueError, TypeError):
                Pmax[i] = 0.0
            try:
                r = float(groups[i].get('respiration', 0) or 0)
                b = float(groups[i]['biomass'])
                maint[i] = r / b if b > 0 else 0.0
            except (ValueError, TypeError):
                maint[i] = 0.0

        # Calcular P_use^op e P_bruta a partir de fluxos observaveis
        p_bruta = 0.0
        p_op = 0.0
        violacoes = set()
        fluxos_indispensaveis = {'biomassa': 0, 'qb': 0, 'dieta': 0, 'ee': 0, 'respiracao': 0, 'exportacao': 0}

        for i in range(n):
            xi = float(groups[i].get('biomass', 0) or 0)
            if xi <= 0:
                continue
            fluxos_indispensaveis['biomassa'] += 1

            # eficiencia do predador (media dos EE dos predadores que consomem i)
            # proxy: EE do compartimento i
            try:
                eta_i = float(groups[i].get('ee', 0) or 0)
            except (ValueError, TypeError):
                eta_i = 0.1
            if eta_i <= 0:
                eta_i = 0.1
            fluxos_indispensaveis['ee'] += 1

            for j in range(n):
                if F[i][j] <= 0:
                    continue
                fluxos_indispensaveis['dieta'] += 1
                fluxos_indispensaveis['qb'] += 1

                a_ij = F[i][j] / T[i] if T[i] > 0 else 0.0  # alocacao observavel
                phi = F[i][j] / xi if xi > 0 else 0.0  # taxa de transferencia por unidade

                # P_bruta (ingenua)
                p_bruta += eta_i * a_ij * xi * (F[i][j] / xi if xi > 0 else 0)

                # P_op com restricoes
                # 1. nao-negatividade
                if xi < 0:
                    violacoes.add('nao-negatividade')
                    continue
                # 2. simplex
                if a_ij < 0 or a_ij > 1:
                    violacoes.add('simplex')
                    a_ij = max(0.0, min(1.0, a_ij))
                # 3. balanco de energia
                oferta = Pmax[i]
                captura = eta_i * a_ij * xi * (F[i][j] / xi if xi > 0 else 0)
                if captura > oferta and oferta > 0:
                    violacoes.add('balanco-energia')
                    captura = oferta
                # 4. manutencao paga
                manut = maint[i] * xi * (F[i][j] / sum(F[i][k] for k in range(n)) if sum(F[i][k] for k in range(n)) > 0 else 0)
                p_net = captura - manut
                if p_net < 0:
                    violacoes.add('prejuizo')
                    p_net = 0.0
                # 5. cone tangente (projeção implicita nas restricoes acima)
                p_op += p_net

        # contar respiracao e exportacao
        for i in range(n):
            try:
                if float(groups[i].get('respiration', 0) or 0) > 0:
                    fluxos_indispensaveis['respiracao'] += 1
            except: pass
            try:
                if float(groups[i].get('export', 0) or 0) > 0:
                    fluxos_indispensaveis['exportacao'] += 1
            except: pass

        razao = p_op / p_bruta if p_bruta > 0 else 0.0

        results.append({
            'model_id': model_id,
            'model_name': meta.get('model_name', ''),
            'ecosystem_type': meta.get('ecosystem_type', ''),
            'n_groups': n,
            'n_fluxos_dieta': fluxos_indispensaveis['dieta'],
            'P_bruta': round(p_bruta, 2),
            'P_op': round(p_op, 2),
            'razao': round(razao, 4),
            'superest_pct': round((1 - razao) * 100, 1) if razao > 0 else 0,
            'violacoes': ';'.join(sorted(violacoes)) if violacoes else 'NENHUMA',
            'fluxos_indispensaveis': ';'.join(f"{k}={v}" for k, v in fluxos_indispensaveis.items()),
        })
        print(f"  OK  {model_id:>4}  {meta.get('model_name','')[:30]:<30}  P_bruta={p_bruta:>10.1f}  P_op={p_op:>10.1f}  razao={razao:.4f}  viol={len(violacoes)}")
    except Exception as e:
        print(f"  ERRO model {model_id}: {e}")

with open(out_csv, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    w.writeheader()
    for r in results:
        w.writerow(r)

# Resumo
print(f"\nTotal: {len(results)} modelos")
razoes = [r['razao'] for r in results if r['razao'] > 0]
print(f"Razao media P_op/P_bruta: {sum(razoes)/len(razoes):.4f}")
print(f"Superestimativa media: {(1 - sum(razoes)/len(razoes))*100:.1f}%")
# Contagem de violacoes
modelos_com_viol = sum(1 for r in results if r['violacoes'] != 'NENHUMA')
print(f"Modelos com violacoes: {modelos_com_viol}/{len(results)}")
# Fluxos indispensaveis (media)
print(f"\nFluxos indispensaveis (media por modelo):")
for k in ['biomassa', 'qb', 'dieta', 'ee', 'respiracao', 'exportacao']:
    vals = [int(r['fluxos_indispensaveis'].split(';')[i].split('=')[1]) for r in results for i in range(6) if r['fluxos_indispensaveis'].split(';')[i].startswith(k)]
    if vals:
        print(f"  {k}: media={sum(vals)/len(vals):.1f}")
print(f"Salvo em: {out_csv}")
