# -*- coding: utf-8 -*-
"""
Syntropic Coevolution Model v0.4 — domains, verifiability, fair governance competitors
Projeto SYNTROPY / Adao Pedro Albino — 17/12/2026. Standard library only.

Implements the 8 changes approved in Conference Round 002 (Gemini 4 Hydrogen, GPT-6.2):
 1. A-infinity -> hypothesis H-infinity: frontier propagation mu by domain, may be < 1.
 2. psi (AI solves novel alone), rho_n (human x AI complementarity) and mu by DOMAIN and VERIFIABILITY
    (starting medians from GPT-6.2's table). A single "AI autonomy" axis z in [0,1] shifts every domain
    from strong complementarity (z=0) to strong AI autonomy (z=1); sigma rises and kappa falls with z.
 3. Fair competitors: G2+ (central AI that develops humans) and G6 (adaptive hybrid). SYNTROPY v0.4 IS the
    hybrid: L0 agent per person locally, L2 coordination globally, rights, audits, Social Guardians.
    Capture-risk ranges overlap (GPT-6.2 priors) and capture can be recovered from.
 4. Developing humans is charged against the AI's direct solving time (tau), not only compute.
 5. Crisis latency for polycentric regimes; capture recovery; correlated shocks.
 6. Problems weighted by importance (V = sum w_d * solved_d); human welfare (potential, autonomy)
    reported separately from AI capability.
 7. Returns to reach may be diminishing or increasing (r^omega).
 8. Common random numbers across regimes; results stratified by z; reproducible seed.
"""
import json, math, random, statistics as st, sys

ANOS = 50
ANO0 = 2026

# name: (generation share, importance w, verifiability v, psi, rho_n, mu)   medians per GPT-6.2 (Round 002)
DOMINIOS = {
    "matematica":        (0.05, 1.0, 1.0, 0.90,  0.60, 1.40),
    "computacao":        (0.10, 1.0, 1.0, 0.90,  0.50, 1.30),
    "engenharia":        (0.12, 1.5, 0.8, 0.80,  0.30, 1.00),
    "fisica":            (0.05, 1.0, 0.8, 0.75,  0.20, 1.20),
    "medicina":          (0.15, 3.0, 0.6, 0.60, -0.20, 0.90),
    "ecologia":          (0.12, 3.0, 0.4, 0.50, -0.30, 1.10),
    "educacao":          (0.10, 2.0, 0.3, 0.40, -0.60, 0.80),
    "governanca_social": (0.10, 3.0, 0.2, 0.35, -0.70, 1.00),
    "arte_cultura":      (0.08, 2.0, 0.1, 0.50, -0.50, 1.40),
    "desenvolvimento_pessoal": (0.13, 3.0, 0.1, 0.20, -1.00, 0.90),
}

# alpha, rmax, tr, agency, resil, cap(lo,hi)/yr, rec = yearly recovery after capture, eco, gcost(lo,hi), lat(lo,hi)
REGIMES = {
    "G0_Mercado":      dict(alpha=0.05, rmax=0.80, tr=8,  agency=0.30, resil=0.10, cap=(0.001, 0.03), rec=0.02,
                            eco=1.20, gcost=(0.0, 0.0),    lat=(0.0, 0.0),   espaco=False,
                            nome="Mercado de substituição"),
    "G1_Atual":        dict(alpha=0.20, rmax=0.75, tr=10, agency=0.50, resil=0.20, cap=(0.001, 0.03), rec=0.03,
                            eco=1.10, gcost=(0.005, 0.01), lat=(0.02, 0.08), espaco=False,
                            nome="Tendência atual"),
    "G2_Tecnocracia":  dict(alpha=0.30, rmax=1.00, tr=8,  agency=0.15, resil=0.40, cap=(0.001, 0.03), rec=0.01,
                            eco=1.00, gcost=(0.01, 0.02),  lat=(0.0, 0.0),   espaco=False,
                            nome="IA central que decide por todos"),
    "G2plus_Central_que_desenvolve": dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.50, cap=(0.001, 0.02), rec=0.02,
                            eco=0.85, gcost=(0.01, 0.05),  lat=(0.0, 0.03),  espaco=False,
                            nome="IA central que desenvolve as pessoas (G2+, proposta do GPT-6.2)"),
    "G4_Policentrico_puro": dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.50, cap=(0.0002, 0.02), rec=0.08,
                            eco=0.85, gcost=(0.02, 0.10),  lat=(0.10, 0.30), espaco=False,
                            nome="SYNTROPY v0.3 policêntrico puro"),
    "G6_SYNTROPY_Hibrido": dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.60, cap=(0.0002, 0.02), rec=0.10,
                            eco=0.85, gcost=(0.015, 0.06), lat=(0.03, 0.10), espaco=False,
                            nome="SYNTROPY v0.4 híbrido: L0 local, L2 coordenação global, direitos, auditoria, Guardiões"),
    "G7_Hibrido_Espaco": dict(alpha=0.60, rmax=1.00, tr=12, agency=0.80, resil=0.60, cap=(0.0002, 0.02), rec=0.10,
                            eco=0.85, gcost=(0.015, 0.06), lat=(0.03, 0.10), espaco=True,
                            nome="SYNTROPY v0.4 híbrido + humanos fora da Terra"),
}
SUBSTITUTOS = ["G0_Mercado", "G1_Atual", "G2_Tecnocracia"]   # regimes that do not prioritize human development

FAIXAS = {
    "z":      (0.0, 1.0),    # AI autonomy axis: 0 = strong complementarity (v0.3), ~0.6 = refuters' medians, 1 = AI-autonomous
    "s0":     (0.15, 0.35), "eta": (0.04, 0.15), "delta": (0.01, 0.06), "homog": (0.10, 0.45),
    "lam":    (0.20, 0.60), "rho": (-2.0, -0.05), "beta": (0.5, 2.0), "custo": (0.0, 0.30),
    "tau":    (0.10, 0.50),  # share of the AI's direct solving time spent per unit of alpha (Round 002, change 4)
    "omega":  (0.6, 1.4),    # returns to reach (Round 002, change 7)
    "gamma":  (0.5, 1.3), "theta": (0.4, 0.9), "amp": (0.1, 0.6), "chi": (0.005, 0.03),
    "pshock": (0.05, 0.20), "eps": (0.10, 0.60), "dispersao": (0.0, 1.0),
}

def ces(x, y, rho, w=0.5):
    x = max(x, 1e-12); y = max(y, 1e-12)
    if abs(rho) < 1e-6: return x ** w * y ** (1 - w)
    m = max(x, y); x, y = x / m, y / m                     # normalize to avoid under/overflow
    return m * (w * x ** rho + (1 - w) * y ** rho) ** (1.0 / rho)

def resolver(P, S):
    if P <= 1e-12: return 0.0
    return P * (1 - math.exp(-S / P))

def amostra(n, seed, faixas=FAIXAS):
    rng = random.Random(seed); ps = []
    for _ in range(n):
        p = {k: rng.uniform(a, b) for k, (a, b) in faixas.items()}
        z, d = p["z"], p["dispersao"]
        # domain parameters around the medians, shifted by the autonomy axis z (z=0.6 ~ GPT-6.2 medians)
        p["dom"] = {}
        for nome, (g, w, v, psi, rn, mu) in DOMINIOS.items():
            psi_d = min(0.98, max(0.02, psi * (0.35 + 1.08 * z) + rng.gauss(0, 0.05 * d)))
            rn_d = rn + (-0.9 + 1.5 * z) * (0.5 + 0.5 * v) + rng.gauss(0, 0.1 * d)
            rn_d = max(-2.0, min(0.9, rn_d))
            mu_d = max(0.5, mu + rng.gauss(0, 0.15 * d))
            p["dom"][nome] = (g, w, v, psi_d, rn_d, mu_d)
        vmed = sum(g * v for g, w, v, *_ in DOMINIOS.values())
        p["sigma"] = 0.02 + z * 1.4 * vmed * rng.uniform(0.6, 1.4)      # AI self-novelty grows with autonomy and verifiability
        p["kappa"] = max(0.02, 0.9 - 0.85 * z * rng.uniform(0.7, 1.0))  # collapse penalty falls with verified learning
        p["_u"] = [rng.random() for _ in range(3)]; p["_seed"] = rng.randrange(10 ** 9)
        ps.append(p)
    return ps

def simular(reg, p, alpha_override=None, rmax_override=None, anos=ANOS):
    rng = random.Random(p["_seed"])
    alpha0 = reg["alpha"] if alpha_override is None else alpha_override
    rmax = reg["rmax"] if rmax_override is None else rmax_override
    alpha, agency0 = alpha0, reg["agency"]; agency = agency0
    gcost = reg["gcost"][0] + (reg["gcost"][1] - reg["gcost"][0]) * p["_u"][0]
    pcap = reg["cap"][0] + (reg["cap"][1] - reg["cap"][0]) * p["_u"][1]
    lat = reg["lat"][0] + (reg["lat"][1] - reg["lat"][0]) * p["_u"][2]
    capturado = False; anos_capturado = 0; capturas = 0
    homog = p["homog"]
    s_r = s0 = p["s0"]
    C = Vd = A = K = 1.0
    g0 = 0.5
    P = {d: 4.0 * g for d, (g, *_r) in p["dom"].items()}     # pressing stocks
    F = {d: 10.0 * g for d, (g, *_r) in p["dom"].items()}    # frontier stocks
    H0 = sn0 = st0 = None
    ultimo = {d: 0.0 for d in P}
    colapsos = 0; valor_acum = 0.0; resolvidos_acum = 0.0; autonomia_acum = 0.0
    for t in range(anos + 1):
        # capture and recovery
        if not capturado and rng.random() < pcap:
            capturado = True; capturas += 1
            alpha = min(alpha0, 0.05); agency = 0.10; homog = min(0.9, p["homog"] * 1.5)
        elif capturado and rng.random() < reg["rec"]:
            capturado = False; alpha = alpha0; agency = agency0; homog = p["homog"]
        if capturado: anos_capturado += 1
        N = 8.2 + 1.5 * (1 - math.exp(-t / 25.0))
        r = rmax * (1 - math.exp(-t * math.log(2) / reg["tr"]))
        r_ef = r ** p["omega"]
        u = min(1.0, 0.3 + 0.7 * (1 - math.exp(-t / 8.0)))
        eta_ef = p["eta"] * min(3.0, A ** 0.15)
        s_r += alpha * eta_ef * (1 - s_r) - (1 - alpha) * p["delta"] * u * s_r
        s_r = max(0.01, min(0.99, s_r))
        pot = r_ef * s_r + (1 - r_ef) * s0
        div = max(0.05, 1 - homog * u * (1 - alpha))
        amplitude = (r_ef * s_r + (1 - r_ef) * s0 * 0.3) / s0
        espaco = 1.0
        if reg["espaco"] and t >= 19: espaco = 1 + p["eps"] * min(1.0, (t - 19) / 31.0)
        H = N * pot * div * max(0.05, amplitude) ** p["lam"] * espaco
        if H0 is None: H0 = H
        eng = (0.3 + 0.7 * agency) / (0.3 + 0.7 * 0.5)
        Sh = 0.55 * (N / 8.2) * (pot / s0) * div * eng * espaco
        Sh *= 1 + p["amp"] * r_ef * alpha * math.log10(1 + A)
        Sa = 0.35 * A ** p["theta"] * (1 - p["tau"] * alpha)          # change 4: teaching costs solving time
        # shocks (correlated: hit medicine, ecology and governance together)
        choque = 0.0
        if rng.random() < p["pshock"] * K ** 0.3: choque = g0 * rng.uniform(0.2, 1.0)
        fator_crise = (1 - lat) if choque > 0 else 1.0                 # change 5: decision latency in crises
        Gc = g0 * K ** p["gamma"] * reg["eco"]
        total_P = sum(P.values()) + 1e-9
        shares = {d: 0.5 * g + 0.5 * P[d] / total_P for d, (g, *_r) in p["dom"].items()}   # sums to 1
        sk_tot = sn_tot = sf_tot = valor = 0.0
        for d, (g, w, v, psi_d, rn_d, mu_d) in p["dom"].items():
            gen = g * Gc + (choque / 3 if d in ("medicina", "ecologia", "governanca_social") else 0.0)
            P[d] += gen * espaco; F[d] += mu_d * ultimo[d] * espaco
            share = shares[d]
            Shd, Sad = Sh * share, Sa * share
            cap = ces(Shd, Sad, rn_d) + psi_d * Sad
            if d in ("medicina", "ecologia", "governanca_social"): cap *= fator_crise
            sp = resolver(P[d], cap)
            sf = resolver(F[d], max(0.0, cap - sp) + 0.2 * cap)
            P[d] -= sp; F[d] -= sf
            ultimo[d] = sp + sf
            sn_tot += (sp + sf) * (1 - v)           # human-anchored novelty (low verifiability)
            sk_tot += (sp + sf) * v                 # verifiable results
            valor += w * (sp + 0.5 * sf)
        resolvidos = sum(ultimo.values())
        resolvidos_acum += resolvidos; valor_acum += valor
        if sn0 is None: sn0 = max(1e-6, sn_tot)
        estresse = sum(P.values()) / max(1e-9, resolvidos)
        if st0 is None: st0 = estresse
        excesso = max(0.0, estresse / st0 - 1.5)
        if rng.random() < p["chi"] * excesso * (1 - reg["resil"]) + 0.002 * (1 - reg["resil"]):
            colapsos += 1; K *= 0.75; C *= 0.7; Vd *= 0.9; s_r *= 0.85; s0 *= 0.9
        # data: human creativity + human-anchored solutions; AI self-novelty (grounded where verifiable)
        Qh = 0.06 * (0.5 * H / H0 + 0.5 * sn_tot / sn0)
        Qs = p["sigma"] * A ** 0.5
        phi = Qs / (Qs + Qh)
        Vd += Qh + Qs * (1 - p["kappa"] * phi)
        C *= 1 + 0.9 * math.exp(-t / 12.0) + 0.05
        A = ces(C * (1 - p["custo"] * alpha - gcost), Vd, p["rho"])
        K += (0.02 * (0.3 * sk_tot + sn_tot) / g0 + 0.02 * A ** 0.3 * (H / H0) ** 0.5) * K ** (1 - p["beta"])
        autonomia = r * agency * (0.2 if capturado else 1.0) + (1 - r) * 0.3
        autonomia_acum += autonomia
    return dict(A=A, pot=pot, K=K, valor_acum=valor_acum, resolvidos_acum=resolvidos_acum,
                autonomia_media=autonomia_acum / (anos + 1), colapsos=colapsos, capturas=capturas,
                anos_capturado=anos_capturado, fronteira=sum(F.values()), urgentes=sum(P.values()))

def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)

def resumo(xs):
    return {"mediana": round(st.median(xs), 3), "p10": round(pct(xs, .1), 3), "p90": round(pct(xs, .9), 3)}

def main(n=2000, seed=20261218):
    ps = amostra(n, seed)
    fins = {k: [simular(r, p) for p in ps] for k, r in REGIMES.items()}
    out = {"versao": "0.4", "n": n, "seed": seed, "dominios": DOMINIOS,
           "regimes": {k: {kk: vv for kk, vv in v.items()} for k, v in REGIMES.items()}, "resultados": {}}
    for k, F in fins.items():
        out["resultados"][k] = {
            "nome": REGIMES[k]["nome"],
            "A_2076": resumo([x["A"] for x in F]),
            "valor_ponderado_acum": resumo([x["valor_acum"] for x in F]),
            "problemas_resolvidos_acum": resumo([x["resolvidos_acum"] for x in F]),
            "potencial_humano_2076": resumo([x["pot"] for x in F]),
            "autonomia_media": resumo([x["autonomia_media"] for x in F]),
            "prob_colapso": round(sum(1 for x in F if x["colapsos"]) / n, 3),
            "prob_captura": round(sum(1 for x in F if x["capturas"]) / n, 3),
            "anos_capturado_medio": round(st.mean(x["anos_capturado"] for x in F), 2),
        }
    # ---- the v0.4 claim: capability COST of developing everyone, and human GAIN ----
    S = "G6_SYNTROPY_Hibrido"
    def custo_ganho(idx):
        custo, ganhoV, ganhoPot, ganhoAut = [], [], [], []
        for i in idx:
            melhorA = max(fins[k][i]["A"] for k in SUBSTITUTOS)
            melhorV = max(fins[k][i]["valor_acum"] for k in SUBSTITUTOS)
            custo.append(fins[S][i]["A"] / melhorA)
            ganhoV.append(fins[S][i]["valor_acum"] / melhorV)
            ganhoPot.append(fins[S][i]["pot"] / max(fins[k][i]["pot"] for k in SUBSTITUTOS))
            ganhoAut.append(fins[S][i]["autonomia_media"] / max(fins[k][i]["autonomia_media"] for k in SUBSTITUTOS))
        m = len(custo)
        return {"n": m,
                "A_SYNTROPY_sobre_melhor_substituto": resumo(custo),
                "prob_custo_menor_2pct": round(sum(1 for c in custo if c >= 0.98) / m, 3),
                "prob_custo_menor_5pct": round(sum(1 for c in custo if c >= 0.95) / m, 3),
                "prob_IA_ganha": round(sum(1 for c in custo if c > 1) / m, 3),
                "valor_SYNTROPY_sobre_melhor_substituto": resumo(ganhoV),
                "prob_humanidade_ganha_valor": round(sum(1 for c in ganhoV if c > 1) / m, 3),
                "potencial_SYNTROPY_sobre_melhor_substituto": resumo(ganhoPot),
                "autonomia_SYNTROPY_sobre_melhor_substituto": resumo(ganhoAut)}
    todos = list(range(n))
    out["tese_v04"] = {"todos": custo_ganho(todos)}
    for nome, (a, b) in {"z_0.0-0.33_complementaridade": (0, 1 / 3), "z_0.33-0.67_refutadores": (1 / 3, 2 / 3),
                         "z_0.67-1.0_IA_autonoma": (2 / 3, 1.01)}.items():
        out["tese_v04"][nome] = custo_ganho([i for i in todos if a <= ps[i]["z"] < b])
    def par(a, b, c):
        xs = [x[c] / y[c] for x, y in zip(fins[a], fins[b])]
        return dict(resumo(xs), prob_maior=round(sum(1 for v in xs if v > 1) / n, 3))
    out["comparacoes"] = {
        "Hibrido_vs_G2plus_A": par(S, "G2plus_Central_que_desenvolve", "A"),
        "Hibrido_vs_G2plus_valor": par(S, "G2plus_Central_que_desenvolve", "valor_acum"),
        "Hibrido_vs_G2plus_autonomia": par(S, "G2plus_Central_que_desenvolve", "autonomia_media"),
        "Hibrido_vs_Policentrico_A": par(S, "G4_Policentrico_puro", "A"),
        "Hibrido_vs_Policentrico_valor": par(S, "G4_Policentrico_puro", "valor_acum"),
        "Hibrido_vs_Mercado_A": par(S, "G0_Mercado", "A"),
        "Hibrido_vs_Mercado_valor": par(S, "G0_Mercado", "valor_acum"),
        "Hibrido_vs_Tecnocracia_A": par(S, "G2_Tecnocracia", "A"),
        "Hibrido_vs_Tecnocracia_valor": par(S, "G2_Tecnocracia", "valor_acum"),
        "Espaco_vs_Hibrido_A": par("G7_Hibrido_Espaco", S, "A"),
        "Espaco_vs_Hibrido_valor": par("G7_Hibrido_Espaco", S, "valor_acum"),
    }
    # ---- Karma: optimum weight on Human Growth now that teaching costs solving time ----
    sub = ps[:600]
    base = [simular(REGIMES["G0_Mercado"], p) for p in sub]
    karma = []
    for a in [i / 10 for i in range(11)]:
        R = [simular(REGIMES[S], p, alpha_override=a) for p in sub]
        karma.append({"peso_HG": a,
                      "A_sobre_mercado": round(st.median(x["A"] / y["A"] for x, y in zip(R, base)), 3),
                      "valor_sobre_mercado": round(st.median(x["valor_acum"] / y["valor_acum"] for x, y in zip(R, base)), 3),
                      "potencial_2076": round(st.median(x["pot"] for x in R), 3)})
    out["karma_v04"] = karma
    out["karma_otimo"] = {"para_capacidade_IA": max(karma, key=lambda x: x["A_sobre_mercado"])["peso_HG"],
                          "para_valor_humano": max(karma, key=lambda x: x["valor_sobre_mercado"])["peso_HG"]}
    # ---- reach: diminishing / increasing returns ----
    alc = []
    for rm in [0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        R = [simular(REGIMES[S], p, rmax_override=rm) for p in sub]
        alc.append({"alcance": rm, "A_sobre_mercado": round(st.median(x["A"] / y["A"] for x, y in zip(R, base)), 3),
                    "valor_sobre_mercado": round(st.median(x["valor_acum"] / y["valor_acum"] for x, y in zip(R, base)), 3)})
    out["alcance_v04"] = alc
    return out

if __name__ == "__main__":
    r = main()
    json.dump(r, open(sys.argv[1] if len(sys.argv) > 1 else "results_v04_seed20261218.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for k, v in r["resultados"].items():
        print(f"{k:32s} A={v['A_2076']['mediana']:8.1f} valor={v['valor_ponderado_acum']['mediana']:8.1f} "
              f"pot={v['potencial_humano_2076']['mediana']:.2f} aut={v['autonomia_media']['mediana']:.2f} "
              f"col={v['prob_colapso']:.2f} cap={v['prob_captura']:.2f}")
    print(json.dumps(r["tese_v04"], ensure_ascii=False, indent=1))
    print(json.dumps(r["comparacoes"], ensure_ascii=False, indent=1))
    for x in r["karma_v04"]: print(x)
    print(r["karma_otimo"])
    for x in r["alcance_v04"]: print(x)
