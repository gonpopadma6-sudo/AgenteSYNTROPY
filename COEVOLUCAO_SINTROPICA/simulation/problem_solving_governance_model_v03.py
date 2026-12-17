# -*- coding: utf-8 -*-
"""
Syntropic Coevolution Model v0.3 — PROBLEMS, SOLUTIONS, AI and GOVERNANCE
Projeto SYNTROPY / Adao Pedro Albino — 17/12/2026
Extends v0.2 (syntropic_coevolution_model.py). Standard library only.

New in v0.3
  1. Problems are explicit. Every year problems ARISE from:
       (a) civilizational complexity      G_c = g0 * K^gamma * eco          (Tainter 1988)
       (b) question propagation           G_p = mu * (problems solved)      (Kant/Rescher; Popper)
           with mu >= 1 (AXIOM OF THE INFINITE FRONTIER, Adao 17/12/2026): every solution opens at
           least one new problem, so the stock of open problems never ends.
       (c) shocks (pandemics, disasters)  Poisson, all novel                 (Jones et al. 2008: 335 EID events 1940-2004)
  2. Three stocks of problems:
       PRESSING (cause harm if unsolved; drive collapse risk): known + novel
       FRONTIER (open questions opened by solutions; infinite; no harm, pure opportunity)
     Two classes of pressing problems:
       known (in-distribution): AI or humans can solve them
       novel (out-of-distribution): need human insight; AI and humans are complements (CES, rho_n<0)
  3. Solved novel problems become NEW DATA for the AI (closing the loop: problems are fuel).
  4. Unsolved backlog raises a collapse hazard (Tainter's diminishing returns); collapse destroys K, C, V, potential.
  5. Governance regimes from the SYNTROPY project are explicit (L0 agent per person, Human Root,
     Karma with Human Growth weight, HotStuff BFT consensus, Syntropic State / doughnut ceiling).

It does NOT predict the future. It shows what follows from declared assumptions and tests
thousands of assumption combinations (Monte Carlo). Unfavorable priors are audited in audit().
"""
import json, math, random, statistics as st

ANOS = 50
ANO0 = 2026

# ---------------------------------------------------------------- governance regimes
# alpha  : share of AI effort that DEVELOPS humans (Karma weight on Human Growth)
# rmax   : share of humanity reached by a dedicated L0 agent; tr: years to reach half
# agency : share of problems where humans stay in the loop (Human Root / "Raiz de Julgamento")
# resil  : resilience to collapse (redundancy, polycentric response)
# cap    : (lo, hi) yearly probability that the governance is captured (single point of failure)
# eco    : multiplier on complexity-generated problems (doughnut ceiling < 1, no ceiling > 1)
# gcost  : (lo, hi) share of compute spent on governance overhead (consensus, audits, privacy)
REGIMES = {
    "G0_Mercado":     dict(alpha=0.05, rmax=0.80, tr=8,  agency=0.30, resil=0.10, cap=(0, 0),
                           eco=1.20, gcost=(0.0, 0.0), espaco=False,
                           nome="Mercado de substituição: a IA resolve pelas pessoas, sem coordenação"),
    "G1_Atual":       dict(alpha=0.20, rmax=0.75, tr=10, agency=0.50, resil=0.20, cap=(0, 0),
                           eco=1.10, gcost=(0.005, 0.01), espaco=False,
                           nome="Tendência atual (mistura, governança fraca)"),
    "G2_Tecnocracia": dict(alpha=0.30, rmax=1.00, tr=8,  agency=0.15, resil=0.40, cap=(0.005, 0.03),
                           eco=1.00, gcost=(0.01, 0.02), espaco=False,
                           nome="Tecnocracia central de IA: uma IA decide por todos (eficiente, ponto único de falha)"),
    "G3_Elite":       dict(alpha=0.60, rmax=0.20, tr=10, agency=0.80, resil=0.30, cap=(0.0002, 0.002),
                           eco=1.00, gcost=(0.02, 0.10), espaco=False,
                           nome="SYNTROPY só para 20% (elite)"),
    "G4_SYNTROPY":    dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.50, cap=(0.0002, 0.002),
                           eco=0.85, gcost=(0.02, 0.10), espaco=False,
                           nome="SYNTROPY policêntrico: L0 para cada pessoa, Raiz Humana, Karma, BFT, Estado Sintrópico"),
    "G5_SYNTROPY_Espaco": dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.50, cap=(0.0002, 0.002),
                           eco=0.85, gcost=(0.02, 0.10), espaco=True,
                           nome="SYNTROPY + humanos fora da Terra (a partir de 2045)"),
}

# ---------------------------------------------------------------- uncertainty ranges
FAIXAS = {
    # --- from v0.2 (human development and AI data) ---
    "s0":     (0.15, 0.35),  # potential realized today (Bell/Chetty "lost Einsteins")
    "eta":    (0.04, 0.15),  # yearly tutoring gain (World Bank Nigeria 0.23 SD in 6 weeks)
    "delta":  (0.01, 0.06),  # yearly atrophy under substitution (Kosmyna et al. 2025)
    "homog":  (0.10, 0.45),  # diversity loss under substitutive use (Doshi & Hauser 2024)
    "lam":    (0.20, 0.60),  # weight of breadth of participation (Hong & Page 2004; Woolley 2010)
    "sigma":  (0.02, 0.30),  # novelty the AI generates alone
    "kappa":  (0.30, 0.90),  # collapse penalty when synthetic data dominates (Shumailov 2024)
    "rho":    (-2.0, -0.5),  # compute x data complementarity
    "beta":   (0.5, 2.0),    # ideas get harder to find (Bloom et al. 2020: research productivity -5%/yr)
    "custo":  (0.00, 0.30),  # compute diverted to teaching humans
    "eps":    (0.10, 0.60),  # off-world novelty bonus
    # --- new in v0.3 (problems) ---
    "gamma":  (0.8, 1.4),    # elasticity of problem generation to complexity (Tainter); unbounded growth
    "mu":     (1.0, 1.6),    # frontier problems opened per problem solved (Rescher); >=1 -> infinite frontier
    "nu":     (0.20, 0.50),  # share of new problems that are novel (out of distribution)
    "rho_n":  (-1.5, -0.2),  # human x AI complementarity on novel problems (<0: complements)
    "psi":    (0.05, 0.40),  # share of AI capacity that solves novel problems ALONE (Erdos 2025-26 cases)
    "theta":  (0.4, 0.9),    # elasticity of AI problem-solving to capability A
    "amp":    (0.1, 0.6),    # how much an L0 agent amplifies a human solver (Vaccaro 2024; Dell'Acqua 2023)
    "chi":    (0.005, 0.03), # collapse hazard per unit of excess stress (Tainter, Bardi 2019)
    "pshock": (0.05, 0.20),  # yearly probability of a large shock (pandemic-scale)
}

def sortear(rng, faixas=FAIXAS):
    return {k: rng.uniform(a, b) for k, (a, b) in faixas.items()}

def ces(x, y, rho, w=0.5):
    x = max(x, 1e-9); y = max(y, 1e-9)
    return (w * x ** rho + (1 - w) * y ** rho) ** (1.0 / rho)

def resolver(P, S):
    """Matching function: capacity S spread over stock P. Saturates at P."""
    if P <= 1e-12: return 0.0
    return P * (1 - math.exp(-S / P))

def simular(reg, p, seed, alpha_override=None, rmax_override=None, sigma_override=None, anos=ANOS):
    rng = random.Random(seed)              # same shocks for every regime (paired comparison)
    alpha = reg["alpha"] if alpha_override is None else alpha_override
    rmax = reg["rmax"] if rmax_override is None else rmax_override
    sigma = p["sigma"] if sigma_override is None else sigma_override
    agency0 = reg["agency"]; agency = agency0
    gcost = reg["gcost"][0] + (reg["gcost"][1] - reg["gcost"][0]) * p["_u_gcost"]
    pcap = reg["cap"][0] + (reg["cap"][1] - reg["cap"][0]) * p["_u_cap"]
    capturado = False
    homog = p["homog"]
    s_r = s0 = p["s0"]
    C = V = A = K = 1.0
    nu = p["nu"]
    g0 = 0.5
    Pk, Pn = 3.0 * (1 - nu), 5.0 * nu      # initial pressing backlog (years of generation)
    F = 10.0                               # open frontier questions
    H0 = sn0 = psi0 = None
    colapsos = 0; resolvidos_acum = 0.0; gerados_acum = 0.0; ultimo = 0.0
    serie = []
    for t in range(anos + 1):
        # ---------- capture of the governance (single point of failure) ----------
        if not capturado and pcap > 0 and rng.random() < pcap:
            capturado = True
            alpha = min(alpha, 0.05); agency = 0.10; homog = min(0.9, homog * 1.5)
        N = 8.2 + 1.5 * (1 - math.exp(-t / 25.0))
        r = rmax * (1 - math.exp(-t * math.log(2) / reg["tr"]))
        u = min(1.0, 0.3 + 0.7 * (1 - math.exp(-t / 8.0)))
        # ---------- AI -> human ----------
        eta_ef = p["eta"] * min(3.0, A ** 0.15)
        s_r += alpha * eta_ef * (1 - s_r) - (1 - alpha) * p["delta"] * u * s_r
        s_r = max(0.01, min(0.99, s_r))
        pot = r * s_r + (1 - r) * s0
        diversidade = max(0.05, 1 - homog * u * (1 - alpha))
        amplitude = (r * s_r + (1 - r) * s0 * 0.3) / s0
        espaco = 1.0
        if reg["espaco"] and t >= 19:
            espaco = 1 + p["eps"] * min(1.0, (t - 19) / 31.0)
        H = N * pot * diversidade * max(0.05, amplitude) ** p["lam"] * espaco
        if H0 is None: H0 = H
        # ---------- problem solving capacity ----------
        eng = (0.3 + 0.7 * agency) / (0.3 + 0.7 * 0.5)            # humans in the loop (1 = today's mix)
        Sh = 0.55 * (N / 8.2) * (pot / s0) * diversidade * eng * espaco
        Sh *= 1 + p["amp"] * r * alpha * math.log10(1 + A)          # L0 agent amplifies the human solver
        Sa = 0.35 * A ** p["theta"]
        Sk = Sa + Sh
        Sn = ces(Sh, Sa, p["rho_n"]) + p["psi"] * Sa
        # ---------- problems arise ----------
        Gc = g0 * K ** p["gamma"] * reg["eco"]
        choque = 0.0
        if rng.random() < p["pshock"] * K ** 0.3:
            choque = g0 * rng.uniform(0.2, 1.0)
        Gp = p["mu"] * ultimo                                        # every solution opens new questions
        Gk = (1 - nu) * Gc
        Gn = nu * Gc + choque
        if espaco > 1: Gn *= espaco; Gp *= espaco                    # new worlds, new problems
        Pk += Gk; Pn += Gn; F += Gp
        sk = resolver(Pk, Sk); sn = resolver(Pn, Sn)
        sf = resolver(F, max(0.0, Sn - sn) + 0.2 * Sn)               # leftover + curiosity goes to the frontier
        Pk -= sk; Pn -= sn; F -= sf
        ultimo = sk + sn + sf
        resolvidos_acum += ultimo; gerados_acum += Gk + Gn + Gp
        if sn0 is None: sn0 = sn + sf
        estresse = (Pk + Pn) / max(1e-9, sk + sn)                    # only PRESSING problems cause stress
        if psi0 is None: psi0 = estresse
        # ---------- collapse (Tainter) ----------
        excesso = max(0.0, estresse / psi0 - 1.5)
        if rng.random() < p["chi"] * excesso * (1 - reg["resil"]) + 0.002 * (1 - reg["resil"]):
            colapsos += 1
            K *= 0.75; C *= 0.7; V *= 0.9; s_r *= 0.85; s0 *= 0.9
        # ---------- human -> data; solved novel problems are fuel ----------
        Qh = 0.06 * (0.5 * H / H0 + 0.5 * (sn + sf) / sn0)
        Qs = sigma * A ** 0.5
        phi = Qs / (Qs + Qh)
        V += Qh + Qs * (1 - p["kappa"] * phi)
        C *= 1 + 0.9 * math.exp(-t / 12.0) + 0.05
        A = ces(C * (1 - p["custo"] * alpha - gcost), V, p["rho"])
        # ---------- knowledge grows from solved problems (ideas get harder) ----------
        K += 0.04 * (0.3 * sk + sn + sf) / g0 * K ** (1 - p["beta"]) * 0.5 + 0.02 * (A ** 0.3) * (H / H0) ** 0.5 * K ** (1 - p["beta"])
        serie.append(dict(ano=ANO0 + t, A=A, pot=pot, K=K, gerados=Gk + Gn + Gp, resolvidos=ultimo,
                          backlog=Pk + Pn, fronteira=F, urgentes_gerados=Gk + Gn, urgentes_resolvidos=sk + sn, estresse=estresse / psi0,
                          Sh=Sh, Sa=Sa))
    fim = serie[-1]
    fim.update(colapsos=colapsos, resolvidos_acum=resolvidos_acum, gerados_acum=gerados_acum,
               capturado=capturado)
    return serie

def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)

def amostra(n, seed, faixas=FAIXAS):
    rng = random.Random(seed)
    ps = []
    for i in range(n):
        p = sortear(rng, faixas); p["_u_gcost"] = rng.random(); p["_u_cap"] = rng.random()
        p["_seed"] = rng.randrange(10 ** 9); ps.append(p)
    return ps

def razao(xs, ys):
    rs = [x / y for x, y in zip(xs, ys)]
    return {"mediana": st.median(rs), "p10": pct(rs, .1), "p90": pct(rs, .9),
            "prob_maior": sum(1 for x in rs if x > 1) / len(rs)}

def main(n=3000, seed=20261217):
    params = amostra(n, seed)
    res = {"versao": "0.3", "n": n, "seed": seed, "faixas": FAIXAS,
           "regimes": {k: {kk: vv for kk, vv in v.items()} for k, v in REGIMES.items()}, "resultados": {}}
    fins = {}
    for key, reg in REGIMES.items():
        F = [simular(reg, p, p["_seed"]) for p in params]
        fins[key] = F
        ult = [s[-1] for s in F]
        def m(c): return st.median([x[c] for x in ult])
        traj = lambda c, f=lambda v: v: [st.median([f(s[t][c]) for s in F]) for t in range(ANOS + 1)]
        res["resultados"][key] = {
            "nome": reg["nome"],
            "A_2076_mediana": m("A"), "A_p10": pct([x["A"] for x in ult], .1), "A_p90": pct([x["A"] for x in ult], .9),
            "potencial_2076": m("pot"), "K_2076": m("K"),
            "problemas_gerados_ano_2076": m("gerados"), "problemas_resolvidos_ano_2076": m("resolvidos"),
            "backlog_2076": m("backlog"), "fronteira_2076": m("fronteira"),
            "urgentes_gerados_ano_2076": m("urgentes_gerados"), "urgentes_resolvidos_ano_2076": m("urgentes_resolvidos"),
            "fronteira_por_ano": traj("fronteira"), "estresse_2076": m("estresse"),
            "resolvidos_acumulados": m("resolvidos_acum"), "gerados_acumulados": m("gerados_acum"),
            "taxa_resolucao": st.median([x["resolvidos_acum"] / x["gerados_acum"] for x in ult]),
                        "prob_pelo_menos_1_colapso": sum(1 for x in ult if x["colapsos"] > 0) / n,
            "prob_captura": sum(1 for x in ult if x["capturado"]) / n,
            "Sh_2076": m("Sh"), "Sa_2076": m("Sa"),
            "logA_por_ano": traj("A", lambda v: math.log10(v)),
            "gerados_por_ano": traj("gerados"), "resolvidos_por_ano": traj("resolvidos"),
            "pot_por_ano": traj("pot"),
        }
    get = lambda k, c: [s[-1][c] for s in fins[k]]
    res["comparacoes"] = {
        "SYNTROPY_vs_Mercado_A": razao(get("G4_SYNTROPY", "A"), get("G0_Mercado", "A")),
        "SYNTROPY_vs_Atual_A": razao(get("G4_SYNTROPY", "A"), get("G1_Atual", "A")),
        "SYNTROPY_vs_Tecnocracia_A": razao(get("G4_SYNTROPY", "A"), get("G2_Tecnocracia", "A")),
        "SYNTROPY_vs_Elite_A": razao(get("G4_SYNTROPY", "A"), get("G3_Elite", "A")),
        "Espaco_vs_SYNTROPY_A": razao(get("G5_SYNTROPY_Espaco", "A"), get("G4_SYNTROPY", "A")),
        "SYNTROPY_vs_Mercado_resolvidos": razao(get("G4_SYNTROPY", "resolvidos_acum"), get("G0_Mercado", "resolvidos_acum")),
        "SYNTROPY_vs_Tecnocracia_resolvidos": razao(get("G4_SYNTROPY", "resolvidos_acum"), get("G2_Tecnocracia", "resolvidos_acum")),
    }
    # ---------- dose-response: reach of L0 agents ----------
    sub = params[:800]
    base_A = [simular(REGIMES["G0_Mercado"], p, p["_seed"])[-1]["A"] for p in sub]
    curva = []
    for rmax in [i / 10 for i in range(11)]:
        Ar = [simular(REGIMES["G4_SYNTROPY"], p, p["_seed"], rmax_override=rmax)[-1]["A"] for p in sub]
        rr = razao(Ar, base_A)
        curva.append({"alcance": rmax, "ganho_vs_mercado": rr["mediana"], "p10": rr["p10"], "p90": rr["p90"]})
    res["dose_resposta_alcance"] = curva
    # ---------- Karma design: weight on Human Growth (alpha) ----------
    karma = []
    for w in [i / 10 for i in range(11)]:
        Ar = [simular(REGIMES["G4_SYNTROPY"], p, p["_seed"], alpha_override=w)[-1] for p in sub]
        rr = razao([x["A"] for x in Ar], base_A)
        karma.append({"peso_HG": w, "ganho_A_vs_mercado": rr["mediana"],
                      "potencial_2076": st.median([x["pot"] for x in Ar]),
                      "resolvidos_acum": st.median([x["resolvidos_acum"] for x in Ar])})
    res["karma_peso_crescimento_humano"] = karma
    # ---------- where it breaks: sigma ----------
    lim = []
    for sg in [0.02, 0.1, 0.4, 1.6, 3.2]:
        a = [simular(REGIMES["G4_SYNTROPY"], p, p["_seed"], sigma_override=sg)[-1]["A"] for p in sub]
        b = [simular(REGIMES["G0_Mercado"], p, p["_seed"], sigma_override=sg)[-1]["A"] for p in sub]
        rr = razao(a, b)
        lim.append({"sigma": sg, "ganho_mediana": rr["mediana"], "prob_SYNTROPY_melhor": rr["prob_maior"]})
    res["sensibilidade_sigma"] = lim
    res["auditoria"] = audit()
    return res

def audit(n=1000, seed=7001):
    """Unfavorable priors, one family at a time and all together (as in Round 001)."""
    casos = {
        "D1_IA_resolve_novos_sozinha": dict(psi=(0.40, 0.80), rho_n=(-0.3, -0.05)),
        "D2_ensinar_caro_governanca_cara": dict(custo=(0.20, 0.40), eta=(0.02, 0.06)),
        "D3_fronteira_lenta": dict(mu=(1.0, 1.1), gamma=(0.5, 0.8)),
        "D4_pior_caso_conjunto": dict(psi=(0.40, 0.80), rho_n=(-0.3, -0.05), custo=(0.20, 0.40),
                                      eta=(0.02, 0.06), sigma=(0.20, 0.60), kappa=(0.10, 0.40),
                                      rho=(-0.25, -0.05), mu=(1.0, 1.1)),
    }
    out = {}
    for nome, mud in casos.items():
        f = dict(FAIXAS); f.update(mud)
        ps = amostra(n, seed, f)
        a = [simular(REGIMES["G4_SYNTROPY"], p, p["_seed"])[-1] for p in ps]
        b = [simular(REGIMES["G0_Mercado"], p, p["_seed"])[-1] for p in ps]
        c = [simular(REGIMES["G2_Tecnocracia"], p, p["_seed"])[-1] for p in ps]
        out[nome] = {"faixas_alteradas": mud,
                     "A_SYNTROPY_vs_Mercado": razao([x["A"] for x in a], [x["A"] for x in b]),
                     "A_SYNTROPY_vs_Tecnocracia": razao([x["A"] for x in a], [x["A"] for x in c]),
                     "resolvidos_SYNTROPY_vs_Mercado": razao([x["resolvidos_acum"] for x in a], [x["resolvidos_acum"] for x in b]),
                     "colapso_SYNTROPY": sum(1 for x in a if x["colapsos"]) / n,
                     "colapso_Mercado": sum(1 for x in b if x["colapsos"]) / n}
    return out

if __name__ == "__main__":
    import sys
    r = main()
    with open(sys.argv[1] if len(sys.argv) > 1 else "results_v03_seed20261217.json", "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    for k, v in r["resultados"].items():
        print(f"{k:20s} A={v['A_2076_mediana']:7.1f} [{v['A_p10']:.1f}-{v['A_p90']:.1f}] pot={v['potencial_2076']:.2f} "
              f"K={v['K_2076']:.1f} ger={v['problemas_gerados_ano_2076']:.2f} res={v['problemas_resolvidos_ano_2076']:.2f} "
              f"taxa={v['taxa_resolucao']:.2f} estr={v['estresse_2076']:.2f} col={v['prob_pelo_menos_1_colapso']:.2f} cap={v['prob_captura']:.2f}")
    print(json.dumps(r["comparacoes"], indent=1))
    for c in r["dose_resposta_alcance"]: print(c)
    for c in r["karma_peso_crescimento_humano"]: print(c)
    for c in r["sensibilidade_sigma"]: print(c)
    print(json.dumps(r["auditoria"], indent=1))
