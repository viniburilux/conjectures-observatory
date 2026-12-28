#!/usr/bin/env python3
"""Prepara a referência Ensembl 112 e o minimap2 2.28 usados no caso 322.

Uso:
    python3 preparar_referencia.py [diretorio_scratch]

O diretório padrão é ``scratch-322`` ao lado deste arquivo. Os arquivos
baixados e os derivados são conferidos contra os SHA-256 registrados no
manifesto pré-limpeza de 2026-12-24. Nada é escrito fora do scratch.
"""

import collections
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile

BASE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(BASE, "scratch-322")

DOWNLOADS = {
    "cdna.fa.gz": (
        "https://ftp.ensembl.org/pub/release-112/fasta/homo_sapiens/cdna/"
        "Homo_sapiens.GRCh38.cdna.all.fa.gz",
        "0bb3012f45e2474b8ce79911c47de0fc216bd574c60f1ddc8a8d911cd8a32b4d",
    ),
    "hs.gtf.gz": (
        "https://ftp.ensembl.org/pub/release-112/gtf/homo_sapiens/"
        "Homo_sapiens.GRCh38.112.gtf.gz",
        "8c87436bab973c871447743c2f5cbb2b557be0523fe6efe3ff33307a4c836002",
    ),
    "mm2.tar.bz2": (
        "https://github.com/lh3/minimap2/releases/download/v2.28/"
        "minimap2-2.28_x64-linux.tar.bz2",
        "51f2cf0e486d0f9f88ace1aa58fdc56571382a676ea0889ae607301c60693377",
    ),
}

EXPECTED_DERIVED = {
    "ref_longest_pc.fa": "1aa458d9b47354d3c21a5d6b9ac6e00c69a8c7dfcfc186243750f097d46ea362",
    "ref_meta.json": "daf10def6e357ea19a1112430b7a1ff3605abec6b25beb57b3e1709de9b74720",
    "exon_bounds.json": "669991d93e0b96f1de1a0375f6f2469e630547b7264b7b0b0e9735e73c99333d",
    os.path.join("minimap2-2.28_x64-linux", "minimap2"):
        "56e910107685c2448c5b673e094098bfdf70472bfa46f0b38c617edb8438e0dd",
}


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require_hash(path, expected):
    actual = sha256(path)
    if actual != expected:
        raise SystemExit(f"SHA-256 divergente em {path}: {actual} != {expected}")
    print(f"OK {os.path.relpath(path, SCRATCH)} {actual}")


def download(name, url, expected):
    path = os.path.join(SCRATCH, name)
    if os.path.exists(path) and sha256(path) == expected:
        print(f"OK {name} (já presente)")
        return path
    partial = path + ".part"
    print(f"Baixando {url}")
    subprocess.run(
        ["curl", "-fL", "--retry", "5", "--retry-all-errors", "-o", partial, url],
        check=True,
    )
    require_hash(partial, expected)
    os.replace(partial, path)
    return path


def build_reference(cdna_path):
    """Mesma seleção do build_ref.py original: protein_coding mais longo/gene."""
    best = {}
    name = None
    seq = []
    meta = None

    def flush():
        if name and meta and meta["tb"] == "protein_coding":
            sequence = "".join(seq)
            gene = meta["gene"]
            if gene not in best or len(sequence) > len(best[gene][2]):
                best[gene] = (name, meta, sequence)

    with gzip.open(cdna_path, "rt") as handle:
        for line in handle:
            if line.startswith(">"):
                flush()
                seq = []
                name = line[1:].split()[0]
                gene = re.search(r"gene:(\S+)", line)
                biotype = re.search(r"transcript_biotype:(\S+)", line)
                symbol = re.search(r"gene_symbol:(\S+)", line)
                meta = {
                    "gene": gene.group(1) if gene else name,
                    "tb": biotype.group(1) if biotype else "",
                    "symbol": symbol.group(1) if symbol else "",
                }
            else:
                seq.append(line.strip())
    flush()

    fasta_path = os.path.join(SCRATCH, "ref_longest_pc.fa")
    with open(fasta_path, "w") as out:
        for gene, (transcript, item_meta, sequence) in best.items():
            out.write(f">{transcript} gene:{gene} symbol:{item_meta['symbol']}\n")
            for start in range(0, len(sequence), 70):
                out.write(sequence[start:start + 70] + "\n")

    meta_path = os.path.join(SCRATCH, "ref_meta.json")
    with open(meta_path, "w") as out:
        json.dump(
            {
                transcript: {"gene": gene, "symbol": item_meta["symbol"], "len": len(sequence)}
                for gene, (transcript, item_meta, sequence) in best.items()
            },
            out,
        )
    print(len(best), "genes", sum(len(v[2]) for v in best.values()) // 10**6, "Mb")


def build_exon_bounds(gtf_path):
    """Mesma lógica do build_exon_bounds.py original."""
    with open(os.path.join(SCRATCH, "ref_meta.json")) as handle:
        meta = json.load(handle)
    wanted = {transcript.split(".")[0]: transcript for transcript in meta}
    exons = collections.defaultdict(list)
    with gzip.open(gtf_path, "rt") as handle:
        for line in handle:
            if line.startswith("#"):
                continue
            fields = line.rstrip("\n").split("\t")
            if len(fields) < 9 or fields[2] != "exon":
                continue
            match = re.search(r'transcript_id "([^"]+)"', fields[8])
            if not match or match.group(1) not in wanted:
                continue
            exons[wanted[match.group(1)]].append((int(fields[3]), int(fields[4]), fields[6]))

    bounds = {}
    for transcript, items in exons.items():
        items.sort()
        if items[0][2] == "-":
            items = items[::-1]
        cumulative = 0
        boundaries = []
        for start, end, _strand in items[:-1]:
            cumulative += end - start + 1
            boundaries.append(cumulative)
        bounds[transcript] = boundaries

    with open(os.path.join(SCRATCH, "exon_bounds.json"), "w") as out:
        json.dump(bounds, out)
    print(len(bounds), "transcritos com exons;", sum(len(v) for v in bounds.values()), "fronteiras")


def extract_minimap(archive_path):
    target = os.path.join(SCRATCH, "minimap2-2.28_x64-linux", "minimap2")
    if os.path.exists(target):
        return
    with tarfile.open(archive_path, "r:bz2") as archive:
        members = archive.getmembers()
        for member in members:
            destination = os.path.abspath(os.path.join(SCRATCH, member.name))
            if os.path.commonpath([SCRATCH, destination]) != SCRATCH:
                raise SystemExit(f"membro inseguro no arquivo minimap2: {member.name}")
        archive.extractall(SCRATCH, members=members)


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    paths = {name: download(name, url, expected) for name, (url, expected) in DOWNLOADS.items()}
    build_reference(paths["cdna.fa.gz"])
    build_exon_bounds(paths["hs.gtf.gz"])
    extract_minimap(paths["mm2.tar.bz2"])
    for relative, expected in EXPECTED_DERIVED.items():
        require_hash(os.path.join(SCRATCH, relative), expected)
    print(f"Referência pronta em {SCRATCH}")


if __name__ == "__main__":
    main()
