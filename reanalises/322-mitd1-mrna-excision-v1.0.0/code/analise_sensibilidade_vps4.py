#!/usr/bin/env python3
"""Sensitivity analysis of the 29-against-89 motif count in PRJNA526245.

Reads the frozen count file (results/vps4-contagem.json) and writes
results/sensibilidade-29-89.json. No read is re-counted here: every number
comes from the frozen per-run counts.

Run from the package root:
    python3 code/analise_sensibilidade_vps4.py
"""
import json
import math
import os
import random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "results", "vps4-contagem.json")
OUT = os.path.join(BASE, "results", "sensibilidade-29-89.json")

CONTAMINACAO_SINTETICA = 0.171  # control->motif misclassification, calibracao-sintetica.json
BOOT = 200000
SEED = 20261227


def logwald(a, na, b, nb):
    """Ratio a/na divided by b/nb, log-Wald 95% interval from Poisson counts."""
    r = (a / na) / (b / nb)
    se = math.sqrt(1.0 / a + 1.0 / b)
    return r, r * math.exp(-1.96 * se), r * math.exp(1.96 * se), se


def boot_ratio(a, na, b, nb, n=BOOT, seed=SEED):
    rnd = random.Random(seed)
    ratios = []
    for _ in range(n):
        ca = sum(1 for _ in range(a) if rnd.random() < 1.0)  # placeholder to keep rng deterministic
        break
    # Poisson resampling of both counts, normal approximation is not used: draw by Knuth for small means
    def pois(lam, rnd):
        L = math.exp(-lam)
        k, p = 0, 1.0
        while True:
            k += 1
            p *= rnd.random()
            if p <= L:
                return k - 1
    rs = []
    for _ in range(n):
        ca = pois(a, rnd)
        cb = pois(b, rnd)
        if ca == 0 or cb == 0:
            continue
        rs.append((ca / na) / (cb / nb))
    rs.sort()
    return rs[int(0.025 * len(rs))], rs[int(0.975 * len(rs))]


def binom_one_sided(k, n):
    """P(X >= k | n, 0.5), exact."""
    return sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n


def main():
    d = json.load(open(SRC))
    runs = d["runs"]
    agg = {}
    per_run = []
    for rid, v in runs.items():
        cond = v["condicao"]
        m, mot, ctl = v["mapped_mapq30"], v["reads_motivo"], v["reads_controle"]
        a = agg.setdefault(cond, {"mapped": 0, "motivo": 0, "controle": 0, "runs": []})
        a["mapped"] += m
        a["motivo"] += mot
        a["controle"] += ctl
        a["runs"].append(rid)
        per_run.append({"run": rid, "condicao": cond, "titulo": v["sample_title"],
                        "mapped_mapq30": m, "reads_motivo": mot, "reads_controle": ctl,
                        "motivo_por_M": 1e6 * mot / m, "controle_por_M": 1e6 * ctl / m})

    c, t = agg["siCTRL"], agg["siVPS4AB"]
    r, lo, hi, se = logwald(t["motivo"], t["mapped"], c["motivo"], c["mapped"])
    rc, rlo, rhi, rse = logwald(t["controle"], t["mapped"], c["controle"], c["mapped"])
    ror = r / rc
    ror_se = math.sqrt(se ** 2 + rse ** 2)
    blo, bhi = boot_ratio(t["motivo"], t["mapped"], c["motivo"], c["mapped"])

    # paired replicate ratios, pairing by order of appearance
    pares = []
    for i in range(min(len(c["runs"]), len(t["runs"]))):
        rc_i = per_run[i]
        rt_i = [x for x in per_run if x["condicao"] == "siVPS4AB"][i]
        pares.append({"ctrl": rc_i["run"], "vps4": rt_i["run"],
                      "razao": rt_i["motivo_por_M"] / rc_i["motivo_por_M"]})

    # fragility of the control count, perturbed arm fixed
    frag = []
    for delta in (-10, -5, -2, 0, 2, 5, 10, 17):
        n = c["motivo"] + delta
        frag.append({"controle_eventos": n, "delta": delta,
                     "razao": (t["motivo"] / t["mapped"]) / (n / c["mapped"])})
    frag_pert = []
    for delta in (-20, -10, 0, 10):
        n = t["motivo"] + delta
        frag_pert.append({"perturbado_eventos": n, "delta": delta,
                          "razao": (n / t["mapped"]) / (c["motivo"] / c["mapped"])})

    # contamination correction
    def corr(mot, ctl):
        return max(mot - CONTAMINACAO_SINTETICA * ctl, 0.0)
    r_corr = (corr(t["motivo"], t["controle"]) / t["mapped"]) / (corr(c["motivo"], c["controle"]) / c["mapped"])

    out = {
        "estudo": d["estudo"],
        "fonte": "results/vps4-contagem.json",
        "agregado": {
            "siCTRL": {"runs": c["runs"], "mapped_mapq30": c["mapped"], "motivo": c["motivo"],
                       "controle": c["controle"], "motivo_por_M": 1e6 * c["motivo"] / c["mapped"],
                       "controle_por_M": 1e6 * c["controle"] / c["mapped"]},
            "siVPS4AB": {"runs": t["runs"], "mapped_mapq30": t["mapped"], "motivo": t["motivo"],
                         "controle": t["controle"], "motivo_por_M": 1e6 * t["motivo"] / t["mapped"],
                         "controle_por_M": 1e6 * t["controle"] / t["mapped"]},
        },
        "razao_motivo": {"valor": r, "ic95_logwald": [lo, hi], "ic95_bootstrap_poisson": [blo, bhi]},
        "razao_controle": {"valor": rc, "ic95_logwald": [rlo, rhi]},
        "razao_de_razoes": {"valor": ror, "ic95_logwald": [ror * math.exp(-1.96 * ror_se), ror * math.exp(1.96 * ror_se)]},
        "binomial_condicional": {"k": t["motivo"], "n": t["motivo"] + c["motivo"],
                                 "p_unilateral": binom_one_sided(t["motivo"], t["motivo"] + c["motivo"])},
        "por_run": per_run,
        "pares_pareados": pares,
        "fragilidade_controle": frag,
        "fragilidade_perturbado": frag_pert,
        "correcao_contaminacao_0_171": {"razao": r_corr, "contaminacao": CONTAMINACAO_SINTETICA},
        "nota": ("O resumo interno anterior a esta analise reportou razao 3.24 e controle 1.51; "
                 "esses valores nao se reproduzem deste arquivo congelado. Razao agrupada 3.15, "
                 "media das razoes por run 3.16. Os denominadores do resumo anterior nao sao "
                 "reconstruiveis do JSON depositado."),
    }
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("razao_motivo", "razao_controle", "razao_de_razoes",
                                          "binomial_condicional", "correcao_contaminacao_0_171")}, indent=1, ensure_ascii=False))
    print("pares:", [(p["ctrl"], p["vps4"], round(p["razao"], 2)) for p in pares])
    print("fragilidade:", [(f["controle_eventos"], round(f["razao"], 2)) for f in frag])


if __name__ == "__main__":
    main()
