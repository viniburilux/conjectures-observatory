#!/usr/bin/env python3
"""Result page for a verdict case that only has a public note, plus the hub rows."""
import csv, json, pathlib, re, sys
from enriquecer import BASE, REPO, VERDICT, STATE, DEFAULT, esc, hub

def note_text(note: pathlib.Path, cid: int):
    s = note.read_text(encoding='utf-8')
    h1 = re.search(r'^#\s+(.+)$', s, re.M).group(1).strip()
    h1 = re.sub(rf'^Caso\s+{cid}\s*[—-]\s*', '', h1)
    def section(name):
        m = re.search(rf'^##\s+{name}\s*$(.*?)(?=^##\s|\Z)', s, re.M | re.S)
        return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    return h1, section('O que encontramos'), section('O que ainda não permite afirmar')

def dossier(root: pathlib.Path, cid: int, title: str, verdict_pt: str, found: str, limits: str, src: str):
    page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Claude Conjecture #{cid}: {esc(title)} · Observatório das Conjecturas</title>
<meta name="description" content="{esc((verdict_pt + ' ' + title)[:158])}">
<link rel="canonical" href="{BASE}casos/{cid}.html">
<meta property="og:type" content="article">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Article","headline":f"Claude Conjecture #{cid}: {title}","identifier":f"Claude Conjecture {cid}","about":{"@type":"CreativeWork","name":f"Claude Conjecture #{cid}","sameAs":f"https://conjectures.claude.com/genome-gazing/{cid}"},"url":f"{BASE}casos/{cid}.html","inLanguage":["pt-BR"],"citation":src,"author":{"@type":"Person","name":"Vinicius Buri Lux"},"isPartOf":{"@type":"WebSite","name":"Observatório das Conjecturas","url":BASE}}, ensure_ascii=False)}</script>
<style>
:root{{--bg:#0b1118;--panel:#111d28;--ink:#e9f1f7;--muted:#9eb0bd;--cyan:#70d6e8;--gold:#e4bd72;--line:#294252}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
a{{color:var(--cyan);text-decoration:none}}.wrap{{max-width:920px;margin:auto;padding:0 22px}}
header{{padding:52px 0 30px;border-bottom:1px solid var(--line);background:radial-gradient(circle at 85% 0,#193846 0,transparent 50%)}}
.eyebrow{{color:var(--cyan);text-transform:uppercase;letter-spacing:.14em;font-size:12px;font-weight:800;margin:0 0 6px}}
.num{{font-size:56px;font-weight:800;color:var(--gold);line-height:1}}h1{{font-size:clamp(28px,5vw,42px);line-height:1.15;margin:10px 0}}
.verdict{{border-left:3px solid var(--gold);background:var(--panel);padding:12px 16px;border-radius:0 10px 10px 0;margin:20px 0 0;font-size:15px}}
main{{padding:30px 0 40px}}.box{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin:0 0 14px}}
h2{{font-size:19px;color:var(--gold);margin:0 0 8px}}.mut{{color:var(--muted);font-size:14px}}
.btn{{display:inline-block;padding:9px 16px;border-radius:99px;background:var(--cyan);color:#06222b;font-weight:800;font-size:14px;margin:6px 6px 0 0}}
.btn.ghost{{background:transparent;color:var(--cyan);border:1px solid var(--cyan)}}
footer{{padding:20px 0 44px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}}
</style></head><body>
<header><div class="wrap">
<p class="eyebrow">Conjectura Claude #{cid} · Claude Conjecture #{cid}</p>
<div class="num">{cid}</div>
<h1>{esc(title)}</h1>
<p class="verdict"><b>{esc(verdict_pt)}</b> <a href="{esc(src)}">ver a fonte</a></p>
</div></header>
<main class="wrap">
<div class="box"><h2>O que encontramos</h2><p>{esc(found)}</p></div>
<div class="box"><h2>O que ainda não permite afirmar</h2><p>{esc(limits)}</p></div>
<div class="box"><h2>Fonte</h2><p><a href="{esc(src)}">{esc(src.replace(REPO,''))}</a></p>
<p class="mut">Hipótese original: <a href="https://conjectures.claude.com/genome-gazing/{cid}">conjectures.claude.com/genome-gazing/{cid}</a></p></div>
<p><a class="btn" href="../resultados/">Todos os vereditos</a><a class="btn ghost" href="../">Observatório</a></p>
</main>
<footer><div class="wrap">Vini Buri · Observatório das Conjecturas · <a href="../tabela-270.md">tabela dos 270</a></div></footer>
</body></html>'''
    (root / 'casos' / f'{cid}.html').write_text(page, encoding='utf-8')

OVERRIDE = {
    '139': 'Falta insumo externo: o projeto é público, mas não registra o sítio de coleta de cada amostra nem qual das duas plantas sustenta cada rizosfera.',
    '54': 'Falta insumo externo: a série pública não registra qual cultura ou linhagem clonal deu origem às células.',
    '161': 'Falta insumo externo: o depósito não liga os BioSamples por registro independente de coleta ou de alíquota.',
    '250': 'Falta insumo externo: existe RNA de Collozoum, mas não DNA do mesmo indivíduo para comparar.',
    '113': 'Inventário documental: os componentes do spliceossomo em N. agilis aparecem reduzidos contra P. laevis. Não é teste de bancada.',
}

REGISTRO = ['4', '43']

def main(root: pathlib.Path) -> int:
    casos_doc = json.loads((root / 'casos.json').read_text(encoding='utf-8'))
    rows = {r['id']: r for r in csv.DictReader((root / 'tabela-270.csv').open(encoding='utf-8'))}
    stamp = casos_doc.get('atualizado') or '2026-12-28'
    casos = casos_doc['casos']
    have = {str(c['id']) for c in casos}
    created = []
    created_rows = []
    verdict_ids = [i for i, r in rows.items() if r['veredito'].strip()]
    for cid in verdict_ids:
        if cid in have:
            continue
        notes = [p for p in sorted((root / 'reanalises').glob(f'{cid}-*.md'))]
        if not notes:
            continue
        h1, found, limits = note_text(notes[0], int(cid))
        v = rows[cid]['veredito'].strip()
        dossier(root, int(cid), h1, OVERRIDE.get(cid) or VERDICT[v][0], found, limits or 'Ver a nota pública.', REPO + notes[0].relative_to(root).as_posix())
        created.append(int(cid))
        created_rows.append({'id': int(cid), 'titulo_pt': h1, 'titulo_en': '',
                             'destino': rows[cid]['destino_observatorio'], 'veredito': v,
                             'evidencia': notes[0].relative_to(root).as_posix(),
                             'url': f'../casos/{cid}.html'})
    # hub rows: every case page plus verdict cases still without one
    extra = []
    for cid in verdict_ids:
        if cid in have or int(cid) in created:
            continue
        extra.append({'id': int(cid), 'titulo_pt': 'Veredito registrado na tabela; nota pública ainda não publicada',
                      'titulo_en': '', 'destino': rows[cid]['destino_observatorio'],
                      'veredito': rows[cid]['veredito'], 'evidencia': 'tabela-270.csv',
                      'url': f'https://conjectures.claude.com/genome-gazing/{cid}'})
    registro_rows = []
    for rid in REGISTRO:
        page = root / 'casos' / f'{rid}.html'
        if not page.exists():
            continue
        html = page.read_text(encoding='utf-8')
        h1 = re.search(r'<h1>(.*?)</h1>', html, re.S)
        title = re.sub(r'<[^>]+>', '', h1.group(1)).split('<')[0].strip() if h1 else f'Caso {rid}'
        registro_rows.append({'id': int(rid), 'titulo_pt': title, 'titulo_en': '',
                              'destino': 'sem-leitura', 'veredito': '',
                              'evidencia': f'casos/{rid}.html', 'url': f'../casos/{rid}.html'})
    hub(casos + created_rows + registro_rows + extra, rows, root / 'resultados', stamp,
        n_pages=len(casos) + len(created) + len(registro_rows))
    urls = ['', 'institucional/', 'resultados/', 'resultados/recibo-historico.html'] + [f"casos/{c['id']}.html" for c in casos] + [f'casos/{c}.html' for c in created] + [f'casos/{r}.html' for r in REGISTRO if (root / 'casos' / f'{r}.html').exists()]
    (root / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(f'<url><loc>{BASE}{u}</loc><lastmod>{stamp}</lastmod></url>' for u in urls)
        + '\n</urlset>\n', encoding='utf-8')
    print(f'new dossier pages: {created}; hub rows: {len(casos) + len(extra)}; sitemap: {len(urls)}')
    return 0

if __name__ == '__main__':
    sys.exit(main(pathlib.Path(sys.argv[1])))
