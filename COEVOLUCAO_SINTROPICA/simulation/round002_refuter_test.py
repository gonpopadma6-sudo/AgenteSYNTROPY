# -*- coding: utf-8 -*-
"""Round 002: rerun model v0.3 with the REFUTERS' own priors and the regimes they proposed.

Gemini 4 Hydrogen (2026-12-17) priors: psi 0.35-0.65, rho_n 0.0..+0.3, mu 0.85-1.15, sigma 0.5-1.5,
  kappa 0.1-0.3x baseline (-> 0.03-0.27), capture/yr G2 0.3-1.0 %, G4 0.15-0.6 %.
GPT-6.2 (2026-12-17) point priors: psi 0.65, rho_n +0.10, mu 0.95, sigma 1.20, kappa 0.08;
  proposed regime G2+ (central AI that develops humans) and G6 (adaptive hybrid).
rho_n = 0 is excluded (CES undefined); positive rho_n means human and AI are substitutes on novel problems.
"""
import json, sys, statistics as st
import problem_solving_governance_model_v03 as M

R = dict(M.REGIMES)
R["G2_Tecnocracia_refuter"] = dict(M.REGIMES["G2_Tecnocracia"], cap=(0.003, 0.010))
R["G4_SYNTROPY_refuter"] = dict(M.REGIMES["G4_SYNTROPY"], cap=(0.0015, 0.006))
R["G2plus_central_que_desenvolve"] = dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.50,
    cap=(0.001, 0.02), eco=0.85, gcost=(0.01, 0.05), espaco=False,
    nome="G2+ IA central que desenvolve as pessoas (proposta do GPT-6.2)")
R["G6_hibrido_adaptativo"] = dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.60,
    cap=(0.0015, 0.006), eco=0.85, gcost=(0.015, 0.06), espaco=False,
    nome="G6 híbrido adaptativo: local descentralizado, global coordenado, direitos e auditoria (proposta do GPT-6.2)")

PRIORS = {
    "v0.3_original": {},
    "Gemini_faixas": dict(psi=(0.35, 0.65), rho_n=(0.01, 0.30), mu=(0.85, 1.15), sigma=(0.5, 1.5), kappa=(0.03, 0.27)),
    "GPT_pontos_com_faixa_estreita": dict(psi=(0.60, 0.70), rho_n=(0.05, 0.15), mu=(0.90, 1.00), sigma=(1.1, 1.3), kappa=(0.05, 0.11)),
}

def run(n=1000, seed=7002):
    out = {}
    for pn, mud in PRIORS.items():
        f = dict(M.FAIXAS); f.update(mud)
        ps = M.amostra(n, seed, f)
        fins = {k: [M.simular(r, p, p["_seed"])[-1] for p in ps] for k, r in R.items()}
        def rat(a, b, c):
            return {kk: round(vv, 3) for kk, vv in M.razao([x[c] for x in fins[a]], [x[c] for x in fins[b]]).items()}
        out[pn] = {
            "A_mediana": {k: round(st.median(x["A"] for x in v), 1) for k, v in fins.items()},
            "resolvidos_mediana": {k: round(st.median(x["resolvidos_acum"] for x in v), 1) for k, v in fins.items()},
            "potencial_mediana": {k: round(st.median(x["pot"] for x in v), 2) for k, v in fins.items()},
            "colapso": {k: round(sum(1 for x in v if x["colapsos"]) / n, 3) for k, v in fins.items()},
            "A_SYNTROPYref_vs_Mercado": rat("G4_SYNTROPY_refuter", "G0_Mercado", "A"),
            "A_SYNTROPYref_vs_Tecnocraciaref": rat("G4_SYNTROPY_refuter", "G2_Tecnocracia_refuter", "A"),
            "A_SYNTROPYref_vs_G2plus": rat("G4_SYNTROPY_refuter", "G2plus_central_que_desenvolve", "A"),
            "A_G6_vs_SYNTROPYref": rat("G6_hibrido_adaptativo", "G4_SYNTROPY_refuter", "A"),
            "resolvidos_SYNTROPYref_vs_Mercado": rat("G4_SYNTROPY_refuter", "G0_Mercado", "resolvidos_acum"),
            "resolvidos_SYNTROPYref_vs_G2plus": rat("G4_SYNTROPY_refuter", "G2plus_central_que_desenvolve", "resolvidos_acum"),
            "A_G2plus_vs_Mercado": rat("G2plus_central_que_desenvolve", "G0_Mercado", "A"),
        }
    return out

if __name__ == "__main__":
    r = run()
    json.dump(r, open(sys.argv[1] if len(sys.argv) > 1 else "round002_refuter_test.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
