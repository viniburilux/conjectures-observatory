#!/usr/bin/env python3
"""
Teste discriminante da conjectura 188 (Bifidobacterium, codigo de pareamento)
contra o rival de duplicacao em tandem / blocos. 2026-12-22.

Base local apenas:
  ../144-188-281/relatorio.md, results/results.json, data/A0A087DMX0.fasta
  ../../public/fichas/piloto-12-fichas.md (numeros publicados resumidos)

Dados observados disponiveis localmente:
  - B. stellenboschense: 23/23 pares casam; permutacao simples media 8,6.
    A unica particao de 23 em 3 classes com media de permutacao
    sum(c^2)/23 arredondando para 8,6 e (10,9,4) -> classes inferidas,
    nao observadas diretamente.
  - B. jacchi: 19/20 pares casam.
  - Rival publicado: duplicacao em tandem media 19-21, P(23/23) ate 23%
    (parametros nao especificados no resumo local).
  - Proteina A0A087DMX0 (768 aa), sem anotacao de pares/tipos/ordem.

Abstracao: tipos do braco 2 sao re-rotulados pelo parceiro esperado, logo
"casar" = tipos iguais. Comprimentos (7/8 residuos) sao copiados junto com
o tipo na duplicacao; se comprimento e funcao do tipo, a distribuicao final
de comprimentos e a distribuicao final de classes (mapeamento da 3a classe
nao consta localmente). Se comprimento for independente do tipo, as
estatisticas de match nao mudam. Por isso a estatistica conjunta usa
matches + contagens de classes (ordenadas, tolerancia L1<=4, generosa ao
rival) + runs (ordem) quando aplicavel.

Modelos:
  M0 permutacao / controle negativo iid (codigo impossivel por construcao)
  M1 duplicacao de pares fundadores (unidade = par espelhado, insercao
     adjacente = tandem), fundadores aleatorios, sem mutacao
  M2 idem, fundadores condicionados a casar (generoso: origem assumida),
     com/sem mutacao de tipo por braco a cada copia
  M3 duplicacao tandem literal: cada braco duplica independentemente
  M4 duplicacao espelhada em blocos contiguos de pares
  NC proteina embaralhada (composicao preservada): pipeline de motivos nao
     pode fabricar repetições onde o codigo e impossivel
  REF modelo-codigo: braco1 iid nas frequencias observadas, braco2 = parceiro

Uso: python3 discriminacao_188.py
Saida: results/results.json + resumo no stdout. Semente fixa.
"""
import json, math, os, re
from math import comb, factorial, log
import numpy as np

SEED = 20261222
HERE = os.path.dirname(os.path.abspath(__file__))
FASTA = os.path.join(HERE, "..", "144-188-281", "data", "A0A087DMX0.fasta")
N_PAIRS = 23
OBS_COUNTS = np.array([10, 9, 4])          # inferidas (ver docstring)
P = OBS_COUNTS / N_PAIRS                   # frequencias de tipo
Q_MATCH = float((P ** 2).sum())            # P(casar) por par aleatorio = 197/529

rng_master = np.random.default_rng(SEED)
def new_rng():
    return np.random.default_rng(rng_master.integers(0, 2**31 - 1))

def wilson(k, n, z=1.96):
    if n == 0: return [0.0, 0.0, 0.0]
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [p, max(0.0, c - h), min(1.0, c + h)]

def binom_tail(k, n, q):
    return sum(comb(n, i) * q**i * (1 - q)**(n - i) for i in range(k, n + 1))

def metrics(matches, arm1, label, extra=None):
    """matches: (N,) int; arm1: (N,23) int tipos do braco 1 em ordem."""
    N = len(matches)
    counts = np.stack([(arm1 == t).sum(1) for t in range(3)], 1)
    counts_sorted = np.sort(counts, 1)[:, ::-1]
    l1 = np.abs(counts_sorted - OBS_COUNTS).sum(1)
    runs = 1 + (np.diff(arm1, axis=1) != 0).sum(1)
    out = {
        "label": label, "n_sim": int(N),
        "mean_matches": float(matches.mean()),
        "p_all_23": wilson(int((matches == 23).sum()), N),
        "p_counts_L1_le_4": float((l1 <= 4).mean()),
        "p_counts_exact_sorted": float((l1 == 0).mean()),
        "p_joint_23_and_counts_L1_le_4": wilson(int(((matches == 23) & (l1 <= 4)).sum()), N),
        "p_3_classes_present": float((counts.min(1) > 0).mean()),
        "runs_mean": float(runs.mean()),
        "runs_q50_q95": [float(np.quantile(runs, 0.5)), float(np.quantile(runs, 0.95))],
        "p_runs_ge_8": float((runs >= 8).mean()),
        "p_runs_ge_10": float((runs >= 10).mean()),
        "p_runs_ge_12": float((runs >= 12).mean()),
        "runs_q05": float(np.quantile(runs, 0.05)),
        "p_runs_le_6": float((runs <= 6).mean()),
        "p_runs_10_18": float(((runs >= 10) & (runs <= 18)).mean()),
        "p_runs_ge_20": float((runs >= 20).mean()),
        "distinct_bigrams_mean": float(np.mean([len(set(zip(r[:-1], r[1:]))) for r in arm1[:20000]])),
        "p_distinct_bigrams_le_6": float(np.mean(
            [len(set(zip(r[:-1], r[1:]))) <= 6 for r in arm1[:20000]])),
    }
    if extra: out.update(extra)
    return out

def insert_adjacent(arr, t, src, newvals):
    """arr (N,23); insere newvals logo apos posicao src (<t). Retorna novo arr."""
    N = arr.shape[0]
    pos = src + 1
    cols = np.arange(23)[None, :]
    shifted = np.empty_like(arr)
    shifted[:, 1:] = arr[:, :-1]
    shifted[:, 0] = arr[:, 0]
    out = np.where(cols < pos[:, None], arr, shifted)
    out[np.arange(N), pos] = newvals
    return out

def grow_pairs(N, founders1, founders2, mu=0.0, independent_arms=False, p=P, insertion='adjacent'):
    """Duplicacao tandem ate 23 pares. founders*: (N,k) tipos iniciais em ordem.
    Unidade par espelhado (padrao) ou bracos independentes. Mutacao: cada
    braco da copia re-sorteia o tipo de p com prob. mu."""
    rng = new_rng()
    k = founders1.shape[1]
    a1 = np.zeros((N, 23), dtype=np.int64); a1[:, :k] = founders1
    a2 = np.zeros((N, 23), dtype=np.int64); a2[:, :k] = founders2
    for t in range(k, 23):
        src1 = rng.integers(0, t, N)
        src2 = rng.integers(0, t, N) if independent_arms else src1
        new1 = a1[np.arange(N), src1].copy()
        new2 = a2[np.arange(N), src2].copy()
        if mu > 0:
            m1 = rng.random(N) < mu; m2 = rng.random(N) < mu
            new1[m1] = rng.choice(3, size=int(m1.sum()), p=p)
            new2[m2] = rng.choice(3, size=int(m2.sum()), p=p)
        if insertion == 'random':
            # insercao dispersa espelhada: posicao livre, mesma nos dois bracos
            pos = rng.integers(0, t + 1, N) - 1
            a1 = insert_adjacent(a1, t, pos, new1)
            a2 = insert_adjacent(a2, t, pos, new2)
        else:
            a1 = insert_adjacent(a1, t, src1, new1)
            a2 = insert_adjacent(a2, t, src2, new2)
    return (a1 == a2).sum(1), a1

def founder_types(N, k, mode, p=P):
    """mode: random | matched | matched_distinct (k=3, um de cada classe)."""
    rng = new_rng()
    if mode == "matched_distinct":
        assert k == 3
        f1 = np.tile(np.arange(3), (N, 1))
        # ordem aleatoria dos fundadores
        idx = np.argsort(rng.random((N, 3)), axis=1)
        f1 = np.take_along_axis(f1, idx, 1)
        return f1, f1.copy()
    f1 = rng.choice(3, size=(N, k), p=p)
    if mode == "matched":
        return f1, f1.copy()
    f2 = rng.choice(3, size=(N, k), p=p)
    return f1, f2

R = {"meta": {"date": "2026-12-22", "seed": SEED,
              "base_local": "reanalises/144-188-281 + public/fichas/piloto-12-fichas.md",
              "observed": "B. stellenboschense 23/23, permutacao media publicada 8.6; "
                          "B. jacchi 19/20; rival duplicacao publicado media 19-21, P(23) ate 0.23",
              "classes_inferred": [10, 9, 4],
              "q_match_random_pair": Q_MATCH}}

# ---------- 1. Reproducao do resultado existente ----------
seq = "".join(l.strip() for l in open(FASTA) if not l.startswith(">"))
parts = []
for x in range(23, 0, -1):
    for y in range(min(x, 23 - x), 0, -1):
        z = 23 - x - y
        if z <= 0 or z > y: continue
        if round((x*x + y*y + z*z) / 23, 1) == 8.6:
            parts.append([x, y, z])
R["reproducao"] = {
    "protein": "A0A087DMX0", "protein_len": len(seq),
    "W_exemplar_VKIKDAWD_pos": [m.start() + 1 for m in re.finditer("VKIKDAWD", seq)],
    "H_exemplar_VHHDAEY_pos": [m.start() + 1 for m in re.finditer("VHHDAEY", seq)],
    "motif_counts": {m: len(re.findall(m, seq)) for m in
                     ["DAWD", "DAEY", "PAWD", "PAEY", "HPA", "AEY", "AWT"]},
    "partitions_3classes_mean_rounds_8p6": parts,
    "perm_mean_exact": float((OBS_COUNTS**2).sum() / 23),
    "perm_p_all_23_exact": float(factorial(10) * factorial(9) * factorial(4) / factorial(23)),
    "B_jacchi_19_20_wilson": wilson(19, 20),
}
# permutacao simulada (200 mil, como na rodada anterior)
rng = new_rng(); N = 200_000
base = np.repeat(np.arange(3), OBS_COUNTS)
perm = np.argsort(rng.random((N, 23)), axis=1)
arm2 = base[perm]
matches = (arm2 == base[None, :]).sum(1)
arm1_fixed = np.tile(base, (N, 1))
R["M0_permutacao"] = metrics(matches, arm1_fixed,
    "permutacao simples do braco 2 (contagens fixas 10/9/4)",
    {"note": "runs aqui sao os da ordem agrupada de referencia, nao observados"})
# ordem aleatoria com contagens fixas = referencia de runs do modelo-codigo
R["REF_codigo_ordem_aleatoria"] = metrics(np.full(N, 23), base[perm],
    "modelo-codigo: 23/23 por construcao, ordem do braco 1 aleatoria c/ contagens 10/9/4")
# modelo-codigo com braco1 iid: prob. das contagens observadas
R["REF_codigo_contagens"] = {
    "p_counts_exact_multinomial_iid": float(
        factorial(23) / (factorial(10) * factorial(9) * factorial(4))
        * P[0]**10 * P[1]**9 * P[2]**4),
    "note": "frequencias p estimadas das proprias contagens; serve de escala, nao de prova"}

# ---------- 2. Controle negativo forte (sintetico, codigo impossivel) ----------
rng = new_rng(); N = 200_000
a1 = rng.choice(3, size=(N, 23), p=P)
a2 = rng.choice(3, size=(N, 23), p=P)   # braco 2 independente: sem codigo possivel
R["NC1_iid_sem_codigo"] = metrics((a1 == a2).sum(1), a1,
    "controle negativo: bracos iid independentes nas frequencias observadas",
    {"p_all_23_exact": Q_MATCH**23})
# proteina embaralhada: motivos nao podem ser fabricados pelo pipeline
motifs = ["DAWD", "DAEY", "PAWD", "PAEY", "HPA", "AEY", "AWT"]
real_counts = {m: len(re.findall(m, seq)) for m in motifs}
rng = new_rng(); NS = 20_000
arr = np.array(list(seq))
shuf_counts = {m: np.zeros(NS, dtype=int) for m in motifs}
for i in range(NS):
    s = "".join(rng.permutation(arr))
    for m in motifs:
        shuf_counts[m][i] = s.count(m)
R["NC2_proteina_embaralhada"] = {
    "n_shuffles": NS, "composition_preserved": True,
    "motifs": {m: {"real": real_counts[m],
                   "shuffled_mean": float(shuf_counts[m].mean()),
                   "shuffled_max": int(shuf_counts[m].max()),
                   "p_shuffled_ge_real": float((shuf_counts[m] >= real_counts[m]).mean())}
               for m in motifs},
    "note": "exemplares VKIKDAWD/VHHDAEY ocorrem 1x cada na real e ~0 no embaralhado; "
            "motivos curtos repetidos sao reais, nao artefato de contagem"}

# ---------- 3. M1: pares fundadores aleatorios, sem mutacao ----------
# Tamanhos de clone: urna de Polya (duplicar par existente ao acaso) =
# composicoes uniformes de 23 em k partes positivas. Simulado via grow_pairs
# para manter ordem/runs consistentes.
R["M1_fundadores_aleatorios"] = {}
for k in [1, 2, 3, 4, 5, 8]:
    N = 100_000
    f1, f2 = founder_types(N, k, "random")
    m, arm1 = grow_pairs(N, f1, f2, mu=0.0)
    R["M1_fundadores_aleatorios"][f"k={k}"] = metrics(m, arm1,
        f"duplicacao de par fundador, {k} fundador(es) aleatorio(s), sem mutacao",
        {"p_all_founders_match_exact": Q_MATCH**k})
# sensibilidade: frequencias uniformes
R["M1_sensibilidade_uniforme"] = {}
for k in [3, 5]:
    N = 100_000
    f1, f2 = founder_types(N, k, "random", p=np.array([1/3]*3))
    m, arm1 = grow_pairs(N, f1, f2, mu=0.0, p=np.array([1/3]*3))
    R["M1_sensibilidade_uniforme"][f"k={k}"] = metrics(m, arm1,
        f"fundadores aleatorios, tipos uniformes, k={k}")

# ---------- 4. M2: fundadores casados (generoso) +/- mutacao ----------
R["M2_fundadores_casados"] = {}
configs = [("k=3_distintos", 3, "matched_distinct"),
           ("k=3", 3, "matched"), ("k=5", 5, "matched"),
           ("k=1", 1, "matched"), ("k=2", 2, "matched")]
for name, k, mode in configs:
    for mu in [0.0, 0.01, 0.03, 0.05, 0.10, 0.20]:
        N = 50_000
        f1, f2 = founder_types(N, k, mode)
        m, arm1 = grow_pairs(N, f1, f2, mu=mu)
        R["M2_fundadores_casados"][f"{name}_mu={mu}"] = metrics(m, arm1,
            f"fundadores casados {name}, mutacao de tipo mu={mu}/braco/copia")
# fundadores aleatorios + mutacao (mutacao pode criar classes e matches)
R["M2b_fundadores_aleatorios_mutacao"] = {}
for mu in [0.03, 0.10]:
    N = 50_000
    f1, f2 = founder_types(N, 3, "random")
    m, arm1 = grow_pairs(N, f1, f2, mu=mu)
    R["M2b_fundadores_aleatorios_mutacao"][f"k=3_mu={mu}"] = metrics(m, arm1,
        f"3 fundadores aleatorios + mutacao mu={mu}")

# ---------- 5. M3: duplicacao tandem literal, bracos independentes ----------
R["M3_bracos_independentes"] = {}
for name, k, mode, mu in [("k=3_distintos_casados", 3, "matched_distinct", 0.0),
                          ("k=3_distintos_casados_mu0.03", 3, "matched_distinct", 0.03),
                          ("k=5_casados", 5, "matched", 0.0),
                          ("k=3_aleatorios", 3, "random", 0.0)]:
    N = 50_000
    f1, f2 = founder_types(N, k, mode)
    m, arm1 = grow_pairs(N, f1, f2, mu=mu, independent_arms=True)
    R["M3_bracos_independentes"][name] = metrics(m, arm1,
        f"cada braco duplica em tandem independentemente, {name}")

# ---------- 6. M4: duplicacao espelhada em blocos ----------
def block_dup(N, block_lo, block_hi, mu=0.0):
    rng = new_rng()
    out_m = np.empty(N, dtype=int); out_a1 = np.empty((N, 23), dtype=int)
    for i in range(N):
        order = list(rng.permutation(3))          # 3 fundadores distintos casados
        a1 = order[:]; a2 = order[:]
        while len(a1) < 23:
            b = int(rng.integers(block_lo, block_hi + 1))
            b = min(b, len(a1))
            start = int(rng.integers(0, len(a1) - b + 1))
            blk1 = a1[start:start+b][:]; blk2 = a2[start:start+b][:]
            if mu > 0:
                blk1 = [int(rng.choice(3, p=P)) if rng.random() < mu else x for x in blk1]
                blk2 = [int(rng.choice(3, p=P)) if rng.random() < mu else x for x in blk2]
            ins = start + b                        # tandem: logo apos o bloco fonte
            a1[ins:ins] = blk1; a2[ins:ins] = blk2
        a1, a2 = a1[:23], a2[:23]
        out_m[i] = sum(x == y for x, y in zip(a1, a2)); out_a1[i] = a1
    return out_m, out_a1

R["M4_blocos_espelhados"] = {}
for name, lo, hi, mu in [("bloco2-5", 2, 5, 0.0), ("bloco2-5_mu0.03", 2, 5, 0.03),
                         ("bloco3", 3, 3, 0.0), ("bloco5", 5, 5, 0.0)]:
    m, arm1 = block_dup(50_000, lo, hi, mu)
    R["M4_blocos_espelhados"][name] = metrics(m, arm1,
        f"duplicacao espelhada de bloco contiguo de pares, {name}, fundadores 3 distintos casados")

# variante generosa: insercao dispersa espelhada (posicao livre nos dois bracos)
R["M2c_insercao_dispersa"] = {}
for mu in [0.0, 0.05]:
    N = 50_000
    f1, f2 = founder_types(N, 3, "matched_distinct")
    m, arm1 = grow_pairs(N, f1, f2, mu=mu, insertion="random")
    R["M2c_insercao_dispersa"][f"k=3_distintos_mu={mu}"] = metrics(m, arm1,
        f"par espelhado inserido em posicao aleatoria (nao-tandem), mu={mu}")

# ---------- 7. B. jacchi 19/20 sob taxas rivais ----------
R["B_jacchi"] = {f"q={q}": {"p_ge_19_of_20_binomial": binom_tail(19, 20, q)}
                 for q in [round(Q_MATCH, 4), 0.6, 0.85, 0.91]}
R["B_jacchi"]["note"] = ("q=0.372 permutacao/iid; 0.85-0.91 faixa da media publicada do rival "
                         "(19-21/23). Especies aparentadas: nao e holdout independente.")

# ---------- 8. Desenho do proximo teste: mudancas de tipo espelhadas ----------
design = {}
for n in [10, 15, 20, 30]:
    for q_rival in [round(Q_MATCH, 3), 0.6]:
        thr = next(t for t in range(n + 1) if binom_tail(t, n, q_rival) < 0.01)
        design[f"n={n}_q_rival={q_rival}"] = {
            "threshold_mirrored_ge": thr,
            "alpha_under_rival": binom_tail(thr, n, q_rival),
            "power_if_code_q=0.9": binom_tail(thr, n, 0.9)}
R["desenho_mudancas_espelhadas"] = design
R["k_para_P23_publicado"] = {
    "p_all_23_rival_publicado_ate": 0.23,
    "k_fundadores_aleatorios_equivalente": log(0.23) / log(Q_MATCH),
    "note": "P(23/23)=23% com fundadores aleatorios exige k~1,5; k=1-2 nao gera 3 classes sem mutacao"}

os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
with open(os.path.join(HERE, "results", "results.json"), "w") as fh:
    json.dump(R, fh, indent=1, ensure_ascii=False)

# ---------- resumo ----------
def line(tag, d):
    print(f"{tag:46s} media={d['mean_matches']:5.2f}  P23={d['p_all_23'][0]:.4f}  "
          f"Pcont={d['p_counts_L1_le_4']:.3f}  Pconj={d['p_joint_23_and_counts_L1_le_4'][0]:.5f}  "
          f"runs={d['runs_mean']:5.2f}  P(runs>=10)={d['p_runs_ge_10']:.3f}")
print("q_match =", round(Q_MATCH, 4), "| perm media exata", R["reproducao"]["perm_mean_exact"],
      "| perm P23 exata %.2e" % R["reproducao"]["perm_p_all_23_exact"])
line("M0 permutacao", R["M0_permutacao"])
line("NC1 iid sem codigo", R["NC1_iid_sem_codigo"])
line("REF codigo ordem aleatoria", R["REF_codigo_ordem_aleatoria"])
for k, d in R["M1_fundadores_aleatorios"].items(): line(f"M1 fund. aleatorios {k}", d)
for k, d in R["M2_fundadores_casados"].items(): line(f"M2 fund. casados {k}", d)
for k, d in R["M3_bracos_independentes"].items(): line(f"M3 bracos indep. {k}", d)
for k, d in R["M4_blocos_espelhados"].items(): line(f"M4 blocos {k}", d)
for k, d in R["M2c_insercao_dispersa"].items(): line(f"M2c dispersa {k}", d)
for tag, d in [("REF codigo", R["REF_codigo_ordem_aleatoria"]),
               ("M2 k3dist mu.05", R["M2_fundadores_casados"]["k=3_distintos_mu=0.05"]),
               ("M4 bloco2-5", R["M4_blocos_espelhados"]["bloco2-5"]),
               ("M2c dispersa mu.05", R["M2c_insercao_dispersa"]["k=3_distintos_mu=0.05"])]:
    print(f"ORDEM {tag:20s} runs q05/q50/q95={d['runs_q05']:.0f}/{d['runs_q50_q95'][0]:.0f}/{d['runs_q50_q95'][1]:.0f} "
          f"P(10-18)={d['p_runs_10_18']:.3f} P(>=20)={d['p_runs_ge_20']:.3f} P(<=6)={d['p_runs_le_6']:.3f} "
          f"bigramas_distintos={d['distinct_bigrams_mean']:.2f} P(bigr<=6)={d['p_distinct_bigrams_le_6']:.3f}")
print("NC2 motivos real vs embaralhado:",
      {m: (v["real"], round(v["shuffled_mean"], 3)) for m, v in R["NC2_proteina_embaralhada"]["motifs"].items()})
print("B. jacchi P(>=19/20):", {k: ("%.2e" % v["p_ge_19_of_20_binomial"]) if isinstance(v, dict) else v
                                  for k, v in R["B_jacchi"].items()})
print("desenho mudancas espelhadas:", json.dumps(R["desenho_mudancas_espelhadas"], indent=1))
print("OK -> results/results.json")
