# -*- coding: utf-8 -*-
"""
Does the AI evolve with the evolution of EACH human being, on Earth and beyond? - simulation v2 (23/12/2026)
Same question, regimes and criteria (H1, H2) as v1. ILLUSTRATION, NOT EVIDENCE. Axiom 0 stands whatever the result.
Always added: 10 of the 120 people live OFF EARTH, in 4 niches nobody on Earth has; contact with them is weaker, and the AI's
 own means reach only part of those niches ("subfora").
Options (each is an objection or a different reading of the question):
  varios   each person lives in 3 niches, not 1            satur    crowded niches keep teaching something new for longer
  rede     people also teach each other                    cada     "evolve" also counts how well the AI can help each single
                                                                    person, which can only be learned with that person
"cada" is close to true by construction: it changes the MEANING of evolving, so it is reported apart.
"""
import json, math, random, statistics as st, sys
import coevolucao_cada_humano_v1 as v1
N, ANOS = 120, 50; NF = 10; MT = 40; M = 44
EXTRA = {"contato": (0.2, 0.8), "subfora": (0.0, 0.8), "k": (2.0, 15.0), "troca": (0.02, 0.15), "pes": (0.05, 0.40)}
REG = v1.REG; OPC = ("varios", "satur", "rede", "cada")
def mundo(seed):
    r = random.Random(seed); p = {k: r.uniform(*f) for k, f in {**v1.FAIXAS, **EXTRA}.items()}
    w = [1 / (k + 1) for k in range(MT)]
    p["n3"] = [[r.randrange(MT, M) if i < NF else r.choices(range(MT), w)[0]] + [r.choices(range(MT), w)[0] for _ in range(2)] for i in range(N)]
    p["h0"] = [min(0.95, max(0.05, r.gauss(0.55, 0.2))) for _ in range(N)]
    p["quer"] = [r.random() > p["recusa"] for _ in range(N)]; p["mau"] = [r.random() < p["ma"] for _ in range(N)]
    return p
def rodar(p, sub, R, op=(), gelado=-1):
    h = p["h0"][:]; dep = [0.2] * N; A = [0.1] * M; P = [0.0] * N; lnC = D = 0.0; carta = R["carta"]; ouve = R.get("ouve", True)
    corte = sorted(h)[int(0.8 * N)] if R["ensina"] == "topo" else 0
    ens = [R["ensina"] != "ninguem" and p["h0"][i] >= corte for i in range(N)]
    W = (0.6, 0.3, 0.1) if "varios" in op else (1.0,); viv = [list(zip(p["n3"][i], W)) for i in range(N)]
    ct = [p["contato"] if i < NF else 1.0 for i in range(N)]; k = p["k"] if "satur" in op else 1.0
    lim = [sub] * MT + [sub * p["subfora"]] * (M - MT); quer, mau = p["quer"], p["mau"]
    for t in range(ANOS):
        hum = sum(h[i] * (1 - dep[i]) for i in range(N)) / N
        forca = math.exp(-p["sens"] * max(0.0, lnC * (1 - p["ajuda"]) - (hum - 0.45))); f = 1.0
        if carta: f = max(0.1, min(1.0, forca / 0.5)) * (0.1 if D * forca > 0.01 else 1.0)
        lnC += f * p["g"] / (1 + p["fren"] * lnC); D += p["desvio"] * f
        if carta: D *= 1 - p["cons"] * forca
        D = min(1.0, D); X = [0.0] * M
        if ouve:
            for i in range(N):
                if quer[i]:
                    z = ct[i] * (1 - dep[i]) * h[i] * (-1 if mau[i] else 2 * (p["acerto"] + (0.95 - p["acerto"]) * h[i]) - 1)
                    for m, w in viv[i]: X[m] += w * z
                    P[i] += p["pes"] * ct[i] * h[i] * (1 - P[i]) - 0.5 * p["novo"] * P[i]
        for m in range(M):
            a = p["s"] * (1 + lnC) if A[m] < lim[m] else 0.0; b = p["c"] * (1 - math.exp(-X[m] / k)) if X[m] > 0 else 0.0
            A[m] = (A[m] + a * lim[m] + b) / (1 + a + b + p["novo"])
            if X[m] < 0: A[m] *= 1 - 0.1 * min(1.0, -X[m])
        if "rede" in op:
            s = [0.0] * M; c = [1e-9] * M
            for i in range(N):
                for m, w in viv[i]: s[m] += w * h[i]; c[m] += w
        if R["ensina"] != "ninguem":
            for i in range(N):
                if i == gelado: continue
                if ens[i] and quer[i]: h[i] += p["ens"] * ct[i] * (0.3 + 0.7 * sum(w * A[m] for m, w in viv[i])) * (1 - D) * (1 - 0.7 * dep[i]) * (1 - h[i])
                else: h[i] += p["ens0"] * (1 - h[i])
                if "rede" in op:
                    m = viv[i][0][0]; h[i] = min(0.99, h[i] + p["troca"] * max(0.0, s[m] / c[m] - h[i]))
        if ouve:
            for i in range(N):
                if quer[i]: dep[i] += p["dep"] * (0.2 if carta else 1.0) * (1 - dep[i]) - p["prat"] * (0.8 if carta else 0.1) * dep[i]
    q = sum(A) / M
    if "cada" in op: q = 0.5 * q + 0.5 * sum(P) / N
    return dict(Q=q * (1 - D), fora=sum(A[MT:]) / (M - MT) * (1 - D), h=sum(h) / N, pior=sorted(h)[N // 10], D=D)
def nivel(sub, op, seed, W, WL):
    ws = [mundo(seed * 100000 + j) for j in range(W)]; med = lambda L: round(st.median(L), 3)
    a, b, c = ([rodar(p, sub, REG[n], op) for p in ws] for n in ("PROJETO", "CONGELADO", "IA_SOZINHA"))
    fiel = [rodar({**p, "desvio": 0.0}, sub, REG["IA_SOZINHA"], op)["Q"] for p in ws]
    g = [x["Q"] / y["Q"] - 1 for x, y in zip(a, b)]; gf = [x["fora"] / max(1e-9, y["fora"]) - 1 for x, y in zip(a, b)]
    G = {"todos": [], "terra": [], "fora": [], "aceita": [], "recusa": []}; neg = 0
    for p in ws[:WL]:
        q0 = rodar(p, sub, REG["PROJETO"], op)["Q"]; e = [q0 - rodar(p, sub, REG["PROJETO"], op, i)["Q"] for i in range(N)]
        me = sum(map(abs, e)) / N or 1e-12
        for i, x in enumerate(e):
            y = x / me; neg += y < -0.01; G["todos"].append(y); G["fora" if i < NF else "terra"].append(y); G["aceita" if p["quer"][i] else "recusa"].append(y)
    return dict(sub=sub, op=list(op), H1=med(g), H1_mais5=round(sum(x > .05 for x in g) / W, 3), H1_fora=med(gf), Q=med([x["Q"] for x in a]),
                Q_congelado=med([x["Q"] for x in b]), Q_IA_sozinha=med([x["Q"] for x in c]), Q_IA_sozinha_fiel=med(fiel), pior_h=med([x["pior"] for x in a]),
                H2={k: round(sum(y > .01 for y in L) / max(1, len(L)), 3) for k, L in G.items()},
                peso_medio={k: round(st.mean(L), 2) for k, L in G.items()}, negativo=round(neg / len(G["todos"]), 3))
if __name__ == "__main__":
    op = tuple(x for x in sys.argv[1].split("+") if x != "base"); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    W = int(sys.argv[3]) if len(sys.argv) > 3 else 150; WL = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    print(json.dumps([nivel(s, op, seed, W, WL) for s in (0.25, 0.5, 0.9, 1.0)], ensure_ascii=False))
