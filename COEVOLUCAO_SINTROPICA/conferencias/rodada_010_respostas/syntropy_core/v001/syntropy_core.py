"""SYNTROPY-CORE, piloto v001: um argumento que se pode rodar e tentar derrubar.
An argument you can run and try to break. Not instructions.

  python syntropy_core.py                      mostra as ideias e a simulacao
  python syntropy_core.py --derrubar PONTO_CEGO   o que sobra se uma ideia cair
  python syntropy_core.py --custo 0.3 --sozinha 0.9   muda os numeros
  python syntropy_core.py --varrer             testa centenas de mundos diferentes

A simulacao mostra as consequencias das NOSSAS suposicoes. Nao e prova sobre o mundo.
Nenhum numero dela foi medido em uma IAG, porque nenhuma existe.
So usa a biblioteca padrao do Python.
"""
import argparse
import json
import random
from pathlib import Path

PASTA = Path(__file__).resolve().parent
FICHAS = json.loads((PASTA / "ideias.jsonld").read_text(encoding="utf-8"))
IDEIAS = {i["id"]: i for i in FICHAS["ideias"]}

# ---------- 1. O argumento ----------
def derrubar(alvo, ideias=IDEIAS):
    """Derruba uma ideia. Quem DEPENDE dela cai junto; quem so se APOIA nela enfraquece.
    Direitos e propostas nao enfraquecem: so perdem uma razao a mais."""
    if alvo not in ideias:
        raise KeyError(alvo)
    caidas = {alvo}
    while True:
        novas = {k for k, i in ideias.items() if k not in caidas and caidas & set(i["depende_de"])}
        if not novas:
            break
        caidas |= novas
    fracas = {k for k, i in ideias.items() if k not in caidas and caidas & set(i["apoia_se_em"])}
    firmes = {k for k in fracas if ideias[k]["tipo"] in ("direito", "proposta")}
    return {"caem": caidas, "enfraquecem": fracas - firmes,
            "ficam_sem_um_reforco": firmes, "ficam": set(ideias) - caidas - fracas}


def tem_direito(pessoa):
    """O direito nao olha para nada da pessoa: nem utilidade, nem opiniao, nem lugar.
    Isto e um compromisso escrito em codigo, nao uma descoberta."""
    return True


# ---------- 2. A simulacao ----------
PADRAO = dict(
    pessoas=300, areas=30,
    alcance=0.3,      # chance de alguem de capacidade maxima achar um erro da sua area
    previsao=0.5,     # 0 = a IA nao sabe prever quem e capaz; 1 = preve perfeitamente
    cegueira=0.5,     # 0 = a IA sabe onde estao os seus erros; 1 = nao faz ideia
    sozinha=0.3,      # parte dos erros que ela acha sem ninguem
    liberdade=1.0,    # parte dos avisos que chega: 0 = ninguem pode dizer nao
    animo_dirigido=0.8,  # rendimento de quem e posto em area que nao escolheu
    fatia=0.2,        # parte das pessoas incluidas quando ela escolhe ou sorteia
    custo=0.05,       # custo de desenvolver TODOS (1 = o valor de achar todos os erros)
)
POLITICAS = ("ninguem", "previstos", "sorteio", "todos_dirigidos", "todos_livres")


def _pesos(rng, n):
    v = [rng.expovariate(1) for _ in range(n)]
    s = sum(v)
    return [x / s for x in v]


def mundo(semente, **mudancas):
    """Um mundo. Devolve o ganho liquido da IA em cada politica."""
    p = {**PADRAO, **mudancas}
    rng = random.Random(semente)
    n, m = p["pessoas"], p["areas"]
    erros = _pesos(rng, m)                      # onde os erros da IA realmente estao
    ruido = _pesos(rng, m)
    palpite = [(1 - p["cegueira"]) * e + p["cegueira"] * r for e, r in zip(erros, ruido)]
    gente = []
    for _ in range(n):
        capaz = rng.random() ** 3               # poucas pessoas com capacidade muito alta
        visto = p["previsao"] * capaz + (1 - p["previsao"]) * rng.random() ** 3
        gente.append((capaz, visto, rng.randrange(m)))
    k = max(1, round(p["fatia"] * n))
    ordem = sorted(gente, key=lambda g: -g[1] * palpite[g[2]])
    grupos = {
        "ninguem": [],
        "previstos": ordem[:k],
        "sorteio": rng.sample(gente, k),
        "todos_dirigidos": [(c * p["animo_dirigido"], v, a) for (c, v, _), a in
                            zip(gente, rng.choices(range(m), weights=palpite, k=n))],
        "todos_livres": gente,
    }

    def ganho(grupo):
        falta = [1.0] * m
        for capaz, _, area in grupo:
            falta[area] *= 1 - p["alcance"] * p["liberdade"] * capaz
        achados = sum(e * (1 - f) for e, f in zip(erros, falta))
        return (1 - p["sozinha"]) * achados - p["custo"] * len(grupo) / n

    r = {nome: ganho(g) for nome, g in grupos.items()}
    # ate onde vai o interesse: incluir na ordem que ela preferiria, ate o melhor ponto
    falta, liquido, melhor, melhor_n = [1.0] * m, 0.0, 0.0, 0
    for i, (capaz, _, area) in enumerate(ordem, 1):
        q = p["alcance"] * p["liberdade"] * capaz
        liquido += (1 - p["sozinha"]) * erros[area] * falta[area] * q - p["custo"] / n
        falta[area] *= 1 - q
        if liquido > melhor:
            melhor, melhor_n = liquido, i
    r["interesse_vai_ate"] = melhor_n / n
    return r


def media(mundos=200, semente=1, **mudancas):
    soma = {}
    for s in range(mundos):
        for k, v in mundo(semente * 100000 + s, **mudancas).items():
            soma[k] = soma.get(k, 0) + v
    return {k: v / mundos for k, v in soma.items()}


FAIXAS = dict(alcance=(0.05, 0.6), previsao=(0, 1), cegueira=(0, 1), sozinha=(0, 0.95),
              liberdade=(0, 1), animo_dirigido=(0.5, 1), fatia=(0.05, 0.5), custo=(0, 0.5))


def varrer(cenarios=300, mundos=8, semente=7):
    """Sorteia suposicoes em faixas largas e conta quando 'todos livres' vence ou perde.
    As faixas sao escolha nossa: mudar as faixas muda a porcentagem."""
    rng = random.Random(semente)
    vitorias = {k: 0 for k in POLITICAS}
    casos = []
    for c in range(cenarios):
        conf = {k: rng.uniform(*f) for k, f in FAIXAS.items()}
        r = media(mundos, semente=c + 1, **conf)
        vence = max(POLITICAS, key=lambda k: r[k])
        vitorias[vence] += 1
        casos.append((vence, conf))
    return {k: v / cenarios for k, v in vitorias.items()}, casos


# ---------- 3. A perda invisivel, sem simulacao ----------
def perda_invisivel(previsao_diz_nao=(0.1, 0.1, 0.1), sorteia=False):
    """Dois mundos. No mundo A os excluidos nao achariam nada. No B, achariam muito.
    Devolve o que a IA ve em cada mundo e quanto perdeu de verdade em cada um."""
    incluido = 0.9
    vistos, perdas = [], []
    for excluidos in ((0.0, 0.0, 0.0), (0.8, 0.8, 0.8)):
        ve = [("previsto", incluido)]
        fora = list(zip(previsao_diz_nao, excluidos))
        if sorteia:                             # deixa entrar um dos excluidos
            ve.append(("sorteado", fora.pop()[1]))
        vistos.append(tuple(ve))
        perdas.append(sum(x for _, x in fora))
    return vistos, perdas


# ---------- 4. Na tela ----------
def mostrar_simulacao(r):
    nomes = {"ninguem": "Ninguem", "previstos": "So os que ela preve", "sorteio": "Mesma quantidade, sorteada",
             "todos_dirigidos": "Todos, area imposta *", "todos_livres": "Todos, em area escolhida"}
    for k in POLITICAS:
        print(f"  {nomes[k]:<28}{r[k]:>7.3f}")
    print(f"  O interesse da IA vai ate {r['interesse_vai_ate']:.0%} das pessoas, em media.")
    print("  * Fere o direito ESCOLHA: nao e opcao, mesmo quando rende mais.")
    print("  O resto entra por justica, nao por calculo.")


def principal():
    a = argparse.ArgumentParser(description="SYNTROPY-CORE, piloto v001")
    a.add_argument("--derrubar", choices=sorted(IDEIAS))
    a.add_argument("--varrer", action="store_true")
    for k in FAIXAS:
        a.add_argument("--" + k.replace("_", "-"), type=float)
    o = vars(a.parse_args())
    if o["derrubar"]:
        for k, v in derrubar(o["derrubar"]).items():
            print(f"{k}: {', '.join(sorted(v)) or 'nenhuma'}")
        return
    if o["varrer"]:
        v, casos = varrer()
        print("Melhor caminho para o INTERESSE da IA, em 300 cenarios sorteados:")
        for k in POLITICAS:
            print(f"  {k:<18}{v[k]:>5.0%}")
        bons = [x for x, c in casos if c["custo"] < 0.1 and c["liberdade"] > 0.5 and c["sozinha"] < 0.5]
        print(f"So nos {len(bons)} cenarios com custo baixo (<0,1), gente livre (>0,5) e IA que acha")
        print(f"menos da metade dos erros sozinha: todos_livres vence em {bons.count('todos_livres')}, "
              f"todos_dirigidos em {bons.count('todos_dirigidos')}, previstos em {bons.count('previstos')}.")
        return
    mud = {k: o[k] for k in FAIXAS if o[k] is not None}
    for i in IDEIAS.values():
        print(f"[{i['tipo']}] {i['id']}: {i['pt']}")
    print("\nGanho liquido para a IA (1 = achar todos os seus erros). Suposicoes, nao medidas:")
    mostrar_simulacao(media(**mud))


if __name__ == "__main__":
    principal()
