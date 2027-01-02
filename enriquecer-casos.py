#!/usr/bin/env python3
"""Make each case page findable and verdict-first.

Idempotent post-step for casos/*.html: title with the exact search phrase,
verdict-first description, canonical, JSON-LD, visible conjecture id and verdict
with its source. Also writes /resultados/index.html, sitemap.xml and robots.txt.
Run after gerar-paginas-casos.py; never rewrites case content.
"""
import csv, html, json, pathlib, re, sys

BASE = 'https://viniburilux.github.io/conjectures-observatory/'
REPO = 'https://github.com/viniburilux/conjectures-observatory/blob/main/'
MARK = '<!-- achavel:begin -->'

VERDICT = {
    'veredito-documental': ('Veredito documental: o registro público foi corrigido. Não é teste de bancada.',
                            'Documentary verdict: the public record was corrected. Not a bench test.',
                            'veredito documental', 'documentary verdict'),
    'nulo-informativo': ('Nulo informativo: o teste computacional não sustentou a rota avaliada.',
                         'Informative null: the computational test did not support the route evaluated.',
                         'nulo informativo', 'informative null'),
}
STATE = {
    'proxima-etapa-experimental': ('Sem veredito científico ainda. Desenho de teste publicado, à espera de parceiro de bancada.',
                                   'No scientific verdict yet. Test design published, waiting for a bench partner.',
                                   'pronto para bancada', 'ready for the bench'),
    'bloqueio-externo': ('Sem veredito científico ainda. Travado num dado externo que falta.',
                         'No scientific verdict yet. Stuck on a missing external piece.',
                         'falta uma peça externa', 'missing external piece'),
    'em-investigacao': ('Sem veredito científico ainda. Investigação em andamento.',
                        'No scientific verdict yet. Investigation in progress.',
                        'investigando agora', 'investigating now'),
    'sustentado': ('Sinal de pé no recorte testado; ainda sem veredito final.',
                   'Signal standing in the tested slice; no final verdict yet.',
                   'sinal de pé', 'signal standing'),
    'fechado-evidencia-externa': ('Fechado por evidência externa: um trabalho publicado decidiu este recorte. Nosso registro aponta a fonte.',
                                  'Closed by external evidence: a published study decided this slice. Our record points to the source.',
                                  'fechado por evidência externa', 'closed by external evidence'),
    'avaliacao-elegibilidade': ('Avaliação de elegibilidade: o caso foi lido contra as regras do programa, sem teste novo.',
                                'Eligibility assessment: the case was read against the programme rules, with no new test.',
                                'avaliação de elegibilidade', 'eligibility assessment'),
    'bancada': ('Na bancada: o caso passou da análise para a etapa experimental.',
                'At the bench: the case moved from analysis to the experimental stage.',
                'na bancada', 'at the bench'),
    'computacional-condicional': ('Computacional condicional: o teste roda sob uma condição declarada antes.',
                                  'Conditional computation: the test runs under a condition fixed in advance.',
                                  'computacional condicional', 'conditional computation'),
    'veredito-documental': ('Veredito documental: o registro público foi corrigido. Não é teste de bancada.',
                            'Documentary verdict: the public record was corrected. Not a bench test.',
                            'veredito documental', 'documentary verdict'),
    'insumo-externo': ('Falta um insumo externo: o caso espera um dado, registro ou material que não está em nossas mãos.',
                       'Missing an external input: the case waits on a datum, record or material we do not hold.',
                       'falta insumo externo', 'missing external input'),
    'fechado-elegibilidade': ('Fechado: insumo inexistente. Lido contra as regras do programa, o caso não tem material para testar.',
                              'Closed: input does not exist. Read against the programme rules, the case has no material to test.',
                              'fechado: insumo inexistente', 'closed: input does not exist'),
    'fechado-recorte': ('Fechado neste recorte: a interpretação concorrente segue de pé, mas não muda o que já se sabe.',
                        'Closed in this slice: the competing reading stands, but it does not change what is known.',
                        'fechado neste recorte', 'closed in this slice'),
    'fechado-reabre-documento': ('Fechado, reabre com documento: falta uma fonte primária para decidir.',
                                 'Closed, reopens with a document: a primary source is missing to decide.',
                                 'fechado, reabre com documento', 'closed, reopens with a document'),
    'fechado-limite-desenho': ('Fechado por limite de desenho: o desenho não separa as leituras possíveis.',
                               'Closed by design limit: the design does not separate the possible readings.',
                               'fechado por limite de desenho', 'closed by design limit'),
    'sem-leitura': ('Sem leitura nossa: o caso está fora do recorte da nossa passagem documental, e a página existe para dar endereço público e data.',
                    'No reading of ours: the case sits outside our documentary pass, and the page exists to give it a public address and a date.',
                    'sem leitura nossa', 'no reading of ours'),
    'nulo-informativo': ('Nulo informativo: o teste computacional não sustentou a rota avaliada.',
                          'Informative null: the computational test did not support the route evaluated.',
                          'nulo informativo', 'informative null'),
    'fechado-teste-proprio': ('Fechado pelo nosso teste: o teste computacional decidiu o recorte.',
                              'Closed by our own test: the computational test decided the slice.',
                              'fechado pelo nosso teste', 'closed by our own test'),
    'computacional-fila': ('Computacional na fila: o teste está desenhado e espera execução.',
                           'Computation queued: the test is designed and waits to run.',
                           'computacional na fila', 'computation queued'),
    'computacional-bloqueada': ('Computacional travada por insumo: o teste não roda sem o dado que falta.',
                                'Computation blocked by an input: the test cannot run without the missing datum.',
                                'computacional travada por insumo', 'computation blocked by input'),
}
DEFAULT = ('Sem veredito científico ainda.', 'No scientific verdict yet.', 'em aberto', 'open')

def esc(s): return html.escape(str(s), quote=True)

def enrich(page: pathlib.Path, caso: dict, row: dict) -> bool:
    s = page.read_text(encoding='utf-8')
    first = MARK not in s
    cid = caso['id']
    verdict = (row.get('veredito') or '').strip()
    vpt, ven, short_pt, short_en = VERDICT.get(verdict) or STATE.get(caso['destino'], DEFAULT)
    title_pt = caso.get('titulo_pt') or caso.get('titulo') or f'Conjecture {cid}'
    title_en = caso.get('titulo_en') or title_pt
    evidence = (caso.get('evidencia') or '').strip()
    ev_url = evidence if evidence.startswith('http') else (REPO + evidence if evidence else '')
    page_url = f'{BASE}casos/{cid}.html'
    cat = caso.get('catalogo') or f'https://conjectures.claude.com/genome-gazing/{cid}'

    new_title = f'Claude Conjecture #{cid}: {title_pt} · Observatório das Conjecturas'
    tail = '' if title_pt.rstrip().endswith(('?', '!', '.')) else '.'
    desc = f'{vpt} Conjectura #{cid}: {title_pt}{tail}'[:158]
    ld = {'@context': 'https://schema.org', '@type': 'Article',
          'headline': f'Claude Conjecture #{cid}: {title_pt}',
          'alternativeHeadline': title_en,
          'identifier': f'Claude Conjecture {cid}',
          'about': {'@type': 'CreativeWork', 'name': f'Claude Conjecture #{cid}', 'sameAs': cat},
          'url': page_url, 'mainEntityOfPage': page_url,
          'inLanguage': ['pt-BR', 'en'],
          'isPartOf': {'@type': 'WebSite', 'name': 'Observatório das Conjecturas', 'url': BASE},
          'author': {'@type': 'Person', 'name': 'Vinicius Buri Lux',
                     'url': 'https://viniburilux.github.io/viniburi/'},
          'dateModified': caso.get('_atualizado', '2026-12-31')}
    if ev_url:
        ld['citation'] = ev_url
    head_block = (f'\n{MARK}\n<link rel="canonical" href="{esc(page_url)}">\n'
                  f'<meta property="og:type" content="article">\n'
                  f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    # title + description
    s, n = re.subn(r'<title>[^<]*</title>', lambda m: f'<title>{esc(new_title)}</title>', s, count=1)
    assert n == 1, page
    s, n = re.subn(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{esc(desc)}">', s, count=1)
    assert n == 1, page
    if first:
        s = s.replace('</title>', '</title>' + head_block, 1)
    # visible: conjecture id above the title, verdict with source above the chips
    eyebrow = (f'<p class="eyebrow"><span lang="pt">Conjectura Claude #{cid}</span>'
               f'<span lang="en">Claude Conjecture #{cid}</span></p>')
    if first:
        s, n = re.subn(r'(<header><div class="wrap"><div class="num">\d+</div>\s*)', lambda m: m.group(1) + eyebrow + '\n', s, count=1)
        assert n == 1, page
    src = f' <a href="{esc(ev_url)}"><span lang="pt">ver a fonte</span><span lang="en">see the source</span></a>' if ev_url else ''
    box = (f'<p class="verdict"><b><span lang="pt">{esc(vpt)}</span><span lang="en">{esc(ven)}</span></b>{src}</p>')
    if first:
        s, n = re.subn(r'(<p class="lead">.*?</p>\s*)', lambda m: m.group(1) + box + '\n', s, count=1, flags=re.S)
        assert n == 1, page
    else:
        s, n = re.subn(r'<p class="verdict">.*?</p>', lambda m: box, s, count=1, flags=re.S)
        assert n == 1, page
    css = ('.eyebrow{color:var(--cyan);text-transform:uppercase;letter-spacing:.14em;font-size:12px;'
           'font-weight:800;margin:0 0 4px}.verdict{border-left:3px solid var(--gold);background:#111d28;'
           'padding:11px 15px;border-radius:0 10px 10px 0;margin:18px 0 0;font-size:15px;color:#d8e6ed;'
           'max-width:760px}.verdict a{font-weight:700}\n')
    if first:
        s = s.replace('</style>', css + '</style>', 1)
    page.write_text(s, encoding='utf-8')
    return first

MONTHS = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']

def human(stamp: str) -> str:
    try:
        y, m, d = (int(x) for x in str(stamp).split('-'))
        return f'{d} de {MONTHS[m-1]} de {y}'
    except Exception:
        return str(stamp)

def human_en(stamp: str) -> str:
    import datetime
    d = datetime.date.fromisoformat(stamp[:10])
    return f'{d.day} {d.strftime("%B")} {d.year}'

def hub(casos, rows, out: pathlib.Path, stamp: str, n_pages: int = 0):
    items = []
    for c in casos:
        cid = c['id']; row = rows.get(str(cid), {})
        v = (row.get('veredito') or '').strip()
        vpt, ven, spt, sen = STATE.get(c['destino']) or VERDICT.get(v) or DEFAULT
        ev = (c.get('evidencia') or '').strip()
        ev_url = ev if ev.startswith('http') else (REPO + ev if ev else '')
        url = c.get('url') or f'../casos/{cid}.html'
        vs = (VERDICT.get(v) or ('', '', '', ''))[2] if (v and not STATE.get(c['destino'])) else ''
        items.append((cid, c.get('titulo_pt') or c.get('titulo'), c.get('titulo_en') or '', spt, sen, ev_url, url, vs))
    def source_cell(ev):
        return f'<a href="{esc(ev)}">fonte</a>' if ev else '—'
    tr = '\n'.join(
        f'<tr><td><a href="{esc(url)}">#{cid}</a></td><td><a href="{esc(url)}">{esc(pt)}</a></td>'
        f'<td><span class="b">{esc(spt)}</span><span class="e">{esc(sen)}</span>'
        + (f'<span class="e">veredito: {esc(vs)}</span>' if vs else '') +
        f'</td><td>{source_cell(ev)}</td></tr>'
        for cid, pt, en, spt, sen, ev, url, vs in items)
    ld = {'@context': 'https://schema.org', '@type': 'ItemList',
          'name': 'Vereditos por conjectura / Verdicts by conjecture',
          'numberOfItems': len(items),
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                               'url': (url if url.startswith('http') else BASE + url.replace('../','')),
                               'name': f'Claude Conjecture #{cid}: {pt}'}
                              for i, (cid, pt, en, spt, sen, ev, url, vs) in enumerate(items)]}
    page = f'''<!doctype html><html lang="pt-BR" data-l="pt"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vereditos por conjectura · Observatório das Conjecturas</title>
<meta name="description" content="Os casos públicos do Observatório com veredito, um por conjectura: número, título, veredito e fonte. Conjecturas Claude, com o que já foi testado e o que segue em aberto.">
<link rel="canonical" href="{BASE}resultados/">
<meta property="og:type" content="website">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{--bg:#0b1118;--panel:#111d28;--ink:#e9f1f7;--muted:#9eb0bd;--cyan:#70d6e8;--gold:#e4bd72;--line:#294252;--green:#8dd6a6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
a{{color:var(--cyan);text-decoration:none}}a:hover{{color:#fff}}html[data-l=pt] [lang=en],html[data-l=en] [lang=pt]{{display:none!important}}
.wrap{{max-width:1000px;margin:auto;padding:0 22px}}header{{padding:48px 0 24px;border-bottom:1px solid var(--line)}}
.eyebrow{{color:var(--cyan);text-transform:uppercase;letter-spacing:.14em;font-size:12px;font-weight:800;margin:0 0 8px}}
h1{{font-size:clamp(28px,5vw,42px);line-height:1.14;margin:8px 0}}.lead{{color:#d8e6ed;max-width:760px}}
table{{width:100%;border-collapse:collapse;margin:26px 0 40px;font-size:15px}}th,td{{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.1em}}td .b{{display:block;font-weight:700;color:var(--gold);font-size:13px}}
td .e{{display:block;color:var(--muted);font-size:12px}}tr:hover td{{background:#0f1b26}}
footer{{padding:24px 0 48px;color:var(--muted);font-size:13px}}
@media(max-width:640px){{table{{font-size:14px}}th:nth-child(4),td:nth-child(4){{display:none}}}}
</style></head><body>
<header><div class="wrap">
<p class="eyebrow"><span lang="pt">Observatório das Conjecturas</span><span lang="en">Conjectures Observatory</span></p>
<h1><span lang="pt">Vereditos por conjectura</span><span lang="en">Verdicts by conjecture</span></h1>
<p class="lead"><span lang="pt">Cada conjectura do catálogo que tem página pública aparece aqui com o estado mais completo: o número, a pergunta, o veredito quando existe e a fonte para conferir. Sem veredito não é nulo, e nulo não é refutação.</span>
<span lang="en">Every catalogue conjecture with a public page appears here with its most complete state: the number, the question, the verdict when there is one, and the source to check. No verdict is not a null, and a null is not a refutation.</span></p>
<p class="lead" style="font-size:14px;color:var(--muted)"><span lang="pt">Fotografia de {human(stamp)}: {len(items)} conjecturas com estado registrado, sendo {n_pages} com página de caso e {len(items) - n_pages} só com veredito na tabela. O catálogo inteiro está na <a href="../tabela-270.md">tabela dos 270</a>.</span>
<span lang="en">Snapshot of {human_en(stamp)}: {len(items)} conjectures with a recorded state, {n_pages} with a case page and {len(items) - n_pages} with a verdict in the table only. The full catalogue is in the <a href="../tabela-270.md">table of all 270</a>.</span></p>
<p class="lead" style="font-size:14px;color:var(--muted)"><span lang="pt">Escopo honesto: os {len(items) - n_pages} casos que aparecem aqui só com veredito na tabela não têm nota pública nesta fotografia. Motivos: 46, 275, 293 e 308 têm veredito documental cuja base não é pública; 2, 8, 30, 121, 125, 136, 156 e 286 são falta de insumo externo, com a afirmação negativa ainda em revisão; 1 espera a segunda passada da checagem documental; 224 está fechada; 164 não tem leitura. Regra: sem base pública linkável, a nota não sai (<a href="recibo-historico.html">o que é um recibo histórico</a>).</span>
<span lang="en">Honest scope: the {len(items) - n_pages} cases that appear here with a table verdict only have no public note in this snapshot. Reasons: 46, 275, 293 and 308 carry a documentary verdict whose basis is not public; 2, 8, 30, 121, 125, 136, 156 and 286 are missing an external input, with the negative claim still under review; 1 waits on the second pass of the documentary check; 224 is closed; 164 has no reading. Rule: without a linkable public basis, the note does not ship.</span></p>
</div></header>
<main class="wrap">
<table><thead><tr><th>#</th><th><span lang="pt">Conjectura</span><span lang="en">Conjecture</span></th><th><span lang="pt">Estado</span><span lang="en">State</span></th><th><span lang="pt">Fonte</span><span lang="en">Source</span></th></tr></thead>
<tbody>
{tr}
</tbody></table>
</main>
<footer><div class="wrap"><a href="../">← <span lang="pt">Observatório</span><span lang="en">Observatory</span></a></div></footer>
<script>if(new URLSearchParams(location.search).get('lang')==='en'){{document.documentElement.dataset.l='en';document.documentElement.lang='en';}}</script>
</body></html>'''
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(page, encoding='utf-8')

def main(root: pathlib.Path) -> int:
    casos_doc = json.loads((root / 'casos.json').read_text(encoding='utf-8'))
    rows = {r['id']: r for r in csv.DictReader((root / 'tabela-270.csv').open(encoding='utf-8'))}
    stamp = casos_doc.get('atualizado') or '2026-12-28'
    casos = casos_doc['casos']
    changed = 0
    for c in casos:
        c['_atualizado'] = stamp
        p = root / 'casos' / f"{c['id']}.html"
        if not p.is_file():
            raise SystemExit(f'missing case page: {p}')
        changed += enrich(p, c, rows.get(str(c['id']), {}))
    hub(casos, rows, root / 'resultados', stamp, n_pages=len(casos))
    urls = ['', 'institucional/', 'resultados/'] + [f"casos/{c['id']}.html" for c in casos]
    (root / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(f'<url><loc>{BASE}{u}</loc><lastmod>{stamp}</lastmod></url>' for u in urls)
        + '\n</urlset>\n', encoding='utf-8')
    (root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n', encoding='utf-8')
    print(f'pages enriched: {changed} (already done: {len(casos) - changed}); hub: {len(casos)} rows; sitemap: {len(urls)} urls')
    return 0

if __name__ == '__main__':
    sys.exit(main(pathlib.Path(sys.argv[1])))
