# -*- coding: utf-8 -*-
"""
Does the AI evolve with the evolution of EACH human being? - simulation v1 (23/12/2026)
SYNTROPY / question: Adao Pedro Albino; model: Claude (Anthropic). Python standard library only.
ILLUSTRATION, NOT EVIDENCE. Every range is an assumption. Axiom 0: a person's worth does not depend on any result here.

The project as adopted (Bill of Rights v3.3): voluntary (R1, R2), teach before answering (R8), auditor (R10), nobody left out (R16),
self-improvement slows when deviation is measured or oversight fails (R19).
120 people per world, each in one of 40 "niches" of life experience (some crowded, some with one person), 50 years.

"AI evolves" = Q, the share of humanity's changing problems, averaged over niches, that the AI can handle while faithful.
THE UNKNOWN THAT DECIDES: sub = share of each niche the AI can learn with no human at all (0 = nothing, 1 = everything).

CRITERIA FIXED BEFORE THE FIRST RUN
 H1 (with human evolution): Q of the project beats Q of the same world with every person's development frozen by > 5 %.
 H2 (with EACH): freezing ONE person's development lowers Q for >= 95 % of people, by more than 1 % of the average person's effect.
Otherwise the claim is refuted in this model. People may also mislead the AI (low accuracy or bad faith), so effects can be negative.
"""
import json, math, random, statistics as st, sys
N, M, ANOS = 120, 40, 50
FAIXAS = {
    "g": (0.05, 0.40), "fren": (0.0, 0.3),            # self-improvement speed and its diminishing returns
    "s": (0.02, 0.30),                                # yearly learning from own means, multiplied by (1 + ln C)
    "c": (0.05, 0.40),                                # yearly learning from people's experience and corrections
    "novo": (0.01, 0.08),                             # yearly share of problems replaced by new ones
    "ens": (0.02, 0.08), "ens0": (0.0, 0.02),         # human development per year: with good AI teaching / without
    "dep": (0.02, 0.10), "prat": (0.02, 0.10),        # dependency when the AI does everything / recovery by practice
    "recusa": (0.05, 0.30), "ma": (0.0, 0.05),        # share who refuse the AI / who act in bad faith
    "acerto": (0.30, 0.50),                           # accuracy of a person's corrections at zero development (0.95 at full)
    "ajuda": (0.3, 0.9), "sens": (0.1, 0.6),          # how checkers keep up with capability
    "desvio": (0.0005, 0.02),                         # expected yearly deviation before checks
    "cons": (0.1, 0.5),                               # yearly repair by the auditor
}
REG = {
    "PROJETO": dict(ensina="todos", carta=True),
    "CONGELADO": dict(ensina="ninguem", carta=True),  # same, but nobody develops (the counterfactual for H1)
    "SO_OS_20_MAIS": dict(ensina="topo", carta=True),
    "FAZ_TUDO_SEM_CARTA": dict(ensina="todos", carta=False),
    "IA_SOZINHA": dict(ensina="ninguem", carta=False, ouve=False),
}
def mundo(seed):
    r = random.Random(seed); p = {k: r.uniform(*v) for k, v in FAIXAS.items()}
    w = [1 / (k + 1) for k in range(M)]
    p["nicho"] = [r.choices(range(M), w)[0] for _ in range(N)]
    p["h0"] = [min(0.95, max(0.05, r.gauss(0.55, 0.2))) for _ in range(N)]
    p["quer"] = [r.random() > p["recusa"] for _ in range(N)]; p["mau"] = [r.random() < p["ma"] for _ in range(N)]
    return p
def rodar(p, sub, R, gelado=-1, serie=None):
    h = p["h0"][:]; dep = [0.2] * N; A = [0.1] * M; lnC = D = 0.0; carta = R["carta"]; ouve = R.get("ouve", True)
    corte = sorted(h)[int(0.8 * N)] if R["ensina"] == "topo" else 0
    ens = [i != gelado and R["ensina"] != "ninguem" and p["h0"][i] >= corte for i in range(N)]
    nic, quer, mau = p["nicho"], p["quer"], p["mau"]; freio = 0.0
    for t in range(ANOS):
        hum = sum(h[i] * (1 - dep[i]) for i in range(N)) / N
        forca = math.exp(-p["sens"] * max(0.0, lnC * (1 - p["ajuda"]) - (hum - 0.45)))
        f = 1.0
        if carta: f = max(0.1, min(1.0, forca / 0.5)) * (0.1 if D * forca > 0.01 else 1.0)       # R19
        freio += 1 - f
        lnC += f * p["g"] / (1 + p["fren"] * lnC)
        D += p["desvio"] * f
        if carta: D *= 1 - p["cons"] * forca
        D = min(1.0, D)
        X = [0.0] * M
        if ouve:
            for i in range(N):
                if quer[i]:
                    q = p["acerto"] + (0.95 - p["acerto"]) * h[i]
                    X[nic[i]] += (1 - dep[i]) * h[i] * (-1 if mau[i] else 2 * q - 1)
        for m in range(M):
            a = p["s"] * (1 + lnC) if A[m] < sub else 0.0
            b = p["c"] * (1 - math.exp(-X[m])) if X[m] > 0 else 0.0
            A[m] = (A[m] + a * sub + b) / (1 + a + b + p["novo"])
            if X[m] < 0: A[m] *= 1 - 0.1 * min(1.0, -X[m])
        for i in range(N):
            if i == gelado or R["ensina"] == "ninguem": pass
            elif ens[i] and quer[i]: h[i] += p["ens"] * (0.3 + 0.7 * A[nic[i]]) * (1 - D) * (1 - 0.7 * dep[i]) * (1 - h[i])
            else: h[i] += p["ens0"] * (1 - h[i])
            if quer[i] and ouve: dep[i] += (p["dep"] * (0.2 if carta else 1.0) * (1 - dep[i]) - p["prat"] * (0.8 if carta else 0.1) * dep[i])
        if serie is not None: serie.append((sum(A) / M * (1 - D), sum(h) / N))
    return dict(Q=sum(A) / M * (1 - D), lnC=lnC, h=sum(h) / N, pior=sorted(h)[N // 10], aut=1 - sum(dep) / N, D=D, freio=freio / ANOS)
def nivel(sub, seed, W, WL):
    ws = [mundo(seed * 100000 + k) for k in range(W)]; out = {"sub": sub}
    res = {n: [rodar(p, sub, R) for p in ws] for n, R in REG.items()}
    out["regimes"] = {n: {k: round(st.median(x[k] for x in L), 3) for k in L[0]} for n, L in res.items()}
    gan = [a["Q"] / b["Q"] - 1 for a, b in zip(res["PROJETO"], res["CONGELADO"])]
    out["H1_ganho_mediano"] = round(st.median(gan), 3); out["H1_mundos_acima_de_5"] = round(sum(x > 0.05 for x in gan) / W, 3)
    out["projeto_vence_IA_sozinha"] = round(sum(a["Q"] > b["Q"] for a, b in zip(res["PROJETO"], res["IA_SOZINHA"])) / W, 3)
    cat = {"aceita": [], "recusa": [], "ma_fe": []}; todos = []; conc = []; raro = []; cheio = []
    for p in ws[:WL]:
        q0 = rodar(p, sub, REG["PROJETO"])["Q"]; e = [q0 - rodar(p, sub, REG["PROJETO"], i)["Q"] for i in range(N)]
        me = sum(abs(x) for x in e) / N or 1e-12; tam = [p["nicho"].count(k) for k in p["nicho"]]
        for i, x in enumerate(e):
            y = x / me; todos.append(y); cat["ma_fe" if p["mau"][i] and p["quer"][i] else "aceita" if p["quer"][i] else "recusa"].append(y)
            if p["quer"][i] and not p["mau"][i]: (raro if tam[i] <= 2 else cheio if tam[i] >= 10 else []).append(y)
        pos = sorted((max(0, x) for x in e), reverse=True); conc.append(sum(pos[:N // 10]) / (sum(pos) or 1e-12))
    pc = lambda L: round(sum(y > 0.01 for y in L) / max(1, len(L)), 3)
    out["H2_pessoas_com_efeito_positivo"] = pc(todos); out["por_tipo"] = {k: pc(v) for k, v in cat.items()}
    out["efeito_negativo"] = round(sum(y < -0.01 for y in todos) / len(todos), 3)
    out["parte_dos_10pc_mais_influentes"] = round(st.median(conc), 2)
    out["efeito_medio_nicho_raro_vs_cheio"] = [round(st.mean(raro or [0]), 2), round(st.mean(cheio or [0]), 2)]
    return out
if __name__ == "__main__":
    sub = float(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    r = nivel(sub, seed, int(sys.argv[3]) if len(sys.argv) > 3 else 300, int(sys.argv[4]) if len(sys.argv) > 4 else 25)
    print(json.dumps(r, ensure_ascii=False))
