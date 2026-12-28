#!/usr/bin/env python3
"""322 PRJNA526245 (HCT116 siVPS4A/B/AB, Ion Torrent single-end).
Detector v1 congelado; saida listas de sitios. Pre-registro transferencia 2026-12-27.
Uso: python3 contar_vps4.py [diretorio_scratch_com_referencia]
Sem argumento, usa scratch-322/ ao lado deste arquivo (ver preparar_referencia.py)."""
import json, os, subprocess, sys, zlib
PACKAGE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(PACKAGE, 'congelado-2026-12-24')
sys.path.insert(0, BASE)
from detector import load_ref, candidates_from_sam
TMP = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(PACKAGE, 'scratch-322')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vps4-contagem.json')
N = 1_000_000
RUNS = {  # condicao: [(acc, sample_title)] metadados ENA 2026-12-27
 'siCTRL': [('SRR8700969','1_siCTRL#1'),('SRR8700978','2_siCTRL#1')],
 'siVPS4AB': [('SRR8700975','1_siVPS4AB#1'),('SRR8700984','2_siVPS4AB#1')],
}
DIRS={'SRR8700969': '009', 'SRR8700978': '008', 'SRR8700987': '007', 'SRR8700996': '006', 'SRR8700975': '005', 'SRR8700984': '004', 'SRR8700993': '003', 'SRR8701004': '004', 'SRR8700968': '008', 'SRR8700977': '007', 'SRR8700971': '001', 'SRR8700989': '009', 'SRR8700973': '003', 'SRR8700991': '001'}
def url(acc):
    return f'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR870/{DIRS[acc]}/{acc}/{acc}.fastq.gz'
def head_fq(u, n, out_path):
    gz = out_path + '.gz'; CH = 4 << 20
    got = os.path.getsize(gz) if os.path.exists(gz) else 0
    if got % CH: got = 0
    def count():
        d = zlib.decompressobj(31); lines = 0
        with open(gz, 'rb') as fh:
            while True:
                c = fh.read(1 << 20)
                if not c: break
                try: lines += d.decompress(c).count(b'\n')
                except zlib.error: break
        return lines // 4
    with open(gz, 'ab' if got else 'wb') as fh:
        while got < 400 << 20:
            chunk = b''
            for att in range(15):
                p = subprocess.run(['curl','-sL','-r',f'{got}-{got+CH-1}',u], capture_output=True)
                chunk = p.stdout
                if len(chunk) == CH: break
                print('range', got, 'tentativa', att+1, 'bytes', len(chunk), flush=True)
                import time; time.sleep(10)
            if len(chunk) != CH: raise SystemExit(f'range {got} falhou {u}')
            fh.write(chunk); fh.flush(); got += CH
            if count() >= n: break
    d = zlib.decompressobj(31); buf = b''; lines = []; cnt = 0; lens = []
    with open(gz,'rb') as fh, open(out_path,'wb') as out:
        done = False
        while not done:
            c = fh.read(1 << 20)
            if not c: break
            try: buf += d.decompress(c)
            except zlib.error: break
            parts = buf.split(b'\n'); buf = parts.pop()
            for line in parts:
                lines.append(line)
                if len(lines) == 4:
                    if len(lens) < 10000: lens.append(len(lines[1]))
                    out.write(b'\n'.join(lines) + b'\n'); lines = []; cnt += 1
                    if cnt >= n: done = True; break
    os.remove(gz)
    return cnt, (sum(lens)/len(lens) if lens else 0)
def main():
    refseqs, meta = load_ref(os.path.join(TMP,'ref_longest_pc.fa'), os.path.join(TMP,'ref_meta.json'))
    exon_bounds = json.load(open(os.path.join(TMP,'exon_bounds.json')))
    mm2 = os.path.join(TMP,'minimap2-2.28_x64-linux','minimap2')
    out = json.load(open(OUT)) if os.path.exists(OUT) else {'estudo':'PRJNA526245','n_reads_alvo':N,'runs':{}}
    for cond, lst in RUNS.items():
        for acc, title in lst:
            if out['runs'].get(acc,{}).get('reads_stream') == N:
                print(acc, 'ja completo', flush=True); continue
            fq = os.path.join(TMP, f'head_{acc}.fq')
            n, meanlen = head_fq(url(acc), N, fq)
            if n < N: raise SystemExit(f'{acc} incompleto {n}')
            proc = subprocess.Popen([mm2,'-ax','sr','-t','2','--secondary=no',
                                     os.path.join(TMP,'ref_longest_pc.fa'), fq],
                                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            r = candidates_from_sam((l.decode() for l in proc.stdout), refseqs, meta, exon_bounds)
            proc.wait(); os.remove(fq)
            symbol = {v['gene']: v.get('symbol','') for v in meta.values()}
            genes = {s: sum(c for g,c in r['gene_reads'].items() if symbol.get(g)==s)
                     for s in ['MITD1','VPS4A','VPS4B','IST1']}
            out['runs'][acc] = dict(condicao=cond, sample_title=title, url=url(acc),
                reads_stream=n, mean_read_len_first10k=meanlen, total_sam=r['total'],
                mapped_mapq30=r['mapped'], reads_motivo=r['reads_motif'],
                reads_controle=r['reads_control'], gene_reads_alvo=genes,
                sites_motivo=sorted(list(s) for s in r['sites_motif']),
                sites_controle=sorted(list(s) for s in r['sites_control']))
            json.dump(out, open(OUT,'w'))
            print(acc, cond, 'mapped', r['mapped'], 'motivo sitios', len(r['sites_motif']),
                  'controle', len(r['sites_control']), 'len', round(meanlen,1), genes, flush=True)
if __name__ == '__main__':
    main()
