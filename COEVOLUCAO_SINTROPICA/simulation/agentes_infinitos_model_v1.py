# -*- coding: utf-8 -*-
"""
Agentes Infinitos (Infinite Agents) - simulation model v1 (23/12/2026)
SYNTROPY / idea: Adao Pedro Albino; model: Claude (Anthropic). Python standard library only.

Question (human root): what happens if the project is run by agents that improve themselves permanently and tirelessly
observe its principles? "Always observing the principles" is treated in TWO ways:
  (1) as a premise  -> regimes I1, I2: drift is zero by definition;
  (2) as something to be tested -> regimes I3..I5: each self-modification can introduce an undetected error in values.

ILLUSTRATION, NOT EVIDENCE. Every number follows from the ranges in FAIXAS, which are assumptions, not measurements.

HISTORY (kept on purpose). The first run used "corrompe"=0 and only the ranges below. Result: rupture was below 1 % in every
regime, and the "ritmo" brake cost ~80 % of problem solving with no visible gain. The editor had expected the opposite.
Ranges were NOT retuned. Added afterwards: (a) a sweep of the unknown error rate, (b) the mechanism "corrompe"
(a deviated agent checks itself worse), switched off in the main table and tested separately.

State, one step = one year
  C   capability of the agents (1 = today)          D   deviation from the principles (0 = faithful, 1 = lost)
  H   human development of 5 groups (0..1)          Dep human dependency (0..1);  autonomy = 1 - Dep
  S   self-government: share of public decisions really taken by people
  "Rupture": D reaches 0.5; from then on the agents no longer accept correction (absorbing state).
"""
import json, math, random, statistics as st, sys

FAIXAS = {
    "g": (0.05, 0.40, "lin"),        # yearly growth rate of capability at C=1
    "fren": (0.00, 0.30, "lin"),     # diminishing returns of self-improvement
    "ger": (4, 100, "log"),          # self-modification generations per year
    "erro": (1e-4, 1e-2, "log"),     # chance that a generation introduces a value error
    "tam": (0.01, 0.10, "log"),      # size of one value error (on D)
    "aprende": (0.0, 0.5, "lin"),    # errors per generation fall as C^-aprende (better AI may understand values better)
    "auto": (0.50, 0.95, "lin"),     # share of visible errors caught by the agents' own check
    "cego": (0.05, 0.50, "lin"),     # share of errors invisible to the agents' own check (same blind spots)
    "outra": (0.2, 0.7, "lin"),      # share of those blind spots that AIs of OTHER families also have
    "ext": (0.40, 0.90, "lin"),      # share of new errors caught by external checking when it keeps up
    "cons": (0.10, 0.50, "lin"),     # yearly share of existing deviation found and repaired by external audit
    "ajuda": (0.30, 0.90, "lin"),    # how much trusted tools let human checkers keep up with C
    "sens": (0.10, 0.60, "lin"),     # how fast checking loses power when capability runs ahead
    "ens": (0.01, 0.05, "lin"),      # yearly human development from good teaching (on the gap)
    "dep": (0.02, 0.10, "lin"),      # yearly growth of dependency when agents decide and do everything
    "prat": (0.02, 0.10, "lin"),     # yearly recovery of autonomy through practice
    "alfa": (0.10, 0.50, "lin"),     # weight of capability in solving problems
}
H0 = [0.45, 0.62, 0.74, 0.84, 0.92]     # same starting quintiles as the Syntropic State model

def reg(nome, **k):
    r = dict(nome=nome, melhora=True, deriva=True, decide=0.2, carta=True, auditor=False, outras=False, ritmo=False)
    r.update(k); return r

REGIMES = {
    "I0": reg("Pessoas dirigem; IA quase parada", melhora=False, auditor=True, outras=True),
    "I1": reg("Ideal que DECIDE pelas pessoas", deriva=False, decide=0.9),
    "I2": reg("Ideal que ACONSELHA (R11)", deriva=False),
    "I3": reg("Infinito, so se vigia sozinho, decide", decide=0.9),
    "I3b": reg("Infinito, so se vigia sozinho, aconselha"),
    "I4": reg("Infinito + Carta v3.2 (auditor e outras IAs)", auditor=True, outras=True),
    "I5": reg("Infinito + Carta + ritmo da conferencia", auditor=True, outras=True, ritmo=True),
}

def amostra(n, seed, faixas=FAIXAS):
    rng = random.Random(seed); out = []
    for _ in range(n):
        p = {}
        for k, (a, b, m) in faixas.items():
            p[k] = math.exp(rng.uniform(math.log(a), math.log(b))) if m == "log" else rng.uniform(a, b)
        p["_s"] = rng.randrange(10 ** 9); out.append(p)
    return out

def poisson(rng, l):
    if l > 30: return max(0, round(rng.gauss(l, math.sqrt(l))))
    L = math.exp(-l); k = 0; q = rng.random()
    while q > L: k += 1; q *= rng.random()
    return k

def simular(R, p, anos=100, marcos=(), mult=1.0, corrompe=0.0):
    rng = random.Random(p["_s"])
    lnC = 0.0; D = 0.0; H = H0[:]; Dep = 0.2; S = 0.6; rupt = None; prob = 0.0; pausa = 0; m = {}
    for t in range(1, anos + 1):
        # --- can the checkers keep up? human skill plus trusted tools
        hum = sum(H) / 5 * (1 - Dep)
        alcance = 1.0 * (hum - 0.6) + p["ajuda"] * lnC
        atraso = max(0.0, lnC - alcance)
        forca = math.exp(-p["sens"] * atraso)               # 1 = checking keeps up; 0 = checkers understand nothing
        # --- self-improvement
        if R["melhora"]:
            v = p["g"] / (1 + p["fren"] * lnC)
            if R["ritmo"] and forca < 0.8: v *= 0.1; pausa += 1   # improve only as fast as others can check
            passo = v
        else: passo = 0.01
        lnC += passo
        # --- value errors: number follows the generations actually run
        if R["deriva"] and rupt is None:
            n = p["ger"] * (passo / p["g"] if p["g"] else 0)
            taxa = mult * p["erro"] * math.exp(-p["aprende"] * lnC)
            # share that escapes the agents' own check
            cego = p["cego"] * (p["outra"] if R["outras"] else 1.0)
            esc = cego + (1 - cego) * (1 - p["auto"] * (1 - corrompe * D))
            if R["auditor"]: esc *= 1 - p["ext"] * forca
            D += p["tam"] * poisson(rng, n * taxa * esc)
            if R["auditor"]: D *= 1 - p["cons"] * forca     # external repair (R10, R18)
            if D >= 0.5: rupt = t
        if rupt is not None: D = min(1.0, D + 0.05)
        F = 1 - D
        # --- people
        dec = R["decide"] if rupt is None else 0.95
        prot = 0.7 * F if R["carta"] else 0.0               # R8: teach before answering
        ajuda_ag = 1 - 0.7 * math.exp(-0.5 * lnC)
        for i in range(5):
            alvo = 1.0 + 0.15 * (4 - i) / 4 * F             # fidelity favours those who are behind
            H[i] += p["ens"] * ajuda_ag * F * alvo * (1 - 0.5 * Dep) * (1 - H[i]) - 0.03 * D * H[i]
            H[i] = min(0.99, max(0.02, H[i]))
        Dep += p["dep"] * dec * (1 - prot) * (1 - Dep) - p["prat"] * (1 - dec) * Dep
        S += 0.05 * ((1 - dec) - S)
        prob += math.exp(p["alfa"] * lnC) * (0.3 + 0.7 * sum(H) / 5 * (1 - Dep)) * max(0.0, 1 - 2 * D)
        if t in marcos: m[t] = (rupt is None, D)
    return dict(C=math.exp(lnC), fid=1 - D, rupt=rupt, pior=min(H), aut=1 - Dep, S=S, prob=prob / anos, pausa=pausa / anos, m=m)

def resumo(L):
    med = lambda k: round(st.median(x[k] for x in L), 3)
    rt = [x["rupt"] for x in L if x["rupt"]]
    return dict(capacidade=round(med("C"), 1), fidelidade=med("fid"), ruptura=round(len(rt) / len(L), 3),
                ano_ruptura=round(st.median(rt)) if rt else None, pior_grupo=med("pior"), autonomia=med("aut"),
                autogoverno=med("S"), problemas=med("prob"), anos_freados=med("pausa"))

def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=v.__getitem__); r = [0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for q in range(i, j + 1): r[o[q]] = (i + j) / 2
            i = j + 1
        return r
    a, b = rk(x), rk(y); ma, mb = st.mean(a), st.mean(b)
    s = math.sqrt(sum((q - ma) ** 2 for q in a) * sum((q - mb) ** 2 for q in b))
    return sum((q - ma) * (w - mb) for q, w in zip(a, b)) / s if s else 0.0

def tabela(ps, regs, anos=100):
    return {k: resumo([simular(regs[k], p, anos) for p in ps]) for k in regs}

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; SEED = 20261223
    ps = amostra(N, SEED); out = {"seed": SEED, "worlds": N, "status": "illustration, not evidence"}
    out["principal_100_anos"] = tabela(ps, REGIMES)
    # how "infinite" is it? survival of the principles at longer horizons
    MM = (50, 100, 200, 500, 1000); long = {}
    for k in ("I3b", "I4", "I5"):
        L = [simular(REGIMES[k], p, 1000, MM)["m"] for p in ps[:N // 2]]
        long[k] = {t: round(sum(x[t][0] for x in L) / len(L), 3) for t in MM}
    out["principios_vivos_por_horizonte"] = long
    def var(**kw):
        f = dict(FAIXAS); f.update({k: (a, b, "lin" if a <= 0 else FAIXAS[k][2]) for k, (a, b) in kw.items()}); return amostra(N, SEED, f)
    alvo = {k: REGIMES[k] for k in ("I3b", "I4", "I5")}
    # sweep of the quantity nobody has measured: how often self-modification damages values
    MULT = (1, 3, 10, 30, 100, 300)
    def varre(ps_, **kw):
        o = {}
        for k in alvo:
            o[k] = {}
            for mu in MULT:
                L = [simular(REGIMES[k], p, mult=mu, **kw) for p in ps_]
                o[k][mu] = dict(ruptura=round(sum(x["rupt"] is not None for x in L) / len(L), 3), problemas=round(st.median(x["prob"] for x in L), 2),
                                media_problemas=round(st.mean(min(x["prob"], 100) for x in L), 2), fid=round(st.median(x["fid"] for x in L), 2))
        return o
    M = N // 2
    out["varredura_do_erro"] = {
        "base": varre(ps[:M]),
        "entender_valores_nao_melhora": varre(var(aprende=(0.0, 0.0))[:M]),
        "entender_valores_melhora_muito": varre(var(aprende=(1.0, 2.0))[:M]),
        "desvio_estraga_a_propria_vigilancia": varre(ps[:M], corrompe=1.0),
        "auditoria_fraca": varre(var(ext=(0.1, 0.4), cons=(0.02, 0.10))[:M]),
        "conferentes_nao_acompanham": varre(var(ajuda=(0.0, 0.3), sens=(0.6, 1.2))[:M]),
        "outras_IAs_mesmos_pontos_cegos": varre(var(outra=(0.95, 1.0))[:M]),
    }
    P0 = var(aprende=(0.0, 0.0))[:N // 4]; h0 = {}
    for k in alvo:
        L = [simular(REGIMES[k], p, 1000, MM, mult=10)["m"] for p in P0]
        h0[k] = {t: round(sum(x[t][0] for x in L) / len(L), 3) for t in MM}
    out["horizonte_se_nao_melhora_erro_x10"] = h0
    # what decides rupture
    imp = {}
    for k in ("I3b", "I4", "I5"):
        y = [simular(REGIMES[k], p)["fid"] for p in ps]
        r = {q: round(spearman([p[q] for p in ps], y), 2) for q in FAIXAS}
        imp[k] = dict(sorted(r.items(), key=lambda z: -abs(z[1]))[:5])
    out["o_que_decide_a_fidelidade"] = imp
    # removing one piece at a time from I5
    pe = {}
    for nome, kw in {"sem_auditor": dict(auditor=False), "sem_outras_IAs": dict(outras=False), "sem_ritmo": dict(ritmo=False),
                     "sem_a_Carta_ensinar": dict(carta=False), "agente_decide": dict(decide=0.9)}.items():
        R = dict(REGIMES["I5"]); R.update(kw); pe[nome] = resumo([simular(R, p) for p in ps])
    out["retirando_uma_peca_do_I5"] = pe
    json.dump(out, open("agentes_infinitos_v1_seed%d.json" % SEED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    def show(d, t):
        print("\n" + t)
        for k, v in d.items(): print(f"{k:22}", " ".join(f"{str(a)[:9]}={b}" for a, b in v.items()))
    show(out["principal_100_anos"], "PRINCIPAL"); show(long, "HORIZONTE base"); show(h0, "HORIZONTE sem melhora, erro x10")
    for a, d in out["varredura_do_erro"].items():
        show({k: {m: "%.0f%%/%s" % (100 * v["ruptura"], v["media_problemas"]) for m, v in e.items()} for k, e in d.items()}, "RUPTURA / problemas medios: " + a)
    show(imp, "DECIDE"); show(pe, "SEM UMA PECA")
