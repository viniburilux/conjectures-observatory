#!/usr/bin/env python3
"""Map the v2 state table to public state labels. Dry by default."""
import csv, json, pathlib, sys

# label -> (pt chip, en chip, pt verdict sentence, en verdict sentence, definition)
LABELS = {
 'fechado-evidencia-externa': ('fechado por evidência externa','closed by external evidence',
   'Fechado por evidência externa: um trabalho publicado testou este recorte. O registro aponta quem testou e onde.',
   'Closed by external evidence: a published study tested this slice. The record points to who tested it and where.',
   'caminho=fechado e o próximo passo diz teste externo publicado'),
 'fechado-elegibilidade': ('fechado: insumo inexistente','closed: missing input',
   'Fechado na avaliação de elegibilidade: o número que a conjectura pede não existe em dado público hoje.',
   'Closed at eligibility review: the number the conjecture asks for does not exist in public data today.',
   'caminho=fechado e o próximo passo diz avaliação de elegibilidade'),
 'fechado-recorte': ('fechado neste recorte','closed in this slice',
   'Fechado neste recorte: a fonte já mediu ou uma interpretação concorrente foi publicada.',
   'Closed in this slice: the source already measured it or a competing interpretation was published.',
   'caminho=fechado e o próximo passo diz recorte 28/12'),
 'fechado-reabre-documento': ('fechado, reabre com documento','closed, reopens with a document',
   'Fechado: reabre com o manifesto de expedição que liga frasco, filtro e alíquotas.',
   'Closed: reopens with the expedition manifest linking jar, filter and aliquots.',
   'caminho=fechado e o próximo passo pede manifesto'),
 'fechado-limite-desenho': ('fechado por limite de desenho','closed on design limits',
   'Fechado por limite de desenho: sem substituto público para a amostra que faltou.',
   'Closed on design limits: no public substitute for the missing sample.',
   'caminho=fechado e o próximo passo nomeia limite de desenho'),
 'bancada': ('na bancada','at the bench',
   'Na bancada: só o ensaio nomeado decide. Análise computacional não substitui a medida.',
   'At the bench: only the named assay decides. Computation does not replace the measurement.',
   'caminho=experimental/parceiro'),
 'computacional-fila': ('computacional na fila','computation queued',
   'Computacional permitida: a análise roda em dado público, com critério declarado antes.',
   'Computation allowed: the analysis runs on public data, with criteria fixed in advance.',
   'caminho=computacional e execução permitida'),
 'computacional-bloqueada': ('computacional travada por insumo','computation blocked on input',
   'Computacional travada: falta o insumo que a análise exige; não é nulo nem refutação.',
   'Computation blocked: the input the analysis needs is missing; not a null and not a refutation.',
   'caminho=computacional sem execução permitida'),
 'fechado-teste-proprio': ('fechado pelo nosso teste','closed by our own test',
   'Fechado pelo nosso teste: o held-out não sustentou a exigência geral. O T24 segue não reproduzido, não refutado.',
   'Closed by our own test: the held-out did not support the general requirement. T24 remains unreproduced, not refuted.',
   'caminho=fechado com resultado do nosso próprio teste'),
 'insumo-externo': ('falta insumo externo','missing external input',
   'Sem veredito científico ainda. Falta uma peça externa: documento, depósito ou espécime rastreável.',
   'No scientific verdict yet. A missing external piece: document, deposit or traceable specimen.',
   'caminho=insumo externo'),
 'documental': ('documental','documentary',
   'Trabalho documental: lê o registro público, não testa a conjectura.',
   'Documentary work: reads the public record, does not test the conjecture.',
   'caminho=documental'),
}

def label(r):
    cam = r['caminho'].strip(); prox = r['proximo_passo'].strip().lower()
    if cam == 'fechado':
        if prox.startswith('fechado por evidência externa') or prox.startswith('testado externamente') or prox.startswith('fechado: fenômeno e mecanismo'):
            return 'fechado-evidencia-externa'
        if prox.startswith('avaliação de elegibilidade'):
            return 'fechado-elegibilidade'
        if prox.startswith('fechado: preprint') or prox.startswith('recorte 28/12'):
            return 'fechado-recorte'
        if prox.startswith('reabre com manifesto'):
            return 'fechado-reabre-documento'
        if prox.startswith('limite de desenho'):
            return 'fechado-limite-desenho'
        if prox.startswith('escr') or prox.startswith('heldout'):
            return 'fechado-teste-proprio'
        return None
    if cam == 'experimental/parceiro': return 'bancada'
    if cam == 'computacional': return 'computacional-fila' if r['execucao'].strip() == 'permitida' else 'computacional-bloqueada'
    if cam == 'insumo externo': return 'insumo-externo'
    if cam == 'documental': return 'documental'
    return None

def main(root, table, apply=False):
    with open(table, encoding='utf-8') as f:
        rows = {r['caso'].strip(): r for r in csv.DictReader(f, delimiter='\t')}
    casos = json.load(open(pathlib.Path(root) / 'casos.json'))['casos']
    out, unmapped = [], []
    for c in casos:
        r = rows.get(str(c['id']))
        lab = label(r) if r else None
        if not lab:
            unmapped.append((c['id'], (r or {}).get('caminho'), (r or {}).get('proximo_passo', '')[:60]))
            continue
        out.append({'id': c['id'], 'de': c['destino'], 'para': lab, 'prox': r['proximo_passo'][:70]})
    print(f'cases {len(casos)} | mapped {len(out)} | unmapped {len(unmapped)}')
    for u in unmapped: print('  UNMAPPED', u)
    from collections import Counter
    print('distribution:', Counter(o['para'] for o in out).most_common())
    print('--- per case')
    for o in out: print(f"  #{o['id']:<4} {o['de']:<28} -> {o['para']:<28} | {o['prox']}")
    if apply:
        json.dump(out, open(pathlib.Path(root) / 'estados-mapeados.json', 'w'), ensure_ascii=False, indent=1)
        print('written estados-mapeados.json')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], '--apply' in sys.argv)
