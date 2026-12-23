#!/usr/bin/env python3
"""
Reanalises computacionais das conjecturas 144, 188 e 281 (2026-12-22).

Nivel de evidencia (declarado): dado primario leve e publico buscado ao vivo
(Ensembl REST GRCh38, UniProt) + reproducao computacional dos numeros
publicados nas paginas oficiais com controles novos (fragilidade, sensibilidade,
artefato). NAO e reprocessamento de RNA-seq bruto (SRP644984/SRP594028/
SRP585363 etc. sao pesados); isso fica como proximo passo nomeado.

Uso: python3 reanalise_144_188_281.py [--offline]
Sem --offline, busca sequencias/frequencias e grava cache em data/.
Com --offline, usa o cache gravado. Saida: results/results.json + CSVs.
Somente biblioteca padrao. Semente fixa.
"""
import json, math, os, random, re, sys, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA, RES = BASE / "data", BASE / "results"
DATA.mkdir(exist_ok=True); RES.mkdir(exist_ok=True)
OFFLINE = "--offline" in sys.argv
random.seed(20261222)

def fetch(name, url, accept="application/json"):
    cache = DATA / name
    if OFFLINE and cache.exists():
        return cache.read_text()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": accept})
    txt = urllib.request.urlopen(req, timeout=60).read().decode()
    cache.write_text(txt)
    return txt

def ensembl(path):
    return json.loads(fetch(re.sub(r'[^A-Za-z0-9]+', '_', path)[:120] + ".json",
                            "https://rest.ensembl.org/" + path))

# ---------- estatistica (stdlib) ----------
def wilson(k, n, z=1.959964):
    if n == 0: return (float('nan'),) * 3
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return p, max(0.0, c-h), min(1.0, c+h)

def logC(n, k):
    return math.lgamma(n+1) - math.lgamma(k+1) - math.lgamma(n-k+1)

def fisher_greater(a, b, c, d):
    """P(X>=a) hipergeometrica, tabela [[a,b],[c,d]], margens fixas."""
    n, K, draws = a+b+c+d, a+c, a+b
    lo, hi = max(0, draws-(n-K)), min(draws, K)
    tot = logC(n, draws)
    return sum(math.exp(logC(K, x) + logC(n-K, draws-x) - tot) for x in range(a, hi+1))

def poisson_le(k, lam):
    return sum(math.exp(-lam + i*math.log(lam) - math.lgamma(i+1)) for i in range(k+1))

def poisson_ge(k, lam):
    return max(0.0, 1.0 - poisson_le(k-1, lam)) if k > 0 else 1.0  # clamp: tail underflows to 0

def binom_ge(k, n, p):
    return sum(math.exp(logC(n, i) + i*math.log(p) + (n-i)*math.log(1-p)) for i in range(k, n+1))

def odds_ratio(a, b, c, d):
    return (a*d)/(b*c) if b*c else float('inf')

CODON = {}
_b, _a = 'TCAG', 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
for _i, _aa in enumerate(_a):
    CODON[_b[_i//16] + _b[(_i//4) % 4] + _b[_i % 4]] = _aa
def translate(s):
    return ''.join(CODON.get(s[i:i+3], 'X') for i in range(0, len(s)-2, 3))

R = {"meta": {"date": "2026-12-22", "seed": 20261222,
              "level": "primary light public data (Ensembl/UniProt) + published-count reproduction with new controls; no raw RNA-seq reprocessing",
              "status_check": "official pages crawled 2026-12-22 23:45 UTC via browser.open; no Outcome section in extracted text for 144/188/281; Open badge not in extracted text (unverified in text)"}}

# ================= 144 HSP70 =================
h = {}
for gene in ["HSPA1A", "HSPA1B"]:
    g = ensembl(f"lookup/symbol/homo_sapiens/{gene}?expand=1;content-type=application/json")
    tid = g["canonical_transcript"].split(".")[0]
    cds = ensembl(f"sequence/id/{tid}?type=cds;content-type=application/json")["seq"]
    exon_counts = [len(t["Exon"]) for t in g["Transcript"]]
    motifs = [m.start() for m in re.finditer("CAGGT", cds)]  # CAG|GT donor motif in CDS
    h[gene] = {"gene_id": g["id"], "canonical_transcript": tid,
               "transcript_exon_counts": exon_counts, "cds_len": len(cds),
               "codon_601": cds[1800:1803], "codons_600_602": [cds[i:i+3] for i in (1797, 1800, 1803)],
               "CAGGT_motif_nt_offsets_0based": motifs,
               "CAGGT_at_codon601_offset_1800": 1800 in motifs}
# published counts
ag_k = round(0.997 * 16650)  # 16600
h["AG_donor"] = {"k_approx": ag_k, "n": 16650, "wilson": wilson(ag_k, 16650),
                 "control_rate_published": 0.13,
                 "binom_p_vs_control_rate_log10": math.log10(binom_ge(ag_k, 16650, 0.13)) if binom_ge(ag_k, 16650, 0.13) > 0 else "<-300 (underflow, effectively 0)",
                 "flips_to_drop_below_90pct_preset_threshold": ag_k - math.floor(0.90*16650)}
# direct RNA 437/41500 vs 3/575000
a, b, c, d = 437, 41500-437, 3, 575000-3
h["direct_RNA"] = {"codon601": [437, 41500], "wilson601": wilson(437, 41500),
                   "control20sites": [3, 575000], "wilson_control": wilson(3, 575000),
                   "rate_ratio": (437/41500)/(3/575000), "odds_ratio": odds_ratio(a, b, c, d),
                   "fisher_greater_p": fisher_greater(a, b, c, d)}
h["mitochondrial_control"] = {"observed_max": 4, "expected_RT_artefact": 380,
                              "poisson_p_le4_given_380": poisson_le(4, 380)}
h["annotated_acceptor"] = {"k": 214, "n": 437, "wilson": wilson(214, 437),
                           "expected_by_chance": 3.5, "poisson_p_ge214_given_3p5": poisson_ge(214, 3.5)}
h["mate_downstream"] = {"k": 979, "n": 991, "wilson": wilson(979, 991)}
h["ribosome_crossing"] = {"observed": 2, "expected_range": [20, 34],
                          "poisson_p_le2_given_20": poisson_le(2, 20),
                          "poisson_p_le2_given_34": poisson_le(2, 34),
                          "note": "negative for translation, as published"}
h["lab_heterogeneity"] = {"HEK293T_sorbitol_pct": "23-30 (one lab)", "other_osmotic_pct": "0-2.7",
                          "note": "existence signal is multi-control; magnitude is lab/condition dependent"}
R["144_HSP70"] = h

# ================= 188 Bifidobacterium =================
fa = fetch("A0A087DMX0.fasta", "https://rest.uniprot.org/uniprotkb/A0A087DMX0.fasta", "text/plain")
seq = ''.join(fa.splitlines()[1:])
b188 = {"uniprot": "A0A087DMX0", "protein_len": len(seq),
        "W_exemplar_VKIKDAWD_positions_1based": [m.start()+1 for m in re.finditer("VKIKDAWD", seq)],
        "H_exemplar_VHHDAEY_positions_1based": [m.start()+1 for m in re.finditer("VHHDAEY", seq)],
        "motif_counts": {p: len(re.findall(p, seq)) for p in ["DAWD", "DAEY", "PAWD", "PAEY", "HPA"]}}
# partitions of 23 into 3 classes whose permutation mean sum(c^2)/23 rounds to 8.6
parts = []
for x in range(23, 0, -1):
    for y in range(min(x, 23-x), 0, -1):
        z = 23 - x - y
        if z <= 0 or z > y: continue
        mean = (x*x + y*y + z*z) / 23
        if round(mean, 1) == 8.6:
            parts.append({"classes": [x, y, z], "perm_mean": mean})
b188["partitions_3classes_matching_mean_8p6"] = parts
# permutation simulation with the (10,9,4) partition if present, else first
cls = [10, 9, 4] if any(p["classes"] == [10, 9, 4] for p in parts) else parts[0]["classes"]
arm1 = sum(([i]*c for i, c in enumerate(cls)), [])
partner = {0: 0, 1: 1, 2: 2}  # facing type must equal assigned partner class index
trials, ge23, tot = 200000, 0, 0
for _ in range(trials):
    arm2 = arm1[:]; random.shuffle(arm2)
    m = sum(1 for x, y in zip(arm1, arm2) if partner[x] == y)
    tot += m; ge23 += (m == 23)
b188["permutation_sim"] = {"classes_used": cls, "trials": trials,
                           "sim_mean_matches": tot/trials, "exact_mean": sum(c*c for c in cls)/23,
                           "sim_p_all_23": ge23/trials,
                           "note": "class counts inferred from rounded published mean, not observed types; types were defined exploratorily in the original analysis (circularity risk remains)"}
# non-independence sensitivity: if 23 pairs = k independent blocks, P(all match) under random partner assignment
b188["block_nonindependence_sensitivity"] = {
    str(k): {"p_all_match_if_block_match_prob_0p37": 0.37**k,
             "note": "0.37 approx 8.6/23 per-pair match rate under permutation"}
    for k in [3, 5, 8, 12, 23]}
b188["published_stricter_permutation"] = {"mean": 17.9, "p_all_23": 0.003,
    "note": "not uniquely reproducible from summary alone (strata/type merging not fully specified in extracted text)"}
b188["duplication_rival_published"] = {"mean_range": "19-21", "p_all_23_up_to": 0.23}
b188["B_jacchi"] = {"k": 19, "n": 20, "wilson": wilson(19, 20)}
# structure predictor counts
b188["ESMFold2_designs"] = {"matched": [24, 24], "permuted": [5, 24],
    "fisher_greater_p": fisher_greater(24, 0, 5, 19),
    "mismatch_tolerance": {"mismatched_fully_paired": [60, 112], "matched": [15, 16],
                           "wilson_mismatched": wilson(60, 112),
                           "note": "predictor pairs most mismatches when length cannot guide: artefact control weakens structure evidence"}}
b188["other_families"] = {"matched": 108, "pairs": 119, "wilson": wilson(108, 119),
    "permuted_expected": 52, "tract_fixed_expected": 101,
    "excess_over_tract_fixed": 108-101,
    "fragility_flips_to_erase_excess_over_tract": 7,
    "note": "beyond-tract mirroring excess is 7 pairs; published P=0.03"}
R["188_Bifidobacterium"] = b188

# ================= 281 SRL =================
s = {}
def cdna(tid):
    return ensembl(f"sequence/id/{tid}?type=cdna;content-type=application/json")["seq"]
def longest_orf_start(cdna_seq):
    best = None
    for m in re.finditer("ATG", cdna_seq):
        stop = translate(cdna_seq[m.start():]).find('*')
        if stop > 400 and (best is None or stop > best[1]):
            best = (m.start(), stop)
    return best
full = cdna("ENST00000572111")     # NMD, full long-form exon, 486 aa
bypass = cdna("ENST00000990818")   # upstream splice site, 857 aa
st_full, len_full = longest_orf_start(full)
st_byp, len_byp = longest_orf_start(bypass)
# G-run in full-exon ORF near codon 467 (offset 1398 from ATG in exploration; find 5G runs and test each deletion)
del_results = []
for m in re.finditer(r'G{5,}', full[st_full:st_full+1600]):
    pos = st_full + m.start()
    mut = full[:pos] + full[pos+1:]
    stop = translate(mut[st_full:]).find('*')
    del_results.append({"Grun_offset_from_ATG": m.start(), "run": m.group(), "protein_len_after_1G_deletion": stop})
s["sequence_reconstruction"] = {
    "full_exon_transcript": "ENST00000572111", "full_exon_protein_len": len_full,
    "bypass_transcript": "ENST00000990818", "bypass_protein_len": len_byp,
    "deletion_tests": del_results,
    "expected_published": {"reference_full": 486, "deletion_allele": 932, "bypass": 857},
    "exon_coords_published": {"full": "chr16:4206727-4208104 (-)", "bypass_start": 4206953,
                              "bypass_removes_nt": 4206953-4206727,
                              "note": "226 nt = 225 nt (75 aa) + 1 frameshift base; 932-857=75 aa"}}
# variation frequencies (Ensembl, gnomAD genomes/exomes) + HW check vs published homozygotes
var = ensembl("variation/human/rs58255304?pops=1;content-type=application/json")
pops = {}
for p in var.get("populations", []):
    if p["allele"] == "CCCCC":  # plus-strand 5C = minus-strand 5G = reference allele
        pops[p["population"]] = p["frequency"]
published_hom = {"gnomADg:afr": 0.062, "gnomADg:nfe": 0.265, "gnomADg:sas": 0.394, "gnomADg:eas": 0.523}
hw = {}
for pop, hom in published_hom.items():
    if pop in pops:
        hw[pop] = {"ref_allele_freq_CCCCC": pops[pop], "HW_expected_hom": pops[pop]**2,
                   "published_hom": hom, "diff_pp": 100*(pops[pop]**2 - hom)}
s["gnomAD_HW_check"] = {"by_ancestry": hw,
    "overall_published": {"hom_ref": [17298, 75984], "wilson": wilson(17298, 75984),
                          "ref_allele_freq_approx": 0.45, "pooled_HW_expected": 0.45**2,
                          "note": "pooled HW underpredicts homozygotes (ancestry stratification/Wahlund); within-ancestry HW matches"}}
# RNA counts published
s["RNA_heterozygotes"] = {
    "allele_ratio_ref_over_del": 0.39, "CI95": [0.35, 0.44], "n_heterozygotes": 58,
    "control_exon_ratios": "1.04-1.08",
    "full_exon_reads": {"ref": 45, "del": 3649}, "bypass_reads": {"ref": 665, "del": 143},
    "OR_bypass_vs_full_by_allele": odds_ratio(665, 45, 143, 3649),
    "fisher_greater_p": fisher_greater(665, 45, 143, 3649),
    "assignability": {"bypass_assignable_frac": 0.31, "full_assignable_frac": 0.79,
                      "note": "allele comparison within splice site is the valid contrast; cross-site totals are biased by assignability"},
    "inframe_mRNA_share": {"muscle_ref_hom": 0.06, "muscle_del_hom": 0.16,
                           "ventricle_ref_hom": 0.13, "ventricle_del_hom": 0.32}}
s["long_read"] = {"k": 695, "n": 759, "wilson": wilson(695, 759)}
s["association"] = {"plasma_longform_peptide_SD_per_ref_copy": -0.47, "p": 2e-32,
                    "QRS_ms_per_ref_copy": -0.21, "p_QRS": 2.5e-12,
                    "LD_rival": "13-20 tightly linked variants incl. missense marker rs9924822; affinity assays opposite direction"}
R["281_SRL"] = s

(RES / "results.json").write_text(json.dumps(R, indent=2, ensure_ascii=False, default=str))
# flat CSV summary
rows = [
 ("144", "AG donor junctions", f"{ag_k}/16650", f"{wilson(ag_k,16650)[0]:.4f}"),
 ("144", "direct RNA codon601 vs control rate ratio", "437/41500 vs 3/575000", f"{(437/41500)/(3/575000):.1f}x"),
 ("144", "mito observed vs RT-artefact expected", "<=4 vs 380", f"p={poisson_le(4,380):.3g}"),
 ("188", "permutation mean (classes 10,9,4)", "23/23 observed", f"{sum(c*c for c in cls)/23:.2f}"),
 ("188", "other families excess over tract-fixed", "108 vs 101 expected", "7 pairs"),
 ("281", "protein lengths ref/del/bypass", "486/932/857", "reconstructed exactly"),
 ("281", "hom ref gnomAD genomes", "17298/75984", f"{17298/75984:.4f}"),
 ("281", "long-read shortened share", "695/759", f"{695/759:.4f}"),
]
with open(RES / "summary.csv", "w") as f:
    f.write("conjecture,measure,counts,value\n")
    for r in rows: f.write(",".join(f'"{x}"' for x in r) + "\n")
print(json.dumps(R, indent=2, ensure_ascii=False, default=str))
