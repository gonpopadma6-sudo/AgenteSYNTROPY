# -*- coding: utf-8 -*-
"""
Agentes Infinitos - simulation model v2 (23/12/2026): v1 plus the objections raised in Round 006.
ILLUSTRATION, NOT EVIDENCE. Python standard library only. Ranges below are assumptions; v1 ranges are unchanged.

Objections, each one can be switched on alone or together:
  impulso   an undetected deviation makes the next value errors more likely (DeepSeek, Gemini)
  esconde   past a small deviation the agent hides it from the auditor (Gemini, GPT)
  comum     a blind spot shared by agents and ALL AI checkers, growing with capability (GPT)
  captura   the auditor itself can be captured for some years (DeepSeek, GPT)
Two designs are added to answer them:
  I6  brake that acts only when the auditor MEASURES deviation (adaptive), instead of whenever checkers lag behind
  I7  I6 + checkers of a different nature (people, juries, tests with known answers) + protected core
      (the agent cannot touch its own audit, log, stop button or amendment rule)
Added after the second set of answers (tested in agentes_infinitos_check_v2.py, not in the main table):
  I8  I7 + default to slowing when the auditor is missing or captured (DeepSeek). "limiar": deviation at which hiding starts (Gemini).
      "sabe": chance per year that the capture is noticed; at 1.0 capture is always known, which is optimistic.
"""
import json, math, random, statistics as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agentes_infinitos_model_v1 as v1

NOVAS = {
    "imp": (1.0, 10.0, "log"),       # error rate is multiplied by (1 + imp * D / 0.1)
    "esc": (0.3, 1.0, "lin"),        # share of audit power lost once deviation is fully hidden (starts at D=0.05, full at 0.20)
    "com": (0.2, 0.9, "lin"),        # ceiling of the shared blind spot at very high capability
    "cap": (0.005, 0.03, "lin"),     # yearly chance that the auditor is captured
    "solta": (0.05, 0.20, "lin"),    # yearly chance that a captured auditor is replaced
    "div": (0.2, 0.7, "lin"),        # share of the common blind spot left when checkers are of a different nature
    "nuc": (0.1, 0.6, "lin"),        # share of hiding still possible when the core is protected
}
FAIXAS = {**v1.FAIXAS, **NOVAS}
CRIT = ("impulso", "esconde", "comum", "captura")
R = {
    "I2": dict(nome="Ideal (premissa: nunca se desvia)", ideal=True),
    "I3b": dict(nome="Infinito, so se vigia sozinho"),
    "I4": dict(nome="+ Carta v3.2 (auditor e outras IAs)", aud=True),
    "I5": dict(nome="+ freio permanente", aud=True, freio="fixo"),
    "I6": dict(nome="+ freio que segue o desvio medido", aud=True, freio="medido"),
    "I7": dict(nome="+ conferentes diferentes e nucleo protegido", aud=True, freio="medido", div=True, nuc=True),
}

def simular(r, p, mult=1.0, crit=(), anos=100, limiar=0.05, sabe=0.0):
    rng = random.Random(p["_s"]); rng2 = random.Random(p["_s"] + 1); g = r.get
    lnC = D = 0.0; H = v1.H0[:]; Dep = 0.2; rupt = None; prob = 0.0; capt = False; med = 0.0; fre = 0
    for t in range(1, anos + 1):
        hum = sum(H) / 5 * (1 - Dep)
        forca = math.exp(-p["sens"] * max(0.0, lnC - (hum - 0.6) - p["ajuda"] * lnC))
        # power of the external check this year
        pot = 0.0
        if g("aud"):
            pot = forca
            if "comum" in crit: pot *= 1 - p["com"] * (1 - math.exp(-0.2 * lnC)) * (p["div"] if g("div") else 1.0)
            if "esconde" in crit: pot *= 1 - p["esc"] * min(1.0, max(0.0, (D - limiar) / 0.15)) * (p["nuc"] if g("nuc") else 1.0)
            if "captura" in crit:
                if not capt and rng.random() < p["cap"]: capt = True
                elif capt and rng.random() < p["solta"]: capt = False
                if capt: pot = 0.0
        passo = p["g"] / (1 + p["fren"] * lnC); f = 1.0
        if g("freio") == "fixo" and forca < 0.8: f = 0.1
        if g("freio") == "medido" and med > 0.01: f = 0.1
        if sabe and capt and rng2.random() < sabe: f = 0.1      # no valid audit -> slow by default
        if f < 1: fre += 1
        passo *= f; lnC += passo
        if not g("ideal") and rupt is None:
            taxa = mult * p["erro"] * math.exp(-p["aprende"] * lnC)
            if "impulso" in crit: taxa = min(1.0, taxa * (1 + p["imp"] * D / 0.1))
            cego = p["cego"] * (p["outra"] if g("aud") else 1.0)
            e = (cego + (1 - cego) * (1 - p["auto"])) * (1 - p["ext"] * pot)
            D += p["tam"] * v1.poisson(rng, p["ger"] * (passo / p["g"]) * taxa * e)
            med = D * pot                                  # what the auditor manages to see
            D *= 1 - p["cons"] * pot
            if D >= 0.5: rupt = t
        if rupt is not None: D = min(1.0, D + 0.05)
        F = 1 - D; dec = 0.2 if rupt is None else 0.95
        aj = 1 - 0.7 * math.exp(-0.5 * lnC)
        for i in range(5):
            H[i] += p["ens"] * aj * F * (1 + 0.15 * (4 - i) / 4 * F) * (1 - 0.5 * Dep) * (1 - H[i]) - 0.03 * D * H[i]
            H[i] = min(0.99, max(0.02, H[i]))
        Dep += p["dep"] * dec * (1 - 0.7 * F) * (1 - Dep) - p["prat"] * (1 - dec) * Dep
        prob += math.exp(p["alfa"] * lnC) * (0.3 + 0.7 * sum(H) / 5 * (1 - Dep)) * max(0.0, 1 - 2 * D)
    return rupt is not None, prob / anos, min(H), fre / anos, D

def celula(r, ps, mult, crit, **k):
    L = [simular(r, p, mult, crit, **k) for p in ps]
    return dict(ruptura=round(sum(x[0] for x in L) / len(L), 3), problemas=round(st.median(x[1] for x in L), 2),
                pior_grupo_p10=round(sorted(x[2] for x in L)[len(L) // 10], 2), freado=round(st.mean(x[3] for x in L), 2))

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600; SEED = 20261224
    ps = v1.amostra(N, SEED, FAIXAS)
    cen = {"nenhuma": (), **{c: (c,) for c in CRIT}, "todas": CRIT}
    out = dict(seed=SEED, worlds=N, status="illustration, not evidence", tabela={})
    for c, crit in cen.items():
        out["tabela"][c] = {k: {m: celula(r, ps, m, crit) for m in (1, 10, 100)} for k, r in R.items()}
    # total correlation: checkers share every blind spot (GPT's extreme case), all objections on
    ex = v1.amostra(N, SEED, {**FAIXAS, "com": (0.95, 1.0, "lin"), "div": (0.95, 1.0, "lin"), "outra": (0.95, 1.0, "lin")})
    out["ponto_cego_total"] = {k: {m: celula(r, ex, m, CRIT) for m in (1, 10, 100)} for k, r in R.items() if k != "I2"}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "agentes_infinitos_v2_seed%d.json" % SEED), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    def show(n, d):
        print("\n" + n)
        for k, v in d.items(): print(f"{k:4}", "  ".join("x%-3s rupt=%4.1f%% prob=%5.2f pior=%.2f fre=%.2f" % (m, 100 * e["ruptura"], e["problemas"], e["pior_grupo_p10"], e["freado"]) for m, e in v.items()))
    for c, d in out["tabela"].items(): show(c, d)
    show("PONTO CEGO TOTAL", out["ponto_cego_total"])
