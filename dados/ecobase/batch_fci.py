# -*- coding: utf-8 -*-
"""
batch_fci_ecobase.py -- Calcula FCI para todos os modelos EcoBase parseados.

Gera dados/ecobase/fci_resultados.csv com FCI, TST, n, tr(N) para cada modelo.
Python 3.13 stdlib apenas.
"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo_fci import load_model, compute_fci

parsed_dir = sys.argv[1] if len(sys.argv) > 1 else 'dados/ecobase/parsed'
out_csv = os.path.join(os.path.dirname(parsed_dir), 'fci_resultados.csv')

results = []
for f in sorted(os.listdir(parsed_dir)):
    if not f.endswith('_groups.csv'):
        continue
    model_id = f.split('_')[0]
    try:
        meta, groups, diet = load_model(parsed_dir, model_id)
        fci, tst, n, tr = compute_fci(groups, diet)
        if fci is None:
            print(f"  ERRO model {model_id}: {tst}")
            continue
        results.append({
            'model_id': model_id,
            'model_name': meta.get('model_name', ''),
            'ecosystem_type': meta.get('ecosystem_type', ''),
            'country': meta.get('country', ''),
            'n_groups': n,
            'TST': round(tst, 2),
            'tr_N': round(tr, 4),
            'FCI': round(fci, 6),
            'reference': meta.get('reference', '')[:80],
        })
        print(f"  OK  {model_id:>4}  {meta.get('model_name','')[:35]:<35}  n={n:>3}  FCI={fci:.6f}")
    except Exception as e:
        print(f"  ERRO model {model_id}: {e}")

with open(out_csv, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    w.writeheader()
    for r in results:
        w.writerow(r)

print(f"\nTotal: {len(results)} modelos processados")
print(f"FCI medio: {sum(r['FCI'] for r in results)/len(results):.6f}")
print(f"FCI min:   {min(r['FCI'] for r in results):.6f}")
print(f"FCI max:   {max(r['FCI'] for r in results):.6f}")
print(f"Salvo em: {out_csv}")
