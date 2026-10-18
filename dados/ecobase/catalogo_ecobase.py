# -*- coding: utf-8 -*-
"""
catalogo_ecobase.py -- Gera catalogo resumido dos modelos EcoBase parseados.

Le os metadados JSON de cada modelo e gera:
  - dados/ecobase/CATALOGO.md  (tabela legivel)
  - dados/ecobase/catalogo.csv  (para uso programatico)
"""
import os, json, csv, glob

base = os.path.dirname(os.path.abspath(__file__))
parsed_dir = os.path.join(base, 'parsed')
out_dir = base

rows = []
for jf in sorted(glob.glob(os.path.join(parsed_dir, '*_metadata.json'))):
    with open(jf, encoding='utf-8') as f:
        m = json.load(f)
    # contar grupos e dieta
    prefix = os.path.basename(jf).replace('_metadata.json', '')
    groups_file = os.path.join(parsed_dir, prefix + '_groups.csv')
    diet_file = os.path.join(parsed_dir, prefix + '_diet.csv')
    n_groups = 0
    n_diet = 0
    if os.path.exists(groups_file):
        with open(groups_file, encoding='utf-8') as f:
            n_groups = sum(1 for _ in f) - 1
    if os.path.exists(diet_file):
        with open(diet_file, encoding='utf-8') as f:
            n_diet = sum(1 for _ in f) - 1
    rows.append({
        'model_number': m.get('model_number', ''),
        'model_name': m.get('model_name', ''),
        'ecosystem_type': m.get('ecosystem_type', ''),
        'country': m.get('country', ''),
        'model_year': m.get('model_year', ''),
        'model_period': m.get('model_period', ''),
        'author': m.get('author', ''),
        'reference': m.get('reference', ''),
        'num_groups': m.get('num_group', ''),
        'groups_parsed': n_groups,
        'diet_entries': n_diet,
        'currency_units': m.get('currency_units', ''),
        'fisheries': m.get('fisheries', ''),
        'whole_food_web': m.get('whole_food_web', ''),
        'dissemination_allow': m.get('dissemination_allow', ''),
    })

# CSV
csv_path = os.path.join(out_dir, 'catalogo.csv')
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    for r in rows:
        w.writerow(r)

# Markdown
md_path = os.path.join(out_dir, 'CATALOGO.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write("# Catalogo de Modelos EcoBase (dados reais validados)\n\n")
    f.write(f"> {len(rows)} modelos parseados. Fonte: EcoBase (ecobase.ecopath.org).\n")
    f.write("> Cada modelo tem: `<id>_<nome>_metadata.json`, `<id>_<nome>_groups.csv`, `<id>_<nome>_diet.csv`\n\n")
    f.write("| # | Nome | Tipo | Pais | Ano | Grupos | Dieta | Referencia (abrev.) |\n")
    f.write("|---|------|------|------|-----|--------|-------|---------------------|\n")
    for r in rows:
        ref = r['reference'][:60] + '...' if len(r['reference']) > 60 else r['reference']
        f.write(f"| {r['model_number']} | {r['model_name']} | {r['ecosystem_type']} | {r['country']} | {r['model_year']} | {r['groups_parsed']} | {r['diet_entries']} | {ref} |\n")

print(f"Catalogo gerado: {len(rows)} modelos")
print(f"  CSV: {csv_path}")
print(f"  MD:  {md_path}")
# resumo de tipos de ecossistema
from collections import Counter
tipos = Counter(r['ecosystem_type'] for r in rows)
print(f"\nTipos de ecossistema: {dict(tipos)}")
print(f"Total de grupos: {sum(r['groups_parsed'] for r in rows)}")
print(f"Total de entradas de dieta: {sum(r['diet_entries'] for r in rows)}")
