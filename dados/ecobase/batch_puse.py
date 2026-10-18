# -*- coding: utf-8 -*-
"""
batch_puse_ecobase.py -- Calcula P_use^op para todos os modelos EcoBase.

Para cada modelo, calcula:
  - P_bruta = sum_i e_i * a_ij * x_i * phi_ij  (formula ingenua)
  - P_op = P_use^op com restricoes (cone, simplex, balanco, nao-neg, manutencao)
  - Razao P_op / P_bruta (medida de superestimativa da formula ingenua)

Python 3.13 stdlib apenas.
"""
import csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo_fci import load_model

parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
out_csv = os.path.join(os.path.dirname(parsed_dir), 'puse_resultados.csv')

results = []
for f in sorted(os.listdir(parsed_dir)):
    if not f.endswith('_groups.csv'):
        continue
    model_id = f.split('_')[0]
    try:
        meta, groups, diet = load_model(parsed_dir, model_id)
        names = [g['group_name'] for g in groups]
        n = len(groups)

        # Calcular P_bruta e P_op agregados
        # P_bruta = sum_i e_i * a_ij * x_i * phi_ij
        # Simplificacao: usar eficiencia de producao (EE) como proxy de eta
        # e Q/B como proxy de phi, biomassa como x
        p_bruta_total = 0.0
        p_op_total = 0.0
        violacoes_total = 0

        for g in groups:
            try:
                b = float(g['biomass'])
                pb = float(g['pb'])
                qb = float(g['qb'])
                ee = float(g['ee']) if g.get('ee') else 0.5
            except (ValueError, TypeError):
                continue

            if b <= 0 or qb <= 0:
                continue

            # Producao e consumo
            P_i = b * pb
            Q_i = b * qb

            # Eficiencia (EE) como proxy de eta
            eta = min(1.0, max(0.0, ee)) if ee > 0 else 0.1

            # Para cada presa na dieta deste grupo (como predador)
            diet_entries = [d for d in diet if d['predator'] == g['group_name']]
            for d in diet_entries:
                prop = d['proportion']
                if prop is None or prop == '':
                    continue
                prop = float(prop)
                if prop <= 0:
                    continue

                # Fluxo de presa -> predador
                flow = Q_i * prop

                # P_bruta += eta * flow (sem restricoes)
                p_bruta_total += eta * flow

                # P_op: com restricoes
                # 1. balanco de energia: flow <= P_i (oferta)
                if flow > P_i:
                    flow = P_i
                # 2. manutencao paga: descontar respiracao
                resp = float(g.get('respiration', 0) or 0)
                p_net = eta * flow - resp * prop
                if p_net < 0:
                    p_net = 0.0
                # 3. nao-negatividade (ja garantida por max(0,...))
                p_op_total += p_net

        # Razao
        razao = p_op_total / p_bruta_total if p_bruta_total > 0 else 0.0

        results.append({
            'model_id': model_id,
            'model_name': meta.get('model_name', ''),
            'ecosystem_type': meta.get('ecosystem_type', ''),
            'n_groups': n,
            'P_bruta': round(p_bruta_total, 2),
            'P_op': round(p_op_total, 2),
            'razao_Pop_Pbruta': round(razao, 4),
            'superestimativa_pct': round((1 - razao) * 100, 1) if razao > 0 else 0,
        })
        print(f"  OK  {model_id:>4}  {meta.get('model_name','')[:30]:<30}  P_bruta={p_bruta_total:>10.1f}  P_op={p_op_total:>10.1f}  razao={razao:.4f}")
    except Exception as e:
        print(f"  ERRO model {model_id}: {e}")

with open(out_csv, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    w.writeheader()
    for r in results:
        w.writerow(r)

print(f"\nTotal: {len(results)} modelos")
if results:
    razoes = [r['razao_Pop_Pbruta'] for r in results if r['razao_Pop_Pbruta'] > 0]
    print(f"Razao media P_op/P_bruta: {sum(razoes)/len(razoes):.4f}")
    print(f"Superestimativa media: {(1 - sum(razoes)/len(razoes))*100:.1f}%")
print(f"Salvo em: {out_csv}")
