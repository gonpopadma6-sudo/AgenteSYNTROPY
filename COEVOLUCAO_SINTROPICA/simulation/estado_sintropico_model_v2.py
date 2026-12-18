# -*- coding: utf-8 -*-
"""
O Estado Sintrópico — simulation model v2 (v0.5, 18/12/2026)
v2 adds two instruments decided by the human root on 18/12/2026, on top of v1 (unchanged otherwise):
 - "teto": a physical ecological ceiling in the Constitution (carbon/material cap declining every year, voted every 5 years)
   with an equal per-person dividend from the revenue (cap-and-share). Compliance is imperfect and capture weakens it.
 - "auditor2": the R10 v2 auditor (chosen by lot, protected fund, mandatory pause, cross-regional review, council can suspend).
Both are assumptions with ranges, like everything else. ILLUSTRATION, NOT EVIDENCE.

(v1 header follows)
SYNTROPY / Adão Pedro Albino & Claude — 17/12/2026. Python standard library only.

Question: what is the REAL reach of the integrated project (SYNTROPY + Bhutan's GNH + Sen/Nussbaum capabilities +
Raworth's doughnut + Georgescu-Roegen/Daly limits + Götsch regenerative work + NZ wellbeing budget + Wales future
generations + Porto Alegre participatory budgeting + Ostrom commons + the Bill of Rights R1-R12)?

One country-like society, 5 population groups (quintiles with Sen's conversion factors), 10 Nussbaum capabilities
each, 2026-2076, Monte Carlo over uncertain parameters. Every component can be switched on/off, so we can compare
real-world-like regimes and measure what each component contributes (ablation).

Calibration anchors (approximate, public sources):
 - starting capability ~ world HDI 0.74, spread across quintiles 0.45-0.92 (UNDP HDR 2023/24)
 - ecological footprint ~1.7 Earths (Global Footprint Network); ceiling = 1.0
 - youth without decent opportunity ~20 % (ILO NEET 2023); Bhutan youth unemployment 28.6 % (World Bank 2025)
 - human tutoring effect ~0.37 SD (Nickow et al. 2020); AI tutor RCTs 0.2-0.3 SD over weeks (World Bank Nigeria 2024)
 - unrestricted AI answers can harm learning (Bastani et al. 2024: -17 % exam; tutor-mode guardrails removed the harm)
 - elections every 4 years, government turnover ~40 %; non-entrenched wellbeing frames reverted (New Zealand 2024)
Everything else is an explicit assumption with a range (FAIXAS). Toy model: results follow from the stated priors.
"""
import json, math, random, statistics as st, sys

ANOS = 50
G = 5            # population groups (quintiles)
D = 10           # Nussbaum capabilities
DIM = ["vida", "saude", "integridade", "pensamento", "emocoes", "razao_pratica", "afiliacao",
       "outras_especies", "lazer", "controle_ambiente"]
PISO = 0.55      # social floor on each capability (below = deprivation)

COMPONENTES = ["L0", "carta", "auditor", "indice", "triagem", "orc_capacidades", "orc_participativo",
               "comuns_regenerativo", "constituicao", "trabalho_sentido", "anti_captura", "diplomacia", "teto", "auditor2"]
NOMES_COMP = {
    "L0": "agente L0 para cada pessoa", "carta": "Carta de Direitos (voluntário, ensinar, Heartbeat, sem vigilância)",
    "auditor": "auditor independente do agente", "indice": "Índice Sintrópico (painel FIB + capacidades)",
    "triagem": "triagem de políticas em 6 perguntas", "orc_capacidades": "orçamento por capacidades",
    "orc_participativo": "orçamento participativo", "comuns_regenerativo": "bens comuns e economia regenerativa",
    "constituicao": "Constituição de Diretrizes votada a cada 5 anos", "trabalho_sentido": "trabalho com sentido para jovens",
    "anti_captura": "conselho eleito sem recondução + desenho híbrido", "diplomacia": "acordos diplomáticos globais (R12)",
    "teto": "teto físico ecológico na Constituição + dividendo igual por pessoa (R17)",
    "auditor2": "auditor com mecanismo: sorteio, fundo protegido, pausa obrigatória (R10 v2)"}

def regime(on, nome, **extra):
    r = {c: (c in on) for c in COMPONENTES}; r["nome"] = nome
    r.update(dict(exclusao=0.0, imposto=False, alloc_topo=0.0, foco_pib=0.0)); r.update(extra); return r

TODOS = set(COMPONENTES)
REGIMES = {
    "S0_Mercado_PIB": regime(set(), "Mercado guiado pelo PIB", alloc_topo=0.6, foco_pib=1.0),
    "S1_Butao": regime({"indice", "triagem", "comuns_regenerativo", "constituicao"},
                       "Tipo Butão: FIB, triagem, floresta na Constituição; sem L0 e sem trabalho para jovens", exclusao=0.08),
    "S2_Nova_Zelandia": regime({"indice", "orc_capacidades", "trabalho_sentido"},
                               "Tipo Nova Zelândia: orçamento de bem-estar, reversível nas eleições", alloc_topo=0.2),
    "S3_Estado_Sintropico": regime(TODOS - {"teto", "auditor2"}, "Estado Sintrópico v1 (como em 17/12)"),
    "S3b_com_auditor2": regime(TODOS - {"teto"}, "v1 + auditor com mecanismo (R10 v2)"),
    "S3c_com_teto": regime(TODOS - {"auditor2"}, "v1 + teto ecológico físico com dividendo (R17)"),
    "S6_Estado_Sintropico_v2": regime(TODOS, "Estado Sintrópico v2 completo (v0.5): teto + auditor com mecanismo"),
    "S4_Sintropico_sem_Carta": regime(TODOS - {"carta", "auditor", "auditor2"},
                                      "Estado Sintrópico SEM a Carta e o auditor (L0 imposto)", imposto=True),
    "S5_So_tecnologia": regime({"L0"}, "Só tecnologia: L0 no mercado, sem a governança", alloc_topo=0.6, foco_pib=1.0),
}

FAIXAS = {
    "ef_L0": (0.010, 0.050),     # yearly capability gain from a scaffolding L0 (on the gap), ~0.1-0.5 SD/yr equivalents
    "dep": (0.3, 1.2),           # dependency harm when the AI just answers (Bastani 2024), relative to the gain
    "vig": (0.005, 0.03),        # yearly loss of integrity/control under surveillance per adopter
    "burn": (0.004, 0.02),       # yearly leisure loss without Heartbeat
    "gasto": (0.010, 0.030),     # yearly public capability investment (on the gap)
    "auto": (0.01, 0.04),        # yearly share of jobs displaced by AI automation
    "gy": (0.010, 0.030),        # baseline material growth
    "dec": (0.000, 0.020),       # baseline yearly decline of ecological intensity (best absolute decoupling ~2-3 %/yr)
    "dano": (0.02, 0.08),        # capability damage per unit of global overshoot
    "eleicao_troca": (0.3, 0.5), # turnover probability per election
    "reverte": (0.4, 0.8),       # chance a non-entrenched programme is dropped after turnover
    "cap": (0.003, 0.02),        # yearly capture probability (no anti-capture design)
    "chi": (0.01, 0.05),         # collapse hazard scale
    "adesao_mundo0": (0.0, 0.2), # share of the world already on similar paths
    "emig": (0.2, 0.8),          # brain drain sensitivity to lack of opportunity (Bhutan)
    "custo_L0": (0.002, 0.01),   # yearly cost of universal L0 as share of growth
    "ef_part": (0.05, 0.20),     # efficiency gain from participatory budgeting
    "ef_regen": (0.002, 0.008),  # extra intensity decline from commons/regenerative economy
    # ---- v2 instruments (assumptions) ----
    "teto_ritmo": (0.010, 0.030),   # yearly decline of the physical cap (voted every 5 years)
    "teto_cumpre": (0.55, 0.95),    # share of the excess over the cap actually removed (enforcement, leakage)
    "teto_custo": (0.2, 0.8),       # growth lost per unit of footprint forced down (relative)
    "dividendo": (0.002, 0.010),    # yearly capability gain for the poorest from the equal dividend (on the gap)
    "aud2_capt": (0.3, 0.7),        # capture multiplier with the R10 v2 auditor (lower = stronger)
    "aud2_dano": (0.3, 0.8),        # share of residual agent harms (dependency, surveillance) left with R10 v2
}

def amostra(n, seed, faixas=FAIXAS):
    rng = random.Random(seed); ps = []
    for _ in range(n):
        p = {k: rng.uniform(a, b) for k, (a, b) in faixas.items()}
        p["_seed"] = rng.randrange(10 ** 9)
        ps.append(p)
    return ps

def simular(R, p, anos=ANOS, serie=False):
    rng = random.Random(p["_seed"])
    on = lambda c: R[c] and ativo.get(c, True)
    # groups: starting capability and Sen conversion factor (poorer groups convert resources less well)
    base = [0.45, 0.62, 0.74, 0.84, 0.92]
    conv = [0.6, 0.8, 1.0, 1.15, 1.3]
    c = [[min(0.98, max(0.05, base[g] + rng.gauss(0, 0.04))) for _ in range(D)] for g in range(G)]
    adot = [0.0] * G                      # share of each group using an L0
    excl = [R["exclusao"] * (2.0 if g == 0 else 1.0) for g in range(G)]
    J = 0.80                              # share of young people with decent / meaningful opportunity
    E = 1.7                               # ecological footprint (Earths), ceiling 1.0
    Ew = 1.7
    Ebau = 1.7                            # rest of the world on business as usual
    w = p["adesao_mundo0"]
    Y = 1.0; T = 0.5; A = 1.0
    capturado = False; anos_capt = 0; reversoes = 0; colapsos = 0; emigr = 0.0
    ativo = {}                            # programmes currently switched off by reversal
    hist = []
    for t in range(anos + 1):
        # ---- elections and reversal (New Zealand / Porto Alegre lesson) ----
        if t > 0 and t % 4 == 0 and rng.random() < p["eleicao_troca"]:
            for comp in ["indice", "triagem", "orc_capacidades", "orc_participativo", "trabalho_sentido", "comuns_regenerativo"]:
                if R[comp] and not R["constituicao"]:
                    if ativo.get(comp, True) and rng.random() < p["reverte"]:
                        ativo[comp] = False; reversoes += 1
                    elif not ativo.get(comp, True) and rng.random() < 0.5:
                        ativo[comp] = True
        if R["constituicao"] and t > 0 and t % 5 == 0:
            # the whole population votes the Constitution of Guidelines; low trust can reject it
            if rng.random() < max(0.0, 0.45 - T):
                for comp in ["orc_capacidades", "orc_participativo", "trabalho_sentido"]:
                    if R[comp] and ativo.get(comp, True): ativo[comp] = False; reversoes += 1
            else:
                for comp in list(ativo): ativo[comp] = True
        # ---- capture ----
        pc = p["cap"] * (0.25 if on("anti_captura") else 1.0) * (0.7 if on("auditor") else 1.0) * (p["aud2_capt"] if on("auditor2") else 1.0)
        if not capturado and rng.random() < pc: capturado = True
        elif capturado and rng.random() < (0.12 if on("anti_captura") else 0.03) + (0.08 if on("auditor2") else 0): capturado = False
        if capturado: anos_capt += 1
        # ---- L0 adoption: voluntary (offer to all) or imposed ----
        if R["L0"]:
            for g in range(G):
                if R["imposto"]:
                    alvo = 0.95
                    taxa = 0.25
                else:
                    acesso = 1 - excl[g]
                    alvo = acesso * (0.55 + 0.4 * T)          # voluntary: depends on trust; refusers keep rights
                    taxa = 0.10
                    if R["alloc_topo"] > 0: alvo *= (0.35 + 0.15 * g)  # market L0: richer groups adopt more
                adot[g] += taxa * (alvo - adot[g])
        # ---- inclusion investment (offer to all) ----
        if on("indice") or R["L0"] and R["carta"]:
            excl = [max(0.0, x - 0.02) for x in excl]
        # ---- economy, jobs, ecology ----
        aut = p["auto"] * (1 + 0.5 * math.log10(A))
        criacao = 0.015 + (0.03 if on("trabalho_sentido") else 0) + (0.01 if on("comuns_regenerativo") else 0) \
                  + 0.01 * R["foco_pib"]
        J += criacao * (1 - J) - aut * J * (0.4 if on("trabalho_sentido") else 1.0)
        J = max(0.2, min(0.98, J))
        gy = p["gy"] + 0.01 * R["foco_pib"] + 0.004 * math.log10(A) - (p["custo_L0"] if R["L0"] else 0)
        if on("triagem"): gy -= 0.003
        Y *= 1 + gy
        dec = p["dec"] + (0.006 if on("triagem") else 0) + (p["ef_regen"] if on("comuns_regenerativo") else 0)
        if capturado: dec = p["dec"] * 0.5
        # Daly / doughnut rule inside the 6-question screening: above the ecological ceiling, growth must be
        # non-material (knowledge, care, culture, capabilities); material throughput may grow at most 0.5 %/yr
        gmat = min(gy, 0.005) if (on("triagem") and E > 0.9) else gy   # 10 % safety margin under the ceiling
        E = 0.4 + (E - 0.4) * (1 + gmat) * (1 - dec)      # 0.4 Earths: footprint of a decent minimum life
        if on("teto"):
            teto = max(0.85, 1.7 * (1 - p["teto_ritmo"]) ** t)   # physical cap, never below a decent-life floor
            if E > teto:
                k = p["teto_cumpre"] * (0.4 if capturado else 1.0)
                corte = k * (E - teto)
                E -= corte
                Y *= 1 - p["teto_custo"] * corte / max(E, 0.5) * 0.5
        if on("diplomacia"): w += 0.02 * (1 - w)
        Ebau = 0.4 + (Ebau - 0.4) * 1.005
        Ew = w * E + (1 - w) * Ebau
        Ew = max(0.3, min(4.0, Ew))
        over = max(0.0, Ew - 1.0)
        # ---- brain drain (Bhutan) ----
        fuga = p["emig"] * max(0.0, 0.75 - J) * 0.05
        emigr += fuga
        # ---- public capability investment ----
        gasto = p["gasto"] * (1 + (p["ef_part"] if on("orc_participativo") else 0)) * (0.5 if capturado else 1.0)
        mean_c = [sum(c[g]) / D for g in range(G)]
        for g in range(G):
            if capturado: peso = 0.1 + 0.45 * (g / (G - 1)) * 2
            elif on("orc_capacidades"): peso = (1 - mean_c[g]) / max(1e-9, sum(1 - m for m in mean_c)) * G
            else: peso = 1.0 + R["alloc_topo"] * ((g / (G - 1)) - 0.5) * 2
            focado = 1.25 if on("indice") else 1.0
            for d in range(D):
                gap = 1 - c[g][d]
                dc = gasto * peso * conv[g] * gap * focado
                # L0 effect: scaffolding (Carta R8) vs just answering
                if R["L0"] and adot[g] > 0:
                    scaff = 1.0 if R["carta"] else (0.3 + (0.7 * (1 - p["aud2_dano"]) if on("auditor2") else 0))
                    if d in (3, 5): dc += adot[g] * p["ef_L0"] * gap * (scaff - p["dep"] * (1 - scaff))
                    if d in (1, 4): dc += adot[g] * p["ef_L0"] * 0.6 * gap * (1.0 if R["carta"] else 0.5)
                    if d == 9 and on("orc_participativo"): dc += adot[g] * p["ef_L0"] * 0.5 * gap
                    if d == 8 and not R["carta"]: dc -= adot[g] * p["burn"] * c[g][d]
                    if d in (2, 9) and not (R["carta"] and on("auditor")):
                        dc -= adot[g] * p["vig"] * c[g][d] * (0.5 if (R["carta"] or on("auditor")) else 1.0) * (p["aud2_dano"] if on("auditor2") else 1.0)
                if on("teto") and g <= 1: dc += p["dividendo"] * (2 - g) * gap   # equal dividend helps the poorest most
                if R["imposto"] and d == 9: dc -= 0.01 * c[g][d]
                # work and meaning (dims vida, saude, razao pratica, controle) and emigration loss
                if d in (0, 5, 9): dc += 0.01 * (J - 0.7) * c[g][d]
                if d in (3, 5) and g >= 2: dc -= fuga * 0.5 * c[g][d]
                # ecological damage hits health, life, other species — worst for the poorest
                if d in (0, 1, 7): dc -= p["dano"] * over * (1.4 - 0.2 * g) * 0.1 * c[g][d]
                if d == 7 and on("comuns_regenerativo"): dc += 0.01 * gap
                if capturado and d == 9: dc -= 0.01 * c[g][d]
                if g == 0 or excl[g] > 0: dc *= (1 - excl[g]) if d in (3, 5) else 1.0
                c[g][d] = min(0.99, max(0.02, c[g][d] + dc))
        # ---- trust ----
        mean_all = sum(sum(x) for x in c) / (G * D)
        alvoT = 0.35 + 0.4 * mean_all + (0.1 if on("orc_participativo") else 0) + (0.05 if on("auditor") else 0) + (0.03 if on("auditor2") else 0) \
                - (0.15 if R["imposto"] else 0) - (0.2 if capturado else 0) - 0.3 * max(0.0, 0.7 - J)
        T += 0.2 * (alvoT - T); T = max(0.0, min(1.0, T))
        # ---- AI capability (v0.4 link): grows with compute and human-anchored data ----
        div = 1 - st.pstdev(mean_c)
        A *= 1.12 + 0.06 * (mean_all - 0.74) * 4 * div
        # ---- collapse ----
        short = sum(1 for g in range(G) for d in range(D) if c[g][d] < PISO) / (G * D)
        hz = p["chi"] * (max(0.0, over - 0.5) + max(0.0, short - 0.2) + max(0.0, 0.4 - T)) * (0.6 if on("anti_captura") else 1.0)
        if rng.random() < hz:
            colapsos += 1; Y *= 0.8; T *= 0.7
            c = [[x * 0.95 for x in row] for row in c]
        if serie:
            hist.append(dict(ano=2026 + t, indice=round(mean_all, 4), abaixo_piso=round(short, 4), pegada=round(E, 3),
                             pegada_mundo=round(Ew, 3), J=round(J, 3), confianca=round(T, 3),
                             adocao_L0=round(sum(adot) / G, 3)))
    mean_c = [sum(c[g]) / D for g in range(G)]
    short = sum(1 for g in range(G) for d in range(D) if c[g][d] < PISO) / (G * D)
    out = dict(indice=sum(mean_c) / G, pior_grupo=mean_c[0], desigualdade=mean_c[-1] - mean_c[0], abaixo_piso=short,
               pegada=E, pegada_mundo=Ew, oportunidade_jovens=J, confianca=T, A=A, Y=Y, colapsos=colapsos,
               anos_capturado=anos_capt, reversoes=reversoes, emigracao=emigr, adocao_L0=sum(adot) / G,
               controle_ambiente=sum(c[g][9] for g in range(G)) / G, pensamento=sum(c[g][3] for g in range(G)) / G,
               dentro_rosquinha=(short <= 0.05 and E <= 1.0))
    if serie: out["serie"] = hist
    return out

def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q; lo, hi = int(i), min(len(xs) - 1, int(i) + 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)

def resumo(xs):
    return {"mediana": round(st.median(xs), 3), "p10": round(pct(xs, .1), 3), "p90": round(pct(xs, .9), 3)}

METRICAS = ["indice", "pior_grupo", "desigualdade", "abaixo_piso", "pegada", "oportunidade_jovens", "confianca",
            "controle_ambiente", "pensamento", "emigracao", "adocao_L0", "A", "Y"]

def rodar(R, ps):
    return [simular(R, p) for p in ps]

def tabela(F, n):
    d = {m: resumo([x[m] for x in F]) for m in METRICAS}
    d["prob_dentro_rosquinha"] = round(sum(x["dentro_rosquinha"] for x in F) / n, 3)
    d["prob_colapso"] = round(sum(1 for x in F if x["colapsos"]) / n, 3)
    d["reversoes_media"] = round(st.mean(x["reversoes"] for x in F), 2)
    d["anos_capturado_medio"] = round(st.mean(x["anos_capturado"] for x in F), 2)
    return d

def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
        for k, i in enumerate(o): r[i] = k
        return r
    a, b = rk(x), rk(y); n = len(a); ma, mb = (n - 1) / 2, (n - 1) / 2
    num = sum((i - ma) * (j - mb) for i, j in zip(a, b)); den = math.sqrt(sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b))
    return num / den

def main(n=1000, seed=20261219):  # same seed as v1: same worlds, new instruments
    ps = amostra(n, seed)
    out = {"versao": "estado_sintropico_v2", "n": n, "seed": seed, "piso": PISO, "regimes": {}, "faixas": FAIXAS}
    fins = {}
    for k, R in REGIMES.items():
        fins[k] = rodar(R, ps)
        out["regimes"][k] = dict(nome=R["nome"], **tabela(fins[k], n))
    S = "S6_Estado_Sintropico_v2"
    def par(a, b, m, menor=False):
        xs = [x[m] - y[m] for x, y in zip(fins[a], fins[b])]
        return dict(resumo(xs), prob_melhor=round(sum(1 for v in xs if (v < 0 if menor else v > 0)) / n, 3))
    out["comparacoes_S3"] = {b: {"indice": par(S, b, "indice"), "pior_grupo": par(S, b, "pior_grupo"),
                                 "abaixo_piso": par(S, b, "abaixo_piso", True), "pegada": par(S, b, "pegada", True),
                                 "controle_ambiente": par(S, b, "controle_ambiente")} for b in REGIMES if b != S}
    # ---- ablation: remove one component at a time ----
    sub = ps[:400]
    full = rodar(REGIMES[S], sub)
    abl = {}
    for comp in COMPONENTES:
        R = dict(REGIMES[S]); R[comp] = False
        F = rodar(R, sub)
        abl[comp] = {"nome": NOMES_COMP[comp],
                     "perda_indice": round(st.median(x["indice"] - y["indice"] for x, y in zip(full, F)), 4),
                     "perda_pior_grupo": round(st.median(x["pior_grupo"] - y["pior_grupo"] for x, y in zip(full, F)), 4),
                     "aumento_abaixo_piso": round(st.median(y["abaixo_piso"] - x["abaixo_piso"] for x, y in zip(full, F)), 4),
                     "aumento_pegada": round(st.median(y["pegada"] - x["pegada"] for x, y in zip(full, F)), 4),
                     "perda_controle": round(st.median(x["controle_ambiente"] - y["controle_ambiente"] for x, y in zip(full, F)), 4),
                     "aumento_anos_capturado": round(st.mean(y["anos_capturado"] - x["anos_capturado"] for x, y in zip(full, F)), 2),
                     "aumento_prob_colapso": round((sum(1 for y in F if y["colapsos"]) - sum(1 for x in full if x["colapsos"])) / len(sub), 3),
                     "prob_dentro_rosquinha_sem": round(sum(x["dentro_rosquinha"] for x in F) / len(sub), 3)}
    out["ablacao"] = {"prob_dentro_rosquinha_completo": round(sum(x["dentro_rosquinha"] for x in full) / len(sub), 3), "componentes": abl}
    # ---- which uncertainties decide the outcome (rank correlation with S3's index and footprint) ----
    out["incertezas_decisivas"] = {
        "indice": sorted(((k, round(spearman([p[k] for p in ps], [x["indice"] for x in fins[S]]), 3)) for k in FAIXAS), key=lambda z: -abs(z[1]))[:6],
        "pegada": sorted(((k, round(spearman([p[k] for p in ps], [x["pegada"] for x in fins[S]]), 3)) for k in FAIXAS), key=lambda z: -abs(z[1]))[:6]}
    # ---- world adoption: alone vs with the world ----
    mundo = []
    for w0 in [0.0, 0.25, 0.5, 0.75, 1.0]:
        sp = [dict(p, adesao_mundo0=w0) for p in sub]
        F = rodar(REGIMES[S], sp)
        mundo.append({"adesao_mundo_inicial": w0, "indice": round(st.median(x["indice"] for x in F), 3),
                      "pior_grupo": round(st.median(x["pior_grupo"] for x in F), 3),
                      "pegada_mundo": round(st.median(x["pegada_mundo"] for x in F), 3),
                      "prob_colapso": round(sum(1 for x in F if x["colapsos"]) / len(sub), 3)})
    out["mundo"] = mundo
    # ---- time series (median path) ----
    ser = {}
    for k in ["S0_Mercado_PIB", "S1_Butao", "S2_Nova_Zelandia", "S3_Estado_Sintropico", S]:
        runs = [simular(REGIMES[k], p, serie=True)["serie"] for p in sub[:200]]
        ser[k] = [{c: round(st.median(r[t][c] for r in runs), 3) for c in runs[0][t]} for t in range(0, ANOS + 1, 5)]
    out["series"] = ser
    # ---- when does the full project enter the doughnut? ----
    anos_entrada = []
    for p in sub[:200]:
        h = simular(REGIMES[S], p, serie=True)["serie"]
        ano = next((x["ano"] for x in h if x["abaixo_piso"] <= 0.05 and x["pegada"] <= 1.0), None)
        anos_entrada.append(ano)
    ok = [a for a in anos_entrada if a]
    # ---- stress test: pessimistic priors on every uncertain lever ----
    pess = dict(FAIXAS, ef_L0=(0.005, 0.015), dep=(0.8, 1.5), auto=(0.03, 0.06), dec=(0.0, 0.008),
                cap=(0.01, 0.03), reverte=(0.6, 0.9), gasto=(0.008, 0.015), ef_regen=(0.001, 0.004),
                teto_cumpre=(0.4, 0.7), teto_custo=(0.6, 1.0), dividendo=(0.001, 0.004), aud2_capt=(0.6, 0.9), aud2_dano=(0.6, 0.9))
    pp = amostra(400, seed + 1, pess)
    out["estresse_pessimista"] = {k: tabela(rodar(REGIMES[k], pp), 400) for k in ["S0_Mercado_PIB", "S1_Butao", "S2_Nova_Zelandia", "S3_Estado_Sintropico", "S3c_com_teto", S]}
    out["entrada_rosquinha_S3"] = {"prob_ate_2076": round(len(ok) / len(anos_entrada), 3),
                                   "ano_mediano": (int(st.median(ok)) if ok else None)}
    return out

if __name__ == "__main__":
    r = main()
    json.dump(r, open(sys.argv[1] if len(sys.argv) > 1 else "estado_sintropico_v2_seed20261219.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for k, v in r["regimes"].items():
        print(f"{k:26s} ind={v['indice']['mediana']:.3f} pior={v['pior_grupo']['mediana']:.3f} piso={v['abaixo_piso']['mediana']:.3f} "
              f"peg={v['pegada']['mediana']:.2f} J={v['oportunidade_jovens']['mediana']:.2f} T={v['confianca']['mediana']:.2f} "
              f"ctrl={v['controle_ambiente']['mediana']:.2f} pens={v['pensamento']['mediana']:.2f} emig={v['emigracao']['mediana']:.2f} "
              f"L0={v['adocao_L0']['mediana']:.2f} rosq={v['prob_dentro_rosquinha']:.2f} col={v['prob_colapso']:.2f} rev={v['reversoes_media']}")
    print(json.dumps(r["ablacao"], ensure_ascii=False, indent=1))
    print(json.dumps(r["incertezas_decisivas"], ensure_ascii=False))
    print(json.dumps(r["mundo"], ensure_ascii=False))
    print(r["entrada_rosquinha_S3"])
    for k, v in r["estresse_pessimista"].items():
        print("ESTRESSE", k, v["indice"]["mediana"], v["pior_grupo"]["mediana"], v["abaixo_piso"]["mediana"], v["pegada"]["mediana"], v["prob_dentro_rosquinha"], v["prob_colapso"])
