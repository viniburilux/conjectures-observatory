#!/usr/bin/env python3
"""322 recontagem cega em subamostra (PRE-REGISTRO-recount-subamostra.md).
Stream dos primeiros 2M reads R1 de cada run SRP278535, rotulos A-E
embaralhados (semente 20261224), minimap2 sr contra transcriptoma
protein_coding mais longo por gene (Ensembl 112), detector.py.
Uso: python3 recount.py <dir_tmp_com_ref>   (ref_longest_pc.fa, ref_meta.json, ref.mmi, minimap2)
Saida: results/contagem-cega.json (sem rotulos reais) e results/mapa-cego.json
(o mapa so e aplicado depois, por unblind.py)."""
import gzip, hashlib, json, os, random, subprocess, sys, urllib.request, zlib

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from detector import load_ref, candidates_from_sam

TMP = sys.argv[1] if len(sys.argv) > 1 else '/tmp/c322'
N_READS = 2_000_000
RUNS = {  # accession -> url R1 (ENA filereport SRP278535, 2026-12-24)
    'SRR12504978': 'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR125/078/SRR12504978/SRR12504978_1.fastq.gz',
    'SRR12504979': 'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR125/079/SRR12504979/SRR12504979_1.fastq.gz',
    'SRR12504980': 'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR125/080/SRR12504980/SRR12504980_1.fastq.gz',
    'SRR12504981': 'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR125/081/SRR12504981/SRR12504981_1.fastq.gz',
    'SRR12504982': 'https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR125/082/SRR12504982/SRR12504982_1.fastq.gz',
}

def stream_head_fq(url, n_max, out):
    curl = subprocess.Popen(['curl', '-sL', '--retry', '3', url],
                            stdout=subprocess.PIPE)
    n = 0
    try:
        decomp = zlib.decompressobj(31); buf = b''; lines = []
        while n < n_max:
            chunk = curl.stdout.read(1 << 20)
            if not chunk:
                break
            buf += decomp.decompress(chunk)
            parts = buf.split(b'\n'); buf = parts.pop()
            for line in parts:
                lines.append(line)
                if len(lines) == 4:
                    out.write(b'\n'.join(lines) + b'\n'); lines = []; n += 1
                    if n >= n_max:
                        break
    finally:
        curl.kill()
    out.flush()
    return n

def count_head(gz_path, n_max, out):
    """Descomprime gz (possivelmente truncado) e escreve ate n_max reads."""
    decomp = zlib.decompressobj(31); buf = b''; lines = []; n = 0
    with open(gz_path, 'rb') as fh:
        while n < n_max:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            try:
                buf += decomp.decompress(chunk)
            except zlib.error:
                break
            parts = buf.split(b'\n'); buf = parts.pop()
            for line in parts:
                lines.append(line)
                if len(lines) == 4:
                    out.write(b'\n'.join(lines) + b'\n'); lines = []; n += 1
                    if n >= n_max:
                        break
    return n

def main():
    refseqs, meta = load_ref(os.path.join(TMP, 'ref_longest_pc.fa'),
                             os.path.join(TMP, 'ref_meta.json'))
    exon_bounds = json.load(open(os.path.join(TMP, 'exon_bounds.json')))
    accs = sorted(RUNS)
    rng = random.Random(20261224); rng.shuffle(accs)
    labels = {chr(65 + i): acc for i, acc in enumerate(accs)}
    json.dump(labels, open(os.path.join(BASE, 'results', 'mapa-cego.json'), 'w'), indent=1)
    mm2 = os.path.join(TMP, 'minimap2-2.28_x64-linux', 'minimap2')
    # retomada pos-restart (execucao apenas): reaproveita runs ja completos
    # (2M verificados) de contagem-cega.json; metodo/criterios inalterados
    cont_path = os.path.join(BASE, 'results', 'contagem-cega.json')
    if os.path.exists(cont_path):
        out = json.load(open(cont_path))
        assert out.get('n_reads_alvo') == N_READS
    else:
        out = {'n_reads_alvo': N_READS, 'runs_cegos': {}}
    for label in sorted(labels):
        prev = out['runs_cegos'].get(label)
        if prev and prev.get('reads_stream') == N_READS:
            print('run cego', label, 'ja completo, pulando', flush=True)
            continue
        url = RUNS[labels[label]]
        print('run cego', label, flush=True)
        fq_path = os.path.join(TMP, f'head_{label}.fq')
        gz_path = os.path.join(TMP, f'head_{label}.fq.gz')
        # download em ranges de 16 MB com retry por range (conexao cai em
        # stream longo); para quando o head descomprimido alcanca N_READS
        CH = 4 << 20; n = 0
        # retomada de download parcial pos-restart: so ranges completos sao
        # escritos, logo tamanho multiplo de CH e prefixo valido do arquivo
        got = os.path.getsize(gz_path) if os.path.exists(gz_path) else 0
        if got % CH:
            got = 0
        if got:
            print(label, 'retomando download em', got, 'bytes', flush=True)
        with open(gz_path, 'ab' if got else 'wb') as gz:
            while got < 240 << 20:
                chunk = b''
                for attempt in range(15):
                    p = subprocess.run(['curl', '-sL', '-r', f'{got}-{got + CH - 1}', url],
                                       capture_output=True)
                    chunk = p.stdout
                    if len(chunk) == CH:
                        break
                    print(label, 'range', got, 'tentativa', attempt + 1,
                          'bytes', len(chunk), flush=True)
                    import time; time.sleep(15)
                if len(chunk) != CH:
                    raise SystemExit(f'run {label} range {got} falhou')
                gz.write(chunk); got += CH
                # conta reads descomprimiveis ate aqui (sem reescrever fq;
                # fq final escrito uma vez abaixo, mesmos primeiros 2M)
                decomp = zlib.decompressobj(31); lines = 0
                with open(gz_path, 'rb') as fh:
                    while True:
                        c = fh.read(1 << 20)
                        if not c:
                            break
                        try:
                            lines += decomp.decompress(c).count(b'\n')
                        except zlib.error:
                            break
                n = lines // 4
                print(label, 'gz MB', got >> 20, 'reads', n, flush=True)
                if n >= N_READS:
                    break
        with open(fq_path, 'wb') as fh:
            n = count_head(gz_path, N_READS, fh)
        os.remove(gz_path)
        if n < N_READS:
            raise SystemExit(f'run {label} incompleto: {n}')
        proc = subprocess.Popen([mm2, '-ax', 'sr', '-t', '2', '--secondary=no',
                                 os.path.join(TMP, 'ref_longest_pc.fa'), fq_path],
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        result = {'r': candidates_from_sam((l.decode() for l in proc.stdout),
                                           refseqs, meta, exon_bounds)}
        proc.wait(); os.remove(fq_path)
        r = result['r']
        out['runs_cegos'][label] = dict(
            reads_stream=n, total_sam=r['total'], mapped_mapq30=r['mapped'],
            reads_motivo=r['reads_motif'], reads_controle=r['reads_control'],
            gene_reads=r['gene_reads'],
            sites_motivo=sorted(list(s) for s in r['sites_motif']),
            sites_controle=sorted(list(s) for s in r['sites_control']))
        print(label, 'stream', n, 'mapped', r['mapped'],
              'motivo reads', r['reads_motif'], 'sitios', len(r['sites_motif']),
              'controle reads', r['reads_control'], 'sitios', len(r['sites_control']), flush=True)
        json.dump(out, open(os.path.join(BASE, 'results', 'contagem-cega.json'), 'w'))
    digest = hashlib.sha256(open(os.path.join(BASE, 'results', 'contagem-cega.json'), 'rb').read()).hexdigest()
    print('contagem-cega.json sha256', digest)

if __name__ == '__main__':
    main()
