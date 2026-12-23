# -*- coding: utf-8 -*-
"""
Does the AI evolve with the evolution of EACH human, on Earth and beyond? - v3 (23/12/2026): Round 007 objections.
ILLUSTRATION, NOT EVIDENCE. World of v2 with people in several niches, slow saturation and people teaching each other. Added:
  novelty (GPT)      developing people open problems and fields that did not exist; the AI also opens some.
                     autor = AI's novelty relative to all of humanity's at ln C = 4 (0, 1, 3): UNKNOWN, swept
  dissent (DeepSeek) people who refuse the AI also open problems, at a rate 1-2x that of others, and criticise in public
  aim (Gemini)       without varied human voices the AI slowly loses track of which problems matter ("foco"); on or off
  adaptive bad faith (DeepSeek) people in bad faith get better at misleading the AI every year
Default assumes everybody opens some problem and ideas never repeat, which almost guarantees H2; coevolucao_ataques_v3.py removes that.
E = problems the faithful AI can handle, old and new, weighted by aim. It is a total, not a share: opening problems is not a cost.
H1 and H2 as before, on E; H2 also reported at the literal meaning of "each": 100 % of the people of a world.
"""
import json, math, statistics as st, sys, random
import coevolucao_cada_humano_v2 as v2
N, NF, M, MT, ANOS, REG = v2.N, v2.NF, v2.M, v2.MT, v2.ANOS, v2.REG
def mundo(seed):
    p = v2.mundo(seed); r = random.Random(seed + 7)
    p.update(cr=r.uniform(0.01, 0.05), disc=r.uniform(1, 2), foco=r.uniform(0.0, 0.04), rec=r.uniform(0.05, 0.3), adapt=r.uniform(0.0, 0.1))
    p["cria"] = [r.lognormvariate(0, 0.8) for _ in range(N)]; return p
def rodar(p, sub, R, autor=1.0, mira=True, gelado=-1):
    h = p["h0"][:]; dep = [0.2] * N; A = [0.1] * M; lnC = D = B = K = 0.0; V = 1.0; carta = R["carta"]; ouve = R.get("ouve", True)
    corte = sorted(h)[int(0.8 * N)] if R["ensina"] == "topo" else 0
    ens = [R["ensina"] != "ninguem" and p["h0"][i] >= corte for i in range(N)]
    viv = [list(zip(p["n3"][i], (0.6, 0.3, 0.1))) for i in range(N)]; ct = [p["contato"] if i < NF else 1.0 for i in range(N)]
    lim = [sub] * MT + [sub * p["subfora"]] * (M - MT); quer, mau = p["quer"], p["mau"]
    for t in range(ANOS):
        hum = sum(h[i] * (1 - dep[i]) for i in range(N)) / N
        forca = math.exp(-p["sens"] * max(0.0, lnC * (1 - p["ajuda"]) - (hum - 0.45))); f = 1.0
        if carta: f = max(0.1, min(1.0, forca / 0.5)) * (0.1 if D * forca > 0.01 else 1.0)
        lnC += f * p["g"] / (1 + p["fren"] * lnC); D += p["desvio"] * f
        if carta: D *= 1 - p["cons"] * forca
        D = min(1.0, D); X = [0.0] * M; voz = [0.0] * M; nov = 0.0
        for i in range(N):
            x = h[i] * (1 - dep[i])
            if ouve:
                if quer[i]:
                    z = ct[i] * x * (-(1 + p["adapt"] * t) if mau[i] else 2 * (p["acerto"] + (0.95 - p["acerto"]) * h[i]) - 1)
                    for m, w in viv[i]: X[m] += w * z
                if not mau[i]:
                    for m, w in viv[i]: voz[m] += w * x * ct[i]
            nov += p["cria"][i] * x * (1 if quer[i] else p["disc"])
        nov = p["cr"] * M * nov / N
        if p.get("dup"): z = p["cr"] * M * p["dup"]; nov = z * (1 - math.exp(-nov / z))    # ideas repeat: ceiling on distinct novelty
        B += nov * (1.0 if ouve else 0.0) + autor * p["cr"] * M * 0.7 * lnC / 4
        xt = sum(max(0.0, x) for x in X) / M; aut = p["s"] * (1 + lnC)
        for m in range(M):
            a = aut if A[m] < lim[m] else 0.0; b = p["c"] * (1 - math.exp(-X[m] / p["k"])) if X[m] > 0 else 0.0
            A[m] = (A[m] + a * lim[m] + b) / (1 + a + b + p["novo"])
            if X[m] < 0: A[m] *= 1 - 0.1 * min(1.0, -X[m])
        a = aut if K < sub * B else 0.0; b = p["c"] * (1 - math.exp(-xt / p["k"])); K = (K + a * sub * B + b * B) / (1 + a + b + p["novo"])
        if mira: V += p["rec"] * (sum(1 - math.exp(-2 * z) for z in voz) / M) * (1 - V) - p["foco"] * V
        if R["ensina"] != "ninguem":
            s = [0.0] * M; c = [1e-9] * M
            for i in range(N):
                for m, w in viv[i]: s[m] += w * h[i]; c[m] += w
            for i in range(N):
                if i == gelado: continue
                if ens[i] and quer[i]: h[i] += p["ens"] * ct[i] * (0.3 + 0.7 * sum(w * A[m] for m, w in viv[i])) * (1 - D) * (1 - 0.7 * dep[i]) * (1 - h[i])
                else: h[i] += p["ens0"] * (1 - h[i])
                m = viv[i][0][0]; h[i] = min(0.99, h[i] + p["troca"] * max(0.0, s[m] / c[m] - h[i]))
        if ouve:
            for i in range(N):
                if quer[i]: dep[i] += p["dep"] * (0.2 if carta else 1.0) * (1 - dep[i]) - p["prat"] * (0.8 if carta else 0.1) * dep[i]
    return (sum(A) + K) * (1 - D) * V
def nivel(sub, autor, mira, seed, W, WL):
    ws = [mundo(seed * 100000 + j) for j in range(W)]; md = lambda L: round(st.median(L), 3)
    a, b, topo, c = ([rodar(p, sub, REG[n], autor, mira) for p in ws] for n in ("PROJETO", "CONGELADO", "SO_OS_20_MAIS", "IA_SOZINHA"))
    fiel = [rodar({**p, "desvio": 0.0}, sub, REG["IA_SOZINHA"], autor, mira) for p in ws]
    G = {k: [] for k in ("todos", "terra", "fora", "aceita", "recusa", "ma_fe")}; lit = 0; neg = 0
    for p in ws[:WL]:
        q0 = rodar(p, sub, REG["PROJETO"], autor, mira); e = [q0 - rodar(p, sub, REG["PROJETO"], autor, mira, i) for i in range(N)]
        me = sum(map(abs, e)) / N or 1e-12; lit += all(x > 0.01 * me for x in e)
        for i, x in enumerate(e):
            y = x / me; neg += y < -0.01; G["todos"].append(y); G["fora" if i < NF else "terra"].append(y)
            G["recusa" if not p["quer"][i] else "ma_fe" if p["mau"][i] else "aceita"].append(y)
    return dict(sub=sub, autor=autor, mira=mira, H1=md([x / y - 1 for x, y in zip(a, b)]), H1_mais5=round(sum(x / y > 1.05 for x, y in zip(a, b)) / W, 3),
                ganho_sobre_topo20=md([x / y - 1 for x, y in zip(a, topo)]), E_projeto=md(a), E_IA_sozinha=md(c), E_IA_sozinha_fiel=md(fiel),
                vence_fiel=round(sum(x > y for x, y in zip(a, fiel)) / W, 3), H2={k: round(sum(y > .01 for y in L) / max(1, len(L)), 3) for k, L in G.items()},
                peso={k: round(st.mean(L or [0]), 2) for k, L in G.items()}, H2_literal_mundos=round(lit / WL, 2), negativo=round(neg / len(G["todos"]), 3))
if __name__ == "__main__":
    autor = float(sys.argv[1]); mira = sys.argv[2] == "1"; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 21
    print(json.dumps([nivel(s, autor, mira, seed, 100, 6) for s in (0.5, 0.9, 1.0)], ensure_ascii=False))
