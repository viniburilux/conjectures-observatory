#!/usr/bin/env python3
"""Re-sync public case state from a state table (TSV/CSV), then rebuild.

Expected columns (order free, names case-insensitive, aliases accepted):
  id | destino | estado | experimento | canais | evidencia | veredito
Dry run by default: prints what would change and refuses unknown ids/values.
Nothing is written unless --apply is passed; the generator/enricher/hub only run
with --rebuild.
"""
import argparse, csv, json, pathlib, re, subprocess, sys

DEST_ALIASES = {
    'em-investigacao': 'em-investigacao', 'investigando': 'em-investigacao',
    'bloqueio-externo': 'bloqueio-externo', 'bloqueado-parcial': 'bloqueio-externo',
    'proxima-etapa-experimental': 'proxima-etapa-experimental', 'proxima-etapa': 'proxima-etapa-experimental',
    'nulo-informativo': 'nulo-informativo', 'nulo': 'nulo-informativo',
    'sustentado': 'sustentado',
    'fechado-evidencia-externa': 'fechado-evidencia-externa',
    'avaliacao-elegibilidade': 'avaliacao-elegibilidade',
    'bancada': 'bancada', 'computacional-condicional': 'computacional-condicional',
    'veredito-documental': 'veredito-documental',
}

def norm(s): return (s or '').strip().lower().replace('_', '-').replace(' ', '-')

def read_table(path: pathlib.Path):
    raw = path.read_text(encoding='utf-8')
    sep = '\t' if '\t' in raw.splitlines()[0] else ','
    rows = list(csv.DictReader(raw.splitlines(), delimiter=sep))
    out = {}
    for r in rows:
        low = {norm(k): v for k, v in r.items() if k}
        cid = str(low.get('id') or low.get('caso') or '').strip()
        if not cid.isdigit():
            continue
        out[cid] = {'destino': norm(low.get('destino') or low.get('destino-observatorio') or low.get('estado-cientifico')),
                    'estado': (low.get('estado') or '').strip(),
                    'experimento': norm(low.get('experimento') or low.get('experimento-computacional-rodado')),
                    'canais': (low.get('canais') or low.get('canais-abordados') or '').strip(),
                    'evidencia': (low.get('evidencia') or low.get('link-observatorio') or '').strip(),
                    'veredito': norm(low.get('veredito'))}
    return out

def update_casos_vivos(root: pathlib.Path, state: dict) -> list:
    p = root / 'casos-vivos.md'
    s = p.read_text(encoding='utf-8')
    changed = []
    parts = re.split(r'(?m)^## ', s)
    for i, block in enumerate(parts):
        m = re.match(r'(\d+)\.', block)
        if not m or m.group(1) not in state:
            continue
        cid = m.group(1); st = state[cid]
        new = block
        if st['destino']:
            new = re.sub(r'(?m)^(Destino: )[^.]+\.', lambda mm: mm.group(1) + st['destino'] + '.', new, count=1)
        if st['estado']:
            new = re.sub(r'(?m)^(Estado: )[^.]+\.', lambda mm: mm.group(1) + st['estado'] + '.', new, count=1)
        if st['experimento'] in ('sim', 'true', 'yes', 'nao', 'não', 'false', 'no'):
            val = 'sim' if st['experimento'] in ('sim', 'true', 'yes') else 'não'
            new = re.sub(r'(?m)^(Experimento computacional rodado: )[^.]+\.', lambda mm: mm.group(1) + val + '.', new, count=1)
        if st['canais'].isdigit():
            new = re.sub(r'(?m)^(Canais abordados: )\d+', lambda mm: mm.group(1) + st['canais'], new, count=1)
        if st['evidencia']:
            ev = st['evidencia']
            label = ev.split('/')[-1]
            new = re.sub(r'(?m)^(Evidência pública: )\[[^\]]+\]\([^)]+\)', lambda mm: f'{mm.group(1)}[{label}]({ev})', new, count=1)
        if new != block:
            changed.append(int(cid)); parts[i] = new
    p.write_text('## '.join(parts), encoding='utf-8')
    return changed

def update_tabela(root: pathlib.Path, state: dict) -> list:
    p = root / 'tabela-270.csv'
    rows = list(csv.DictReader(p.open(encoding='utf-8')))
    fields = list(rows[0])
    changed = []
    for r in rows:
        st = state.get(r['id'].strip())
        if not st:
            continue
        before = dict(r)
        if st['destino']: r['destino_observatorio'] = st['destino']
        if st['experimento'] in ('sim', 'true', 'yes', 'nao', 'não', 'false', 'no'):
            r['experimento_computacional_rodado'] = 'true' if st['experimento'] in ('sim', 'true', 'yes') else 'false'
        if st['canais'].isdigit(): r['canais_abordados'] = st['canais']
        if st['evidencia']: r['link_observatorio'] = st['evidencia']
        if st['veredito']: r['veredito'] = st['veredito']
        if r != before: changed.append(int(r['id']))
    with p.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    return changed

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('root', type=pathlib.Path)
    ap.add_argument('table', type=pathlib.Path)
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--rebuild', action='store_true')
    a = ap.parse_args()
    state = read_table(a.table)
    casos = {str(c['id']) for c in json.loads((a.root / 'casos.json').read_text())['casos']}
    unknown = sorted(set(state) - casos, key=int)
    bad_dest = sorted({v['destino'] for v in state.values() if v['destino'] and v['destino'] not in DEST_ALIASES})
    if bad_dest:
        print('unknown destino values, refusing:', bad_dest); return 2
    print(f'rows in table: {len(state)}; in public cases: {len(state) - len(unknown)}; outside the snapshot: {len(unknown)}')
    if unknown: print('outside snapshot (ignored for pages):', unknown[:20])
    if not a.apply:
        print('dry run; pass --apply to write')
        return 0
    ch1 = update_casos_vivos(a.root, state)
    ch2 = update_tabela(a.root, state)
    print(f'casos-vivos.md updated: {len(ch1)} cases {ch1[:10]}')
    print(f'tabela-270.csv updated: {len(ch2)} rows {ch2[:10]}')
    if a.rebuild:
        for cmd in (['python3', 'gerar-paginas-casos.py', str(a.root)],
                    ['python3', 'enriquecer-casos.py', str(a.root)],
                    ['python3', 'gerar-resultados.py', str(a.root)]):
            print('running', cmd[1]); subprocess.run(cmd, check=True, cwd=a.root)
    return 0

if __name__ == '__main__':
    sys.exit(main())
