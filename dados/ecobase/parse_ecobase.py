# -*- coding: utf-8 -*-
"""
parse_ecobase.py -- Parser de modelos EcoBase (XML SOAP) para CSV/JSON.

Extrai de cada modelo:
  - metadados (nome, autor, referencia, num grupos, periodo, ecossistema)
  - grupos (biomassa, P/B, Q/B, EE, GE, respiracao, etc.)
  - matriz de dieta (presas x predadores)

Uso:
  python parse_ecobase.py <arquivo_modelo.txt> [pasta_saida]
  python parse_ecobase.py --all <pasta_raw> <pasta_saida>

Saida (por modelo):
  <saida>/<modelo_id>_metadata.json
  <saida>/<modelo_id>_groups.csv
  <saida>/<modelo_id>_diet.csv
"""
import xml.etree.ElementTree as ET
import os, sys, json, csv, glob


def parse_model(path):
    tree = ET.parse(path)
    root = tree.getroot()

    # --- metadados ---
    md = root.find('model_descr')
    metadata = {}
    if md is not None:
        for child in md:
            metadata[child.tag] = (child.text or '').strip()
    # limpar campos longos/irrelevantes
    for k in ('description', 'geographic_extent', 'pedigree_assignment_descr',
              'pedigree_descr', 'stanza_descr', 'diet_descr', 'catch_descr',
              'fleet_descr', 'variable_cost', 'fixed_cost', 'sailing_cost',
              'shadow_price', 'pedigree_assignment'):
        metadata.pop(k, None)

    # --- grupos ---
    groups = []
    gd = root.find('group_descr')
    if gd is not None:
        for g in gd.findall('group'):
            row = {}
            for child in g:
                tag = child.tag
                text = (child.text or '').strip()
                if tag == 'diet':
                    # dieta vem separada; ignora aqui
                    continue
                # tenta converter para numero
                try:
                    row[tag] = float(text)
                except (ValueError, TypeError):
                    row[tag] = text
            groups.append(row)

    # --- dieta ---
    diet = []
    if gd is not None:
        for g in gd.findall('group'):
            gname = g.findtext('group_name', '').strip()
            gseq = g.findtext('group_seq', '').strip()
            dd = g.find('diet_descr')
            if dd is None:
                continue
            for d in dd.findall('diet'):
                prey = d.findtext('prey_seq', '').strip()
                prop = d.findtext('proportion', '').strip()
                try:
                    prop_f = float(prop)
                except (ValueError, TypeError):
                    prop_f = None
                try:
                    prey_i = int(prey)
                except (ValueError, TypeError):
                    prey_i = prey
                diet.append({
                    'predator': gname,
                    'predator_seq': gseq,
                    'prey_seq': prey_i,
                    'proportion': prop_f,
                })
    # mapear prey_seq -> nome
    seq2name = {}
    for g in groups:
        seq = g.get('group_seq', '')
        try:
            seq_key = str(int(float(seq)))
        except (ValueError, TypeError):
            seq_key = str(seq).strip()
        seq2name[seq_key] = g.get('group_name', '')
    for d in diet:
        try:
            d['prey_name'] = seq2name.get(str(int(float(d['prey_seq']))), f"seq_{d['prey_seq']}")
        except (ValueError, TypeError):
            d['prey_name'] = seq2name.get(str(d['prey_seq']).strip(), f"seq_{d['prey_seq']}")

    return metadata, groups, diet, seq2name


def save_model(path, outdir):
    metadata, groups, diet, seq2name = parse_model(path)
    model_id = metadata.get('model_number', os.path.splitext(os.path.basename(path))[0])
    model_name = metadata.get('model_name', 'unknown')
    # sanitizar nome para uso em nome de arquivo
    for ch in ' ,/\\:*?"<>|':
        model_name = model_name.replace(ch, '_')
    model_name = model_name.replace('__', '_').strip('_')

    os.makedirs(outdir, exist_ok=True)
    prefix = f"{model_id}_{model_name}"

    # metadata JSON
    with open(os.path.join(outdir, f"{prefix}_metadata.json"), 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)

    # groups CSV
    if groups:
        # colunas canonicas (as que existem)
        all_keys = []
        seen = set()
        for g in groups:
            for k in g.keys():
                if k not in seen:
                    seen.add(k)
                    all_keys.append(k)
        # ordena: group_seq, group_name primeiro
        priority = ['group_seq', 'group_name', 'biomass', 'biomass_habitat_area',
                    'habitat_area', 'pb', 'qb', 'ee', 'ge', 'respiration',
                    'biomass_accum', 'biomass_accum_rate', 'emigration', 'immigration',
                    'export', 'other_mort', 'gs', 'pp', 'vbk']
        ordered = [k for k in priority if k in all_keys] + [k for k in all_keys if k not in priority]
        with open(os.path.join(outdir, f"{prefix}_groups.csv"), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=ordered)
            w.writeheader()
            for g in groups:
                w.writerow({k: g.get(k, '') for k in ordered})

    # diet CSV
    if diet:
        with open(os.path.join(outdir, f"{prefix}_diet.csv"), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=['predator', 'predator_seq', 'prey_name', 'prey_seq', 'proportion', 'import'])
            w.writeheader()
            for d in diet:
                w.writerow(d)

    return metadata, len(groups), len(diet)


def main():
    if len(sys.argv) < 2:
        print("Uso: parse_ecobase.py <arquivo> [saida]  |  --all <pasta_raw> <pasta_saida>")
        sys.exit(1)

    if sys.argv[1] == '--all':
        raw_dir = sys.argv[2]
        out_dir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(raw_dir, '..', 'parsed')
        os.makedirs(out_dir, exist_ok=True)
        files = sorted(glob.glob(os.path.join(raw_dir, 'model_*.txt')))
        # ignora arquivos _output
        files = [f for f in files if '_output' not in os.path.basename(f)]
        print(f"Encontrados {len(files)} modelos para parsear")
        ok = 0
        for fp in files:
            try:
                meta, ng, nd = save_model(fp, out_dir)
                mid = meta.get('model_number', '?')
                name = meta.get('model_name', '?')
                print(f"  OK  model {mid:>4}  {name[:40]:<40}  grupos={ng:>3}  dieta={nd:>3}")
                ok += 1
            except Exception as e:
                print(f"  ERRO {os.path.basename(fp)}: {e}")
        print(f"\nParseados com sucesso: {ok}/{len(files)}")
    else:
        path = sys.argv[1]
        outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(path)
        meta, ng, nd = save_model(path, outdir)
        print(f"Modelo: {meta.get('model_name')}  grupos={ng}  dieta={nd}")
        print(f"Saida em: {outdir}")


if __name__ == '__main__':
    main()
