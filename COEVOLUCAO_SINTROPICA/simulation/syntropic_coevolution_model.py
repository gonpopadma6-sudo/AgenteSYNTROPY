# -*- coding: utf-8 -*-
"""
Modelo de Coevolucao Sintropica Humano-IA (MCS) — v001
Projeto SYNTROPY / Adao Pedro Albino — 16/12/2026

Modelo de brinquedo (toy model), so com a biblioteca padrao do Python.
Ele NAO preve o futuro: mostra o que decorre de premissas declaradas,
e testa milhares de combinacoes de premissas (Monte Carlo) para ver
se a conclusao se mantem.

Lacos do modelo (um passo = 1 ano, 2026 -> 2076):
  IA ajuda o humano (tutoria, andaimes)  -> potencial humano realizado sobe
  humano criativo e diverso             -> dados novos e fora da distribuicao
  dados novos + computacao              -> capacidade da IA sobe
  IA melhor                             -> tutoria melhor (fecha o laco)
  IA que SUBSTITUI o humano             -> atrofia + homogeneizacao -> menos dados novos
"""
import json, math, random, statistics as st

ANOS = 50
ANO0 = 2026

CENARIOS = {
    # alpha: fracao do esforco da IA que DESENVOLVE o humano (vs. faz por ele)
    # rmax: fracao da humanidade alcancada; tr: anos ate alcancar metade
    "S1_Substituicao":       dict(alpha=0.05, rmax=0.80, tr=8,  espaco=False,
        nome="Substituição: a IA faz tudo pelas pessoas"),
    "S2_Atual":              dict(alpha=0.20, rmax=0.75, tr=10, espaco=False,
        nome="Tendência atual (mistura)"),
    "S3_Elite":              dict(alpha=0.60, rmax=0.20, tr=10, espaco=False,
        nome="Desenvolvimento pleno só para 20% (elite)"),
    "S4_Pleno":              dict(alpha=0.60, rmax=1.00, tr=12, espaco=False,
        nome="Sintrópico pleno: desenvolver TODOS os humanos"),
    "S5_Pleno_Espaco":       dict(alpha=0.60, rmax=1.00, tr=12, espaco=True,
        nome="Sintrópico pleno + humanos fora da Terra (a partir de 2045)"),
}

# Faixas de incerteza (sorteadas em cada rodada). Cada faixa tem ancora na pesquisa.
FAIXAS = {
    "s0":     (0.15, 0.35),  # potencial realizado hoje (Bell/Chetty: inventores x4 com exposicao igual -> ~25%)
    "eta":    (0.04, 0.15),  # ganho anual por tutoria (Nigeria 0,23 DP em 6 semanas; meta-analise 0,29 DP)
    "delta":  (0.01, 0.06),  # atrofia anual por substituicao (Kosmyna 2025, "divida cognitiva")
    "homog":  (0.10, 0.45),  # perda de diversidade com uso substitutivo (Doshi & Hauser 2024)
    "lam":    (0.20, 0.60),  # peso da amplitude de participacao na novidade (Hong & Page; Woolley)
    "sigma":  (0.02, 0.30),  # novidade que a IA gera sozinha (auto-jogo, simulacao, laboratorio robotico)
    "kappa":  (0.30, 0.90),  # penalidade de colapso quando o sintetico domina (Shumailov 2024; Gerstgrasser 2024)
    "rho":    (-2.0, -0.5),  # complementaridade computacao x dados (CES; <0 = gargalo)
    "beta":   (0.5, 2.0),    # "ideias mais dificeis de achar" (Bloom et al. 2020)
    "custo":  (0.00, 0.30),  # fracao da computacao desviada para desenvolver humanos (contra-argumento)
    "eps":    (0.10, 0.60),  # bonus de novidade de ambientes fora da Terra
}

def sortear(rng):
    return {k: rng.uniform(a, b) for k, (a, b) in FAIXAS.items()}

def ces(c, v, rho, w=0.5):
    return (w * c ** rho + (1 - w) * v ** rho) ** (1.0 / rho)

def simular(cen, p, rmax_override=None, sigma_override=None):
    alpha = cen["alpha"]; rmax = cen["rmax"] if rmax_override is None else rmax_override
    sigma = p["sigma"] if sigma_override is None else sigma_override
    s_r = p["s0"]              # potencial realizado de quem e alcancado
    s0 = p["s0"]               # de quem nao e alcancado (fica parado)
    C = 1.0; V = 1.0; A = 1.0; K = 1.0
    H0 = None
    serie = []
    for t in range(ANOS + 1):
        N = 8.2 + 1.5 * (1 - math.exp(-t / 25.0))                 # bilhoes de pessoas
        r = rmax * (1 - math.exp(-t * math.log(2) / cen["tr"]))   # alcance
        u = min(1.0, 0.3 + 0.7 * (1 - math.exp(-t / 8.0)))        # intensidade de uso da IA
        # --- IA -> humano: tutoria melhora com a capacidade da IA (com teto) ---
        eta_ef = p["eta"] * min(3.0, A ** 0.15)
        s_r += alpha * eta_ef * (1 - s_r) - (1 - alpha) * p["delta"] * u * s_r
        s_r = max(0.01, min(0.99, s_r))
        pot = r * s_r + (1 - r) * s0                               # potencial medio da humanidade
        # --- humano -> dados novos ---
        diversidade = 1 - p["homog"] * u * (1 - alpha)
        amplitude = (r * s_r + (1 - r) * s0 * 0.3) / s0            # quantos participam de fato
        espaco = 1.0
        if cen["espaco"] and t >= 19:
            espaco = 1 + p["eps"] * min(1.0, (t - 19) / 31.0)
        H = N * pot * diversidade * max(0.05, amplitude) ** p["lam"] * espaco
        if H0 is None: H0 = H
        Qh = 0.06 * H / H0                                         # fluxo humano (6%/ano do estoque de 2026)
        Qs = sigma * A ** 0.5                                      # novidade auto-gerada pela IA
        phi = Qs / (Qs + Qh)
        V += Qh + Qs * (1 - p["kappa"] * phi)                      # acumular, com penalidade de colapso
        # --- computacao cresce rapido no inicio e desacelera ---
        C *= 1 + 0.9 * math.exp(-t / 12.0) + 0.05
        A = ces(C * (1 - p["custo"] * alpha), V, p["rho"])   # ajudar custa computacao
        # --- conhecimento da civilizacao: IA + perguntas humanas, ideias mais dificeis ---
        K += 0.05 * (A ** 0.3) * ((H / H0) ** 0.5) * K ** (1 - p["beta"])   # Jones: dK = esforco^l * K^phi, phi<1
        serie.append(dict(ano=ANO0 + t, A=A, V=V, pot=pot, H=H / H0, K=K))
    return serie

def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)

def main(n=3000, seed=20261216):
    rng = random.Random(seed)
    params = [sortear(rng) for _ in range(n)]
    res = {"cenarios": {}, "n": n, "faixas": FAIXAS}
    finais = {}
    for key, cen in CENARIOS.items():
        Aend, Vend, potend, Kend = [], [], [], []
        trajs = {"A": [[] for _ in range(ANOS + 1)], "pot": [[] for _ in range(ANOS + 1)]}
        for p in params:
            s = simular(cen, p)
            Aend.append(s[-1]["A"]); Vend.append(s[-1]["V"]); potend.append(s[-1]["pot"]); Kend.append(s[-1]["K"])
            for t, x in enumerate(s):
                trajs["A"][t].append(math.log10(x["A"])); trajs["pot"][t].append(x["pot"])
        finais[key] = Aend
        res["cenarios"][key] = {
            "nome": cen["nome"],
            "A_2076_mediana": st.median(Aend), "A_p10": pct(Aend, .1), "A_p90": pct(Aend, .9),
            "V_2076_mediana": st.median(Vend),
            "potencial_2076_mediana": st.median(potend), "pot_p10": pct(potend, .1), "pot_p90": pct(potend, .9),
            "K_2076_mediana": st.median(Kend),
            "logA_mediana_por_ano": [st.median(x) for x in trajs["A"]],
            "logA_p10_por_ano": [pct(x, .1) for x in trajs["A"]],
            "logA_p90_por_ano": [pct(x, .9) for x in trajs["A"]],
            "pot_mediana_por_ano": [st.median(x) for x in trajs["pot"]],
        }
    # Comparacao pareada: mesma premissa, politica diferente
    def razao(a, b):
        rs = [x / y for x, y in zip(finais[a], finais[b])]
        return {"mediana": st.median(rs), "p10": pct(rs, .1), "p90": pct(rs, .9),
                "prob_maior": sum(1 for x in rs if x > 1) / len(rs)}
    res["comparacoes"] = {
        "Pleno_vs_Substituicao": razao("S4_Pleno", "S1_Substituicao"),
        "Pleno_vs_Atual": razao("S4_Pleno", "S2_Atual"),
        "Pleno_vs_Elite": razao("S4_Pleno", "S3_Elite"),
        "Espaco_vs_Pleno": razao("S5_Pleno_Espaco", "S4_Pleno"),
    }
    # "Quanto ajudar, quanto evolui": curva dose-resposta (alcance de 0% a 100%)
    curva = []
    base = CENARIOS["S4_Pleno"]
    sub = [simular(CENARIOS["S1_Substituicao"], p)[-1]["A"] for p in params[:800]]
    for rmax in [i / 10 for i in range(11)]:
        Ar = [simular(base, p, rmax_override=rmax)[-1]["A"] for p in params[:800]]
        rs = [a / b for a, b in zip(Ar, sub)]
        curva.append({"alcance": rmax, "A_mediana": st.median(Ar), "ganho_vs_subst_mediana": st.median(rs),
                      "p10": pct(rs, .1), "p90": pct(rs, .9)})
    res["dose_resposta"] = curva
    # Onde o argumento falha: novidade auto-gerada (sigma) alta demais
    limiar = []
    for sg in [0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.6, 3.2]:
        rs = []
        for p in params[:800]:
            a = simular(CENARIOS["S4_Pleno"], p, sigma_override=sg)[-1]["A"]
            b = simular(CENARIOS["S1_Substituicao"], p, sigma_override=sg)[-1]["A"]
            rs.append(a / b)
        limiar.append({"sigma": sg, "ganho_mediana": st.median(rs), "prob_pleno_melhor": sum(1 for x in rs if x > 1) / len(rs)})
    res["sensibilidade_sigma"] = limiar
    return res

if __name__ == "__main__":
    r = main()
    with open("results_seed20261216.json", "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    for k, v in r["cenarios"].items():
        print(f"{k:18s} A2076 med={v['A_2076_mediana']:.3g} [{v['A_p10']:.3g}-{v['A_p90']:.3g}]  pot={v['potencial_2076_mediana']:.2f}  K={v['K_2076_mediana']:.3g}")
    print(json.dumps(r["comparacoes"], indent=1))
    for c in r["dose_resposta"]: print(c)
    for c in r["sensibilidade_sigma"]: print(c)
