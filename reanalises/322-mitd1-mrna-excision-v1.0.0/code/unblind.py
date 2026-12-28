#!/usr/bin/env python3
"""Aplica o mapa cego DEPOIS da contagem congelada, monta painel top-2000,
calcula taxas e criterios do pre-registro. Uso: python3 unblind.py <tmp_ref>"""
import collections, json, math, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
TMP = sys.argv[1] if len(sys.argv) > 1 else '/tmp/c322'
cont = json.load(open(os.path.join(BASE, 'results', 'contagem-cega.json')))
mapa = json.load(open(os.path.join(BASE, 'results', 'mapa-cego.json')))
meta = json.load(open(os.path.join(TMP, 'ref_meta.json')))
symbol = {v['gene']: v['symbol'] for v in meta.values()}
COND = {'SRR12504980': 'MITD1si1', 'SRR12504979': 'MITD1si2', 'SRR12504978': 'MITD1si3',
        'SRR12504981': 'NC', 'SRR12504982': 'BLANK'}

# painel: top 2000 genes por media de reads primarios nos 5 runs cegos
mean = collections.Counter()
for run in cont['runs_cegos'].values():
    for g, n in run['gene_reads'].items():
        mean[g] += n / len(cont['runs_cegos'])
panel = {g for g, _ in mean.most_common(2000)}
mitd1_gene = [g for g, s in symbol.items() if s == 'MITD1'][0]

rows = {}
for label, run in cont['runs_cegos'].items():
    cond = COND[mapa[label]]
    panel_reads = sum(n for g, n in run['gene_reads'].items() if g in panel)
    sm = [s for s in run['sites_motivo'] if s[0] in panel]
    sc = [s for s in run['sites_controle'] if s[0] in panel]
    rows[cond] = dict(
        run=mapa[label], label_cego=label, reads_stream=run['reads_stream'],
        mapped=run['mapped_mapq30'], panel_reads=panel_reads,
        panel_frac_mapped=panel_reads / run['mapped_mapq30'],
        sites_motivo_painel=len(sm), sites_controle_painel=len(sc),
        taxa_motivo_por_Mpainel=len(sm) / panel_reads * 1e6,
        taxa_controle_por_Mpainel=len(sc) / panel_reads * 1e6,
        mitd1_reads=run['gene_reads'].get(mitd1_gene, 0),
        mitd1_frac_mapped=run['gene_reads'].get(mitd1_gene, 0) / run['mapped_mapq30'])

si = [rows[c] for c in ('MITD1si1', 'MITD1si2', 'MITD1si3')]
def mean_taxa(rs, k): return sum(r[k] for r in rs) / len(rs)
crit = dict(
    razao_motivo_si_NC=mean_taxa(si, 'taxa_motivo_por_Mpainel') / rows['NC']['taxa_motivo_por_Mpainel'],
    razao_motivo_si_BLANK=mean_taxa(si, 'taxa_motivo_por_Mpainel') / rows['BLANK']['taxa_motivo_por_Mpainel'],
    razao_controle_si_NC=mean_taxa(si, 'taxa_controle_por_Mpainel') / rows['NC']['taxa_controle_por_Mpainel'],
    razao_controle_si_BLANK=mean_taxa(si, 'taxa_controle_por_Mpainel') / rows['BLANK']['taxa_controle_por_Mpainel'],
    mitd1_si_sobre_NC=mean_taxa(si, 'mitd1_frac_mapped') / rows['NC']['mitd1_frac_mapped'],
    mitd1_si_sobre_BLANK=mean_taxa(si, 'mitd1_frac_mapped') / rows['BLANK']['mitd1_frac_mapped'],
)
crit['criterio_motivo'] = crit['razao_motivo_si_NC'] <= 0.25 and crit['razao_motivo_si_BLANK'] <= 0.40
crit['criterio_controle'] = all(0.5 <= crit[k] <= 2.0 for k in
                                ('razao_controle_si_NC', 'razao_controle_si_BLANK'))
crit['nc_sitios_motivo'] = rows['NC']['sites_motivo_painel']
crit['subdimensionado'] = crit['nc_sitios_motivo'] < 20
out = dict(painel_genes=len(panel), mitd1_gene=mitd1_gene, por_condicao=rows, criterios=crit)
json.dump(out, open(os.path.join(BASE, 'results', 'resultado.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
