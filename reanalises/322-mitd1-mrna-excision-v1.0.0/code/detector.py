#!/usr/bin/env python3
"""Detector de delecoes internas (scars) em alinhamento a transcriptoma.
Definicoes congeladas em PRE-REGISTRO-recount-subamostra.md."""
import json, re

CIGAR_RE = re.compile(r'(\d+)([MIDNSHP=X])')

def parse_cigar(cigar, ref_start0):
    """Retorna (ref_end0, q_start, q_end, aligned_q, delecoes[(start,end,anchor_esq,anchor_dir)])."""
    ref = ref_start0; q = 0; aligned = 0; dels = []
    ops = [(int(n), op) for n, op in CIGAR_RE.findall(cigar)]
    total_aligned = sum(n for n, op in ops if op in 'M=X')
    seen_aligned = 0; q_start = None; q_end = None
    for n, op in ops:
        if op in 'M=X':
            if q_start is None: q_start = q
            q += n; ref += n; aligned += n; seen_aligned += n; q_end = q
        elif op == 'I':
            q += n
        elif op == 'D':
            dels.append((ref, ref + n, seen_aligned, total_aligned - seen_aligned))
            ref += n
        elif op == 'N':
            ref += n
        elif op == 'S':
            q += n
        elif op in 'HP':
            pass
    return ref, q_start, q_end, aligned, dels

def motif_at(seq, a, b):
    return a >= 1 and b < len(seq) and seq[a-1] in 'GT' and seq[a] in 'AC' \
        and seq[b-1] in 'GT' and seq[b] in 'AC'

def motif_ok(seq, start, end):
    return any(motif_at(seq, start + sh, end + sh) for sh in range(-2, 3))

COMP = str.maketrans('ACGTNacgtn', 'TGCANtgcan')
def rc(s):
    return s.translate(COMP)[::-1].upper()

def refine_junction(seq, s, e, read_sense):
    """Emenda 1: procura sitio-motivo perto do reportado cuja sequencia de
    juncao (30+30) casa com o read com <=2 mismatches. Retorna (s',e') ou None."""
    def best_mism(junc):
        return min((sum(1 for a, b in zip(junc, read_sense[i:i+60]) if a != b)
                    for i in range(0, len(read_sense) - 59)), default=99)
    reported_mism = best_mism(seq[s-30:s] + seq[e:e+30]) if s >= 30 and e + 30 <= len(seq) else 99
    best = None
    for sp in range(s - 2, s + 3):
        if sp < 30:
            continue
        left = seq[sp-30:sp]
        for ep in range(e - 2, e + 3):
            if ep + 30 > len(seq) or not motif_at(seq, sp, ep):
                continue
            junc = left + seq[ep:ep+30]
            mism = best_mism(junc)
            if mism <= 2 and mism <= max(1, reported_mism) and (best is None or mism < best[0]):
                best = (mism, sp, ep)
    return (best[1], best[2]) if best else None

def near_exon_boundary(bounds, pos, tol=5):
    import bisect
    if not bounds:
        return False
    i = bisect.bisect_left(bounds, pos)
    return any(abs(bounds[j] - pos) <= tol for j in (i - 1, i) if 0 <= j < len(bounds))

def candidates_from_sam(lines, refseqs, meta, exon_bounds=None):
    """lines: iteravel de linhas SAM. Retorna dict com contagens por gene,
    sitios motivo/controle (set), reads com candidato, total mapeado."""
    gene_reads = {}
    sites_motif = set(); sites_control = set()
    reads_motif = 0; reads_control = 0; mapped = 0; total = 0
    for line in lines:
        if line.startswith('@'):
            continue
        total += 1
        f = line.rstrip('\n').split('\t')
        if len(f) < 11:
            continue
        flag = int(f[1]); rname = f[2]; mapq = int(f[4])
        if flag & 0x4 or flag & 0x100 or flag & 0x800 or rname == '*':
            continue
        if mapq < 30:
            continue
        mapped += 1
        gene = meta.get(rname, {}).get('gene', rname)
        gene_reads[gene] = gene_reads.get(gene, 0) + 1
        seq = refseqs.get(rname)
        if seq is None:
            continue
        ref_start = int(f[3]) - 1
        ref_end, q_start, q_end, aligned, dels = parse_cigar(f[5], ref_start)
        cands = [(s, e) for s, e, al, ar in dels
                 if 10 <= e - s <= 1000 and al >= 25 and ar >= 25]
        sa = None
        for tag in f[11:]:
            if tag.startswith('SA:Z:'):
                sa = tag[5:].rstrip(';').split(';')[0].split(',')
                break
        if sa and len(sa) >= 4 and sa[0] == rname:
            sa_strand = sa[2]
            prim_strand = '-' if flag & 0x10 else '+'
            if sa_strand == prim_strand and aligned >= 25:
                s_ref_start = int(sa[1]) - 1
                s_ref_end, s_q_start, s_q_end, s_aligned, _ = parse_cigar(sa[3], s_ref_start)
                if s_aligned >= 25 and None not in (q_start, s_q_start):
                    segs = sorted([(ref_start, ref_end, q_start, q_end),
                                   (s_ref_start, s_ref_end, s_q_start, s_q_end)])
                    gap_start, gap_end = segs[0][1], segs[1][0]
                    q_ok = (segs[0][3] <= segs[1][2] + 2) if prim_strand == '+' \
                        else (segs[0][2] + 2 >= segs[1][3])
                    if q_ok and 10 <= gap_end - gap_start <= 1000:
                        cands.append((gap_start, gap_end))
        hit_motif = hit_control = False
        read_sense = rc(f[9]) if flag & 0x10 else f[9].upper()
        bounds = (exon_bounds or {}).get(rname)
        cands = [(s, e) for s, e in cands
                 if not near_exon_boundary(bounds, s) and not near_exon_boundary(bounds, e)]
        for s, e in cands:
            refined = refine_junction(seq, s, e, read_sense)
            if refined:
                sites_motif.add((gene, rname, refined[0], refined[1])); hit_motif = True
            elif motif_ok(seq, s, e):
                sites_motif.add((gene, rname, s, e)); hit_motif = True
            else:
                sites_control.add((gene, rname, s, e)); hit_control = True
        reads_motif += hit_motif; reads_control += hit_control
    return dict(gene_reads=gene_reads, sites_motif=sites_motif,
                sites_control=sites_control, reads_motif=reads_motif,
                reads_control=reads_control, mapped=mapped, total=total)

def load_ref(fa_path, meta_path):
    refseqs = {}; name = None; buf = []
    for line in open(fa_path):
        if line.startswith('>'):
            if name: refseqs[name] = ''.join(buf).upper()
            name = line[1:].split()[0]; buf = []
        else:
            buf.append(line.strip())
    if name: refseqs[name] = ''.join(buf).upper()
    meta = json.load(open(meta_path))
    return refseqs, meta
