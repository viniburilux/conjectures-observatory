import json,re,html,pathlib,sys
root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path.home()/"workspace/conjectures-observatory/public"
md=(root/"casos-vivos.md").read_text()
dados=json.loads((root/"dados.json").read_text())
feat={c['id']:c for c in dados['casos']}
trad={t['id']:t for t in json.loads((root/'traducoes-casos.json').read_text())} if (root/'traducoes-casos.json').exists() else {}
blocks=re.split(r'\n## ',md)[1:]
cases=[]
for b in blocks:
    m=re.match(r'(\d+)\.\s*(.+)\n',b)
    if not m: continue
    cid=int(m.group(1)); titulo=m.group(2).strip()
    def field(pat):
        mm=re.search(pat,b); return mm.group(1).strip() if mm else ''
    destino=field(r'Destino: ([^.]+)\.')
    estado=field(r'Estado: ([^.]+)\.')
    rodado=field(r'Experimento computacional rodado: ([^.]+)\.')
    canais=field(r'Canais abordados: (\d+)')
    prox=field(r'Próximo passo: (.+)')
    cap=field(r'Capacidade necessária: (.+?)(?:\. Saída:|\n|$)')
    saida=field(r'Saída: ([^.]+)\.')
    ev=re.search(r'Evidência pública: \[([^\]]+)\]\(([^)]+)\)',b)
    cat=field(r'Catálogo: (\S+)')
    f=feat.get(cid,{})
    t=trad.get(cid,{})
    cases.append(dict(id=cid,titulo=titulo,titulo_pt=t.get('titulo_pt',f.get('titulo_pt',titulo)),titulo_en=t.get('titulo_en',f.get('titulo_en',titulo)),
      gancho_pt=t.get('gancho_pt',f.get('resumo_pt','')),gancho_en=t.get('gancho_en',f.get('resumo_en','')),
      sabemos_pt=t.get('sabemos_pt',''),sabemos_en=t.get('sabemos_en',''),
      ilusao_pt=t.get('ilusao_pt',''),ilusao_en=t.get('ilusao_en',''),
      proximo_pt=t.get('proximo_pt',''),proximo_en=t.get('proximo_en',''),
      quem_pt=t.get('quem_pt',''),quem_en=t.get('quem_en',''),
      resumo_pt=f.get('resumo_pt',''),resumo_en=f.get('resumo_en',''),destino=destino,estado=estado,
      computacao=rodado,canais=int(canais or 0),proximo=t.get('proximo_pt',prox),capacidade=t.get('quem_pt',cap),saida=saida,
      evidencia=(ev.group(2) if ev else ''),evidencia_label=(ev.group(1) if ev else ''),
      catalogo=cat,pagina=f"casos/{cid}.html"))
print(len(cases),[c['id'] for c in cases])
(root/"casos.json").write_text(json.dumps({"atualizado":dados.get("atualizado"),"fonte":"casos-vivos.md + dados.json","casos":cases},ensure_ascii=False,indent=1))
DEST={'em-investigacao':('investigando agora','investigating now'),'bloqueio-externo':('travado num dado que falta','stuck on a missing piece'),
'proxima-etapa-experimental':('pronto para bancada','ready for the bench'),'nulo-informativo':('a ilusão caiu','the illusion fell'),
'sustentado':('sinal de pé','signal standing'),
'insumo-externo':('falta insumo externo','missing external input'),
'fechado-evidencia-externa':('fechado por evidência externa','closed by external evidence'),
'fechado-elegibilidade':('fechado: insumo inexistente','closed: missing input'),
'fechado-recorte':('fechado neste recorte','closed in this slice'),
'fechado-reabre-documento':('fechado, reabre com documento','closed, reopens with a document'),
'fechado-limite-desenho':('fechado por limite de desenho','closed on design limits'),
'fechado-teste-proprio':('fechado pelo nosso teste','closed by our own test'),
'computacional-fila':('computacional na fila','computation queued'),
'computacional-bloqueada':('computacional travada por insumo','computation blocked on input'),
'documental':('documental','documentary'),
'nulo-informativo':('nulo informativo','informative null')}
def e(s): return html.escape(str(s))
for i,c in enumerate(cases):
    target=root/c['pagina']
    if target.exists() and 'bespoke' in target.read_text(encoding='utf-8',errors='ignore')[:200]:
        continue
    prev=cases[i-1] if i>0 else None; nxt=cases[i+1] if i+1<len(cases) else None
    dpt,den=DEST.get(c['destino'],(c['destino'],c['destino']))
    evlink='<p class="mut"><span lang="pt">Ainda sem evidência pública clicável nesta fotografia. O limite e o próximo passo acima são o registro público atual.</span><span lang="en">No clickable public evidence yet in this snapshot. The limit and next step above are the current public record.</span></p>'
    if c['evidencia']:
        href=c['evidencia'] if c['evidencia'].startswith('http') else 'https://github.com/viniburilux/conjectures-observatory/blob/main/'+c['evidencia']
        evlink=f'<a class="btn" href="{e(href)}"><span lang="pt">Evidência pública no repositório</span><span lang="en">Public evidence in the repository</span></a>' + ('<a class="btn gold" href="https://doi.org/10.5281/zenodo.25621465"><span lang="pt">Preprint com DOI</span><span lang="en">Preprint with DOI</span></a>' if c['id']==233 else '') + ('<a class="btn ghost" href="https://github.com/viniburilux/conjectures-observatory/blob/main/reanalises/273-coorte-idosa.md"><span lang="pt">Evidência da coorte idosa</span><span lang="en">Aged cohort evidence</span></a>' if c['id']==273 else '') + ('<a class="btn ghost" href="https://github.com/viniburilux/conjectures-observatory/blob/main/reanalises/296-pontas-cromossomos.md"><span lang="pt">Nota do resultado nulo</span><span lang="en">Null result note</span></a>' if c['id']==296 else '')
    resumo=c['gancho_pt'] or c['resumo_pt'] or c['proximo']
    page=f'''<!doctype html><html lang="pt-BR" data-l="pt"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Caso {c['id']} · Observatório das Conjecturas</title>
<meta name="description" content="{e(resumo[:160])}">
<style>
:root{{--bg:#0b1118;--panel:#111d28;--ink:#e9f1f7;--muted:#9eb0bd;--cyan:#70d6e8;--gold:#e4bd72;--line:#294252;--green:#8dd6a6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
a{{color:var(--cyan);text-decoration:none}}html[data-l=pt] [lang=en],html[data-l=en] [lang=pt]{{display:none!important}}
.wrap{{max-width:920px;margin:auto;padding:0 22px}}nav{{position:sticky;top:0;background:#0b1118ee;border-bottom:1px solid var(--line);backdrop-filter:blur(8px)}}
nav .wrap{{display:flex;gap:12px;align-items:center;padding-top:12px;padding-bottom:12px}}nav b{{margin-right:auto;font-size:14px}}
.sw button{{background:transparent;border:1px solid var(--line);color:var(--muted);border-radius:99px;padding:4px 11px;font:inherit;font-size:12px;font-weight:700;cursor:pointer}}
.sw button.on{{background:var(--cyan);color:#06222b}}
header{{padding:56px 0 34px;background:radial-gradient(circle at 85% 0,#193846 0,transparent 50%)}}
.num{{font-size:64px;font-weight:800;color:var(--gold);line-height:1}}
h1{{font-size:clamp(30px,6vw,48px);line-height:1.12;margin:14px 0}}
.lead{{font-size:19px;color:#d8e6ed;max-width:760px}}
.chips{{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}}
.chip{{padding:5px 12px;border:1px solid var(--line);border-radius:99px;font-size:13px;color:var(--muted)}}
.chip b{{color:var(--green)}}
.grid{{display:grid;gap:14px;padding:10px 0 44px}}
.box{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:22px}}
.box h2{{margin:0 0 8px;font-size:15px;text-transform:uppercase;letter-spacing:.12em;color:var(--gold)}}
.box p{{margin:0;color:#d8e6ed}}
.btn{{display:inline-block;padding:10px 18px;font-size:14px;line-height:1.3;border-radius:99px;background:var(--cyan);color:#06222b;font-weight:800;margin:6px 8px 0 0}}
.btn.ghost{{background:transparent;color:var(--cyan);border:1px solid var(--cyan)}}
.pager{{display:flex;justify-content:space-between;gap:12px;padding:0 0 54px;flex-wrap:wrap}}
@media(min-width:680px){{.grid{{grid-template-columns:1fr 1fr}}.box.wide{{grid-column:1/-1}}}}
</style></head><body>
<nav><div class="wrap"><b><a href="../index.html#casos">← <span lang="pt">Observatório das Conjecturas</span><span lang="en">Conjectures Observatory</span></a></b>
<div class="sw"><button id="bpt" class="on" onclick="setL('pt')">PT</button><button id="ben" onclick="setL('en')">EN</button></div></div></nav>
<header><div class="wrap"><div class="num">{c['id']}</div>
<h1><span lang="pt">{e(c['titulo_pt'])}</span><span lang="en">{e(c['titulo_en'])}</span></h1>
<p class="mut"><span lang="pt">Vini Buri · fotografia pública de 29 de dezembro de 2026</span><span lang="en">Vini Buri · public snapshot dated 29 December 2026</span></p>
<p class="lead"><span lang="pt">{e(resumo)}</span><span lang="en">{e(c['gancho_en'] or c['resumo_en'] or resumo)}</span></p>
<div class="chips"><span class="chip"><b><span lang="pt">{e(dpt)}</span><span lang="en">{e(den)}</span></b></span>
<span class="chip"><span lang="pt">{'já testamos no computador' if c['computacao']=='sim' else 'ainda sem teste no computador'}</span><span lang="en">{'already tested on the computer' if c['computacao']=='sim' else 'no computer test yet'}</span></span>
{('<span class="chip"><span lang="pt">'+str(c['canais'])+' laboratórios abordados</span><span lang="en">'+str(c['canais'])+' laboratories approached</span></span>') if c['canais'] else ''}</div>
</div></header>
<main class="wrap"><div class="grid">
<div class="box wide"><h2><span lang="pt">O que já sabemos</span><span lang="en">What we already know</span></h2>
<p><span lang="pt">{e(c['sabemos_pt'] or resumo)}</span><span lang="en">{e(c['sabemos_en'] or c['gancho_en'] or resumo)}</span></p></div>
<div class="box"><h2><span lang="pt">O que pode ser ilusão</span><span lang="en">What could be illusion</span></h2>
<p><span lang="pt">{e(c['ilusao_pt'])}</span><span lang="en">{e(c['ilusao_en'] or c['ilusao_pt'])}</span></p></div>
<div class="box"><h2><span lang="pt">Próximo passo</span><span lang="en">Next step</span></h2>
<p><span lang="pt">{e(c['proximo_pt'] or c['proximo'])}</span><span lang="en">{e(c['proximo_en'] or c['proximo_pt'] or c['proximo'])}</span></p></div>
<div class="box wide"><h2><span lang="pt">Quem pode destravar</span><span lang="en">Who can unlock it</span></h2>
<p><span lang="pt">{e(c['quem_pt'] or c['capacidade'])}</span><span lang="en">{e(c['quem_en'] or c['quem_pt'] or c['capacidade'])}</span></p>
<p>{evlink}<a class="btn ghost" href="{e(c['catalogo'])}"><span lang="pt">Hipótese original na Anthropic</span><span lang="en">Original hypothesis at Anthropic</span></a>
<a class="btn ghost" href="mailto:viniburilux@gmail.com?subject=Conjectures%20Observatory%3A%20case%20{c['id']}"><span lang="pt">Falar sobre este caso</span><span lang="en">Talk about this case</span></a></p></div>
</div>
<div class="pager">{f'<a href="{prev["id"]}.html">← <span lang="pt">Caso</span><span lang="en">Case</span> {prev["id"]}</a>' if prev else '<span></span>'}{f'<a href="{nxt["id"]}.html"><span lang="pt">Caso</span><span lang="en">Case</span> {nxt["id"]} →</a>' if nxt else ''}</div>
</main>
<script>function setL(l){{document.documentElement.dataset.l=l;document.querySelectorAll('.pager a').forEach(function(a){{a.href=a.pathname.split('/').pop()+(l==='en'?'?lang=en':'');}});document.documentElement.lang=l==='pt'?'pt-BR':'en';document.getElementById('bpt').classList.toggle('on',l==='pt');document.getElementById('ben').classList.toggle('on',l==='en');}}
if(new URLSearchParams(location.search).get('lang')==='en')setL('en');</script>
</body></html>'''
    (root/"casos"/f"{c['id']}.html").write_text(page)
print("pages",len(cases))
