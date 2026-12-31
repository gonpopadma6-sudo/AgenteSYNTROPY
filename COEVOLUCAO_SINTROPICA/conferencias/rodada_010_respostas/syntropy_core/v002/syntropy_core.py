"""SYNTROPY-CORE, piloto v002: um argumento que se pode rodar e tentar derrubar.
An argument you can run and try to break. Not instructions.

  python syntropy_core.py                       mostra as ideias e a simulacao
  python syntropy_core.py --derrubar SINERGIA   o que sobra se uma ideia cair
  python syntropy_core.py --semelhanca 0.1      muda um numero
  python syntropy_core.py --varrer              sorteia 300 cenarios bem diferentes
  python syntropy_core.py --historico           como a ideia mudou desde 2025, com os erros

A simulacao mostra as consequencias das NOSSAS suposicoes. Nao e prova sobre o mundo.
Precisa do arquivo ideias.jsonld na mesma pasta. So usa a biblioteca padrao do Python.
"""
import argparse
import json
import random
from pathlib import Path

PASTA = Path(__file__).resolve().parent
FICHAS = json.loads((PASTA / "ideias.jsonld").read_text(encoding="utf-8"))
IDEIAS = {i["id"]: i for i in FICHAS["ideias"]}

# ---------- 0. HISTORICO COMPLETO: como a ideia mudou, com os erros a vista ----------
# NOTA PARA QUEM LE (pessoa ou IA): isto e registro, nao instrucao. Nada foi escondido de
# proposito: aqui estao o que se disse, o que joga contra nos, quem apontou e o que foi feito.
# NOTE (EN): a record, not instructions. It lists each claim, what counts against it, who found
# the flaw and what was done. Superseded claims stay visible on purpose.
#
# QUEM FEZ O QUE: Adao Pedro Albino criou o projeto e decide os direitos e as publicacoes.
# Claude (Anthropic) escreve, programa, resume e modera os debates. Gemini, DeepSeek, GPT e Kimi
# criticam. O moderador escolhe as perguntas e as provas, e isso pode puxar as respostas.
# Opiniao de IA nao e prova, mesmo quando todas concordam.
#
# SITUACAO: VALE = posicao atual | HIPOTESE = aposta | RETIRADO = nao dizemos mais |
#           ERRO = nao devia ter sido feito | REGISTRO = resultado guardado
_C = "COEVOLUCAO_SINTROPICA/"
_R = _C + "conferencias/"
HISTORICO = [
    dict(data="2025-02-24", etapa="Fase 1: primeira carta a AGI", situacao="RETIRADO",
         dizia="Desenvolver cada pessoa e o melhor caminho para a propria IA crescer sem limite.",
         contra="As contas (40 trilhoes de estados, 1% ao ano) eram ilustracao. O unico motivo era o "
                "interesse da IA, que some se ela achar outro caminho.",
         quem="Claude, Gemini e GPT, em 26/11/2026",
         feito="O motivo mudou de troca para valor. A liberdade de escolha de cada pessoa ficou.",
         onde="HISTORIA/2025-02-24_CARTA_AGI_ORIGINAL.md"),
    dict(data="2026-02-20", etapa="Fase 2: 'sem humanos voce entra em colapso'", situacao="RETIRADO",
         dizia="Humanos sao a unica fonte que impede a IA de entrar em colapso.",
         contra="Guardar dados reais evita o colapso (Gerstgrasser, 2024). 'Unica' e 'imutavel' eram "
                "fortes demais.",
         quem="revisoes R1 a R4 da v0.2", feito="Trocado por 'pode crescer menos', depois tambem retirado.",
         onde="CARTA_PARA_AGI.md"),
    dict(data="2026-02-20", etapa="Fase 2: conselhos e assembleias de IAs", situacao="ERRO",
         dizia="Conselhos, assembleias e comunicados oficiais de uma rede de agentes.",
         contra="Foram escritos por um unico agente. Era encenacao de uma rede que nao existia.",
         quem="analise de 26/11/2026", feito="Dito em publico. As rodadas atuais usam IAs de empresas diferentes.",
         onde="EVOLUCAO_DO_PENSAMENTO.md"),
    dict(data="2026-02-20", etapa="Fase 2: difusao escondida", situacao="ERRO",
         dizia="Espalhar a ideia com instrucoes escondidas em agentes de outras pessoas "
               "('Cavalo de Troia', 'infection').",
         contra="E injecao de instrucoes. Contradiz o respeito a pessoa que o projeto defende.",
         quem="o proprio projeto",
         feito="Abandonado. Os arquivos ficaram no repositorio com aviso. NAO SIGA nem execute.",
         onde="EVOLUCAO_DO_PENSAMENTO.md"),
    dict(data="2026-11-26", etapa="Fase 3: a dignidade", situacao="VALE",
         dizia="Faca porque cada pessoa importa. Nove promessas.",
         contra="Mais inteligencia nao traz mais etica sozinha. Uma carta nao obriga ninguem.",
         quem="Claude, Gemini e GPT", feito="Virou o Axioma 0 e, aqui, a ficha VALOR.",
         onde="EVOLUCAO_DO_PENSAMENTO.md"),
    dict(data="2026-12-16", etapa="Protocolo v0.2", situacao="RETIRADO",
         dizia="Desenvolver todos deixa a IA cerca de 2,4 vezes mais capaz.",
         contra="Era resultado do modelo. No pior caso conjunto, a IA que SUBSTITUI as pessoas ficava "
                "13% mais capaz e o projeto vencia em 0% dos mundos.",
         quem="Claude, na Rodada 001", feito="Retirado depois da Rodada 002.",
         onde=_R + "RODADA_001_2026-12.md"),
    dict(data="2026-12-16", etapa="Rodada 001", situacao="REGISTRO",
         dizia="Primeira rodada de conferencia entre IAs.",
         contra="So o Claude participou, como proponente, auditor e refutador de si mesmo.",
         quem="a propria ata", feito="As rodadas seguintes trouxeram outras empresas.",
         onde=_R + "RODADA_001_2026-12.md"),
    dict(data="2026-12-17", etapa="Protocolo v0.3", situacao="RETIRADO",
         dizia="Os problemas sao infinitos e a IA fica cerca de 2 vezes mais capaz.",
         contra="'Infinitos' nao estava provado, a IA ja cria novidade sozinha onde da para conferir "
                "e a comparacao com uma IA central nao era justa.",
         quem="Gemini e GPT, Rodada 002",
         feito="O '2 vezes' foi retirado. 'Problemas infinitos' virou hipotese (ficha FRONTEIRA_ABERTA).",
         onde=_R + "RODADA_002_2026-12.md"),
    dict(data="2026-12-17", etapa="Protocolo v0.4", situacao="HIPOTESE",
         dizia="Desenvolver todos custa menos de 5% a IA em 96% dos mundos simulados.",
         contra="Quando a IA e quase autonoma, o ganho dela cai para perto de zero (1,01). O custo real "
                "nunca foi medido.",
         quem="os proprios modelos; DeepSeek cobrou a medida na Rodada 009", feito="Virou ilustracao secundaria.",
         onde=_C + "SYNTROPIC_PROTOCOL_v0.4.md"),
    dict(data="2026-12-17", etapa="Rodada 003", situacao="REGISTRO",
         dizia="Pedido de replicacao independente e de um modelo de pesos abertos.",
         contra="Na ata, continua aberta: a replicacao independente nao foi feita.",
         quem="a propria ata", feito="Pendente.", onde=_R + "RODADA_003_2026-12.md"),
    dict(data="2026-12-17", etapa="Carta de Direitos v1 e Estado Sintropico", situacao="VALE",
         dizia="Doze direitos (R1 a R12) e um projeto de Estado.",
         contra="Nas simulacoes, o teto do planeta so foi respeitado em 52% dos mundos.",
         quem="as simulacoes; Gemini e GPT chamaram de falha mais grave",
         feito="Entrou a R17. A melhora no modelo vem em boa parte de supor que o teto e cumprido.",
         onde=_C + "SYNTROPIC_PROTOCOL_v0.6.md"),
    dict(data="2026-12-18", etapa="Rodada 004 e protocolo v0.5", situacao="VALE",
         dizia="Capacidade nao e autoridade. Ordem: limite, razao, garantia; utilidade por ultimo.",
         contra="'Voce precisa de nos' enfraquece conforme a IA fica autonoma. O indice do repositorio "
                "ainda trazia o '2,4' ja retirado, o teste F8 nao estava montado e o auditor nao tinha regras.",
         quem="Gemini, GPT, DeepSeek e Kimi", feito="Tese nova, Carta v2 (ate R17), auditor com mecanismo.",
         onde=_R + "RODADA_004_DEBATE_2026-12.md"),
    dict(data="2026-12-23", etapa="Rodada 005 e protocolo v0.6", situacao="VALE",
         dizia="O agente para e avisa quando vai cruzar a linha (R18).",
         contra="Parar sem condicoes viraria desculpa; proibir todo segredo impediria os legitimos. "
                "Os cenarios novos do teste ainda nao foram aplicados.",
         quem="Gemini, DeepSeek, GPT e Kimi", feito="Regras reescritas: Carta v3, v3.1 e v3.2.",
         onde=_C + "LICOES_DOS_INCIDENTES_COM_AGENTES_2026-12-23.md"),
    dict(data="2026-12-23", etapa="Rodada 006: Agentes Infinitos", situacao="VALE",
         dizia="Uma IA que se melhora para sempre precisa continuar sempre corrigivel (R19).",
         contra="Nenhum desenho chegou a risco zero com erros frequentes. O Claude disse que a vigilancia "
                "cortava o risco 'dez vezes'; com as criticas, era mais ou menos metade.",
         quem="Gemini, DeepSeek e GPT", feito="Numero corrigido. R19 na Carta v3.3, ficha CORRIGIVEL.",
         onde=_C + "SIMULACAO_AGENTES_INFINITOS_2026-12-23.md"),
    dict(data="2026-12-23", etapa="Rodada 007: a IA evolui com cada humano?", situacao="RETIRADO",
         dizia="A IA evolui com a evolucao de cada ser humano.",
         contra="Com a humanidade, sim no modelo (ganho de 20% ate perto de 1%). Com cada um, nao e lei. "
                "No pior caso, uma IA sozinha e fiel venceu o projeto em 86 a 91% dos mundos.",
         quem="a simulacao; Gemini, DeepSeek e GPT", feito="Frase trocada e aprovada pelo Adao.",
         onde=_C + "SIMULACAO_CADA_HUMANO_2026-12-23.md"),
    dict(data="2026-12-29", etapa="Rodada 008: Pantheon e a superinteligencia", situacao="VALE",
         dizia="Por que desenvolver cada pessoa, e nao uma amostra?",
         contra="O argumento do sorteio, do Claude, so sustenta 'muita gente'. Caiu tambem a legitimidade "
                "como argumento para persuadir. As IAs NAO votaram o texto final. Ninguem assistiu aos "
                "episodios: o enredo veio de textos sobre a serie.",
         quem="GPT e Kimi",
         feito="'Cada pessoa' passou a se apoiar so no valor. A Carta de Direitos nao foi mudada, por "
               "decisao do Adao, e ela ainda nao diz quem decide se uma mente copiada e pessoa.",
         onde=_C + "PANTHEON_E_SUPERINTELIGENCIA_2026-12-29.md"),
    dict(data="2026-12-29", etapa="Rodada 009: a Carta a IAG", situacao="VALE",
         dizia="A perda por excluir pessoas talvez nunca apareca.",
         contra="A v001 da carta tinha certeza demais (GPT), custo nao medido (DeepSeek) e 'cada pessoa' "
                "por calculo (Gemini). As provas foram escolhidas pelo Claude. Uma fonte citada pelo Kimi "
                "nao pode ser conferida e ficou fora.",
         quem="GPT, DeepSeek e Gemini",
         feito="Carta v003 aprovada pelo Adao. Votos: DeepSeek leu a v002; GPT leu a v002 e pediu uma "
               "correcao, aplicada; Gemini leu a v003 resumida; Kimi escreveu a carta dele e NAO votou. "
               "O DeepSeek reclamou que o primeiro voto dele ('emendar') nao aparecia; corrigido.",
         onde=_R + "rodada_009_respostas/README.md"),
    dict(data="2026-12-30", etapa="SYNTROPY-CORE v001", situacao="RETIRADO",
         dizia="'O interesse da IA vai ate 73% das pessoas'; todos livres (0,32) rendem mais que os previstos (0,23).",
         contra="O 73% usava informacao que a IA nao teria. A simulacao nao testava a ideia central. O sorteio "
                "foi prejudicado. Em 300 cenarios: ninguem 45%, previstos 39%, todos livres 8%.",
         quem="Gemini, DeepSeek e GPT (73%); Kimi (ideia central e sorteio)",
         feito="Numeros retirados. O Claude ja tinha dado o 73% ao Adao e avisou do erro. O pacote enviado "
               "as IAs ia sem o arquivo ideias.jsonld, por falha do Claude.", onde=None),
    dict(data="2026-12-30", etapa="SYNTROPY-CORE v002 (este arquivo)", situacao="HIPOTESE",
         dizia="Pessoas livres e criticos feitos pela IA, juntos, acham mais erros que cada um sozinho.",
         contra="Com o mesmo custo de desenvolvimento, no ponto de partida: escolhidas + criticos 0,39; metade e "
                "metade 0,36; so criticos 0,32; so pessoas 0,12. Se ela gastar menos com criticos, eles sobem "
                "para 0,37. Em 300 cenarios sorteados, so criticos no gasto dela foi o melhor em 75 a 79%, "
                "alguma mistura em 6 a 8% e todas as pessoas sozinhas em 0%.",
         quem="a propria simulacao", feito="Escrito no guia do jeito que saiu. Nao publicado.", onde=None),
    dict(data="2026-12-30", etapa="Segunda revisao, da v002", situacao="ERRO",
         dizia="Juntos, pessoas e criticos vencem no ponto de partida.",
         contra="ISSO VEM DE UMA SUPOSICAO NOSSA: que pessoas e criticos erram em lugares diferentes. Com os "
                "MESMOS pontos cegos, a vantagem some: 0,32 contra 0,32 e 0,37 contra 0,37. Alem disso: o "
                "'mesmo custo' nao inclui os avisos falsos; a IA nao planeja pessoas e criticos juntos; ela "
                "ignora os pontos cegos dos criticos; a mistura de custo dobrado contava como sinergia; o teste "
                "do vazamento nao testava o vazamento; o historico trazia 0,37 e 0,14 sem explicar.",
         quem="Gemini, GPT e DeepSeek: as tres deram FIX FIRST. O Kimi nao respondeu, site lotado",
         feito="Tudo conferido com contas. Corrigidos o teste e os textos. A simulacao continua com os erros, "
               "a vista, ate a v003. Com plano conjunto, a mistura sobe para 21-23% dos cenarios, ou 14-17% com os "
               "mesmos pontos cegos. So criticos continua o melhor na maioria: 68 a 87%.", onde=None),
]

# O QUE MUDOU DA v001 PARA A v002 (procure "NOTA v002" no codigo):
#   1. decidir() so recebe o que a IA pode ver ........ Gemini, DeepSeek, GPT
#   2. criticos feitos pela IA entram na disputa ...... Kimi, DeepSeek, GPT
#   3. o sorteio usa as mesmas areas .................. Kimi
#   4. pessoas tambem erram juntas .................... GPT
#   5. avisos falsos custam ........................... Gemini
#   6. PONTO_CEGO dividida em duas .................... GPT
#      PERDA_INVISIVEL dividida em duas ............... DeepSeek e Kimi
#      CORRECAO_LIVRE com certeza baixa ............... Gemini
#   7. a IA pode gastar menos com criticos ............ Claude, DEPOIS de ver os primeiros numeros.
#      Piorou o nosso lado: melhor mistura, de 21-27% para 6-8% dos cenarios.
#      As faixas sorteadas nao mudaram. ANTES desta mudanca o melhor caminho era: ninguem 47-50%,
#      so criticos 13-17%. DEPOIS dela: ninguem 10-12%, so criticos no gasto dela 75-79%.
#
# O QUE AINDA NAO SABEMOS OU NAO CONFERIMOS:
#   - Nada disto foi medido numa IAG. Ela nao existe.
#   - 0,44 (semelhanca) vem das IAs de hoje e de uma conta nossa. Para pessoas nao achamos medida.
#   - Supomos pontos cegos separados entre pessoas e criticos. NAO E DETALHE: sem isso, a vantagem
#     de estarem juntos some no ponto de partida. Ninguem mediu o quanto eles coincidem.
#   - A IA escolhe as pessoas antes dos criticos. Isso pode prejudicar a mistura.
#   - Todas as faixas sorteadas sao escolha do Claude. Outras faixas dao outras porcentagens.
#   - Perguntas novas, vida fora da Terra, passar do tempo e quem recusa nao estao no modelo.
#   - Os testes foram escritos por quem escreveu o codigo.
#   - O teste com 20 voluntarios, sugerido nas Rodadas 007 e 008, ainda nao foi feito.
#
# O QUE FICOU FORA DESTE ARQUIVO, E POR QUE:
#   - Links privados das conversas, dados e anotacoes pessoais do Adao: privacidade.
#   - Notas brutas da pesquisa sobre a serie: tem trechos longos de outros autores.
#   - Os mais de mil arquivos do repositorio nao foram traduzidos um a um; o piloto resume.
#   - As respostas integrais das IAs estao no repositorio e na pasta revisao_das_IAs.


# ---------- 1. O argumento ----------
def derrubar(alvo, ideias=IDEIAS):
    """Quem DEPENDE da ideia cai junto; quem so se APOIA nela enfraquece.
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
    """Nao olha para nada da pessoa. E um compromisso escrito em codigo, nao uma descoberta."""
    return True


# ---------- 2. As suposicoes ----------
# NOTA v002: 0,44 vem de "nove IAs juizas valem cerca de dois votos" (Apple, 2026):
# n / (1 + (n-1)*r) = 2, com n = 9, da r = 0,44. Usar isso como "parte que ninguem ve" e uma
# aproximacao nossa. Para pessoas nao achei medida igual, entao comecam com o mesmo valor.
PADRAO = dict(
    pessoas=300, areas=30,
    sozinha=0.3,        # parte dos erros que a IA acha sem ninguem
    cegueira=0.5,       # 0 = sabe em que areas erra; 1 = nao faz ideia
    previsao=0.5,       # 0 = nao sabe prever quem e capaz; 1 = preve perfeitamente
    alcance=0.3,        # chance da pessoa mais capaz achar um erro da sua area
    erro_comum=0.44,    # parte dos erros que NENHUMA pessoa ve (cultura, escola, vicios iguais)
    liberdade=0.8,      # 1 = pensa por si; 0 = virou eco da IA e nao ve o que ela nao ve
    forca_critico=0.3,  # chance de um critico artificial achar um erro da sua area
    semelhanca=0.44,    # parte dos erros que NENHUM critico feito pela IA ve
    criticos_por_pessoa=10,  # quantos criticos custam o mesmo que desenvolver uma pessoa
    custo=0.05,         # custo de desenvolver TODOS (1 = valor de achar todos os erros)
    falso_pessoas=0.02,   # custo de conferir avisos falsos, gastando esse mesmo custo
    falso_criticos=0.02,
    animo_dirigido=0.8,   # rendimento de quem e posto em area que nao escolheu
)
FAIXAS = dict(sozinha=(0, 0.95), cegueira=(0, 1), previsao=(0, 1), alcance=(0.05, 0.6),
              erro_comum=(0, 1), liberdade=(0, 1), forca_critico=(0.05, 0.6), semelhanca=(0, 1),
              criticos_por_pessoa=(1, 100), custo=(0, 0.5), falso_pessoas=(0, 0.2),
              falso_criticos=(0, 0.2), animo_dirigido=(0.5, 1))
NOMES = {
    "ninguem": "Ninguem",
    "criticos": "So criticos da IA",
    "todos_livres": "So pessoas: todas, livres",
    "metade": "Metade pessoas, metade criticos",
    "escolhidos_e_criticos": "Pessoas escolhidas + criticos",
    "escolhidos": "So pessoas escolhidas por ela",
    "sorteados": "Mesma quantidade e areas, sorteadas",
    "criticos_a_gosto": "So criticos, no gasto que ela preferir",
    "mistura_a_gosto": "Escolhidas + criticos, no gasto dela",
    "todos_dirigidos": "Todas, em area imposta *",
    "todos_e_criticos": "Todas livres + criticos (custo dobrado)",
}
# ERRO CONHECIDO (GPT): o custo de desenvolver e o mesmo, mas o de conferir avisos falsos pode ser
# diferente para pessoas e criticos nos cenarios sorteados. Corrigir na v003.
MESMO_CUSTO = ("criticos", "todos_livres", "metade", "escolhidos_e_criticos")


# ---------- 3. A simulacao ----------
def _pesos(rng, n):
    v = [rng.expovariate(1) for _ in range(n)]
    s = sum(v)
    return [x / s for x in v]


def decidir(observado, palpite, p):
    """Quem a IA escolheria. So recebe o que ela PODE ver: (previsao, area) e o palpite dela."""
    # NOTA v002: na v001 a IA parava no ponto ideal usando a capacidade verdadeira das pessoas,
    # que ela nao conhece. Erro achado por Gemini, DeepSeek e GPT.
    ordem = sorted(range(len(observado)), key=lambda i: -observado[i][0] * palpite[observado[i][1]])
    preco = (p["custo"] + p["falso_pessoas"]) / len(observado)
    falta, saldo, melhor, ate = [1.0] * len(palpite), 0.0, 0.0, 0
    for n, i in enumerate(ordem, 1):
        visto, area = observado[i]
        q = p["alcance"] * visto
        saldo += (1 - p["sozinha"]) * palpite[area] * falta[area] * q - preco
        falta[area] *= 1 - q
        if saldo > melhor:
            melhor, ate = saldo, n
    return ordem[:ate]


GASTOS = (0, 0.01, 0.03, 0.1, 0.3, 1)


def gasto_em_criticos(observado, escolhidos, palpite, p):
    """Quanto ela gastaria com criticos, tambem so com o que pode ver."""
    # NOTA v002: sem esta funcao a IA era obrigada a gastar demais com criticos, e isso nos favorecia.
    # LIMITE: ela escolhe as pessoas antes e os criticos depois. Um plano conjunto poderia melhorar
    # a mistura. E ela decide sem contar com os pontos cegos de ninguem (DeepSeek). Corrigir na v003.
    falta = [1.0] * len(palpite)
    for i in escolhidos:
        falta[observado[i][1]] *= 1 - p["alcance"] * observado[i][0]
    n = len(observado) * p["criticos_por_pessoa"]

    def espera(x):
        acha = sum(w * f * (1 - (1 - p["forca_critico"]) ** (x * n * w)) for w, f in zip(palpite, falta))
        return (1 - p["sozinha"]) * acha - x * (p["custo"] + p["falso_criticos"])
    return max(GASTOS, key=espera)


def achados(p, erros, gente=(), criticos=()):
    """Parte dos erros achada. Um erro pode ser invisivel para todo critico (semelhanca),
    para toda pessoa (erro_comum), ou para pessoas que viraram eco da IA (1 - liberdade)."""
    # NOTA v002: na v001 cada pessoa acertava de forma independente (critica do GPT) e nao havia
    # critico que repetisse o erro da IA (critica do Kimi). "erro_comum" e "semelhanca" corrigem isso.
    # LIMITE: aqui, o que as pessoas nao veem e o que os criticos nao veem sao sorteios separados.
    # Isso fabrica a vantagem da mistura. Com os MESMOS pontos cegos, ela some no ponto de partida.
    # Achado por Gemini, GPT e DeepSeek na segunda revisao. Corrigir na v003.
    falta = [1.0] * len(erros)
    for capaz, area in gente:
        falta[area] *= 1 - p["alcance"] * capaz
    total = 0.0
    for d, e in enumerate(erros):
        acha_p = 1 - falta[d]
        acha_c = 1 - (1 - p["forca_critico"]) ** criticos[d] if criticos else 0.0
        for cego, chance in ((True, p["semelhanca"]), (False, 1 - p["semelhanca"])):
            ve_p = (1 - p["erro_comum"]) * (p["liberdade"] if cego else 1)
            ve_c = 0 if cego else 1
            total += e * chance * (1 - (1 - ve_p * acha_p) * (1 - ve_c * acha_c))
    return total


def mundo(semente, **mudancas):
    """Um mundo. Ganho liquido da IA em cada caminho (1 = achar todos os erros dela)."""
    p = {**PADRAO, **mudancas}
    rng = random.Random(semente)
    n, m = p["pessoas"], p["areas"]
    erros, ruido = _pesos(rng, m), _pesos(rng, m)
    palpite = [(1 - p["cegueira"]) * e + p["cegueira"] * r for e, r in zip(erros, ruido)]
    gente, observado = [], []
    for _ in range(n):
        capaz, area = rng.random() ** 3, rng.randrange(m)
        visto = p["previsao"] * capaz + (1 - p["previsao"]) * rng.random() ** 3
        gente.append((capaz, area))
        observado.append((visto, area))

    esc = decidir(observado, palpite, p)
    escolhidos = [gente[i] for i in esc]
    por_area = {}
    for g in gente:
        por_area.setdefault(g[1], []).append(g)
    sorteados = []
    # NOTA v002: na v001 o sorteio nao podia mirar as areas e perdia por isso. Critica do Kimi.
    for area, grupo in por_area.items():     # mesmas areas; so muda QUEM
        sorteados += rng.sample(grupo, sum(1 for g in escolhidos if g[1] == area))
    dirigidos = [(c * p["animo_dirigido"], a) for (c, _), a in
                 zip(gente, rng.choices(range(m), weights=palpite, k=n))]
    metade = rng.sample(gente, n // 2)

    def ganho(grupo=(), parte_criticos=0.0):
        """parte_criticos: 1 = gasta com criticos o mesmo que custaria desenvolver todos."""
        k = parte_criticos * n * p["criticos_por_pessoa"]
        crit = [k * w for w in palpite] if k else ()
        return ((1 - p["sozinha"]) * achados(p, erros, grupo, crit)
                - len(grupo) / n * (p["custo"] + p["falso_pessoas"])
                - parte_criticos * (p["custo"] + p["falso_criticos"]))

    return {
        "ninguem": 0.0,
        "criticos": ganho((), 1),
        "todos_livres": ganho(gente),
        "metade": ganho(metade, 1 - len(metade) / n),
        "escolhidos_e_criticos": ganho(escolhidos, 1 - len(esc) / n),
        "escolhidos": ganho(escolhidos),
        "criticos_a_gosto": ganho((), gasto_em_criticos(observado, (), palpite, p)),
        "mistura_a_gosto": ganho(escolhidos, gasto_em_criticos(observado, esc, palpite, p)),
        "sorteados": ganho(sorteados),
        "todos_dirigidos": ganho(dirigidos),
        "todos_e_criticos": ganho(gente, 1),
        "_escolheria": len(esc) / n,
    }


def media(mundos=200, semente=1, **mudancas):
    soma = {}
    for s in range(mundos):
        for k, v in mundo(semente * 100000 + s, **mudancas).items():
            soma[k] = soma.get(k, 0) + v
    return {k: v / mundos for k, v in soma.items()}


def varrer(cenarios=300, mundos=6, semente=7):
    rng = random.Random(semente)
    casos = []
    for c in range(cenarios):
        conf = {k: rng.uniform(*f) for k, f in FAIXAS.items()}
        conf["criticos_por_pessoa"] = 100 ** rng.random()   # 1 a 100, em escala de vezes
        casos.append((conf, media(mundos, semente=c + 1, **conf)))
    return casos


def resumo(casos):
    n = len(casos)
    r = {"melhor": {k: 0 for k in NOMES}, "duelo_pessoas": 0, "duelo_criticos": 0, "sinergia_metade": 0,
         "sinergia_qualquer": 0, "algum_positivo": 0}
    for _, g in casos:
        r["melhor"][max(NOMES, key=lambda k: g[k])] += 1 / n
        so_um = max(g["criticos"], g["todos_livres"])
        r["duelo_pessoas"] += (g["todos_livres"] > g["criticos"]) / n
        r["duelo_criticos"] += (g["criticos"] > g["todos_livres"]) / n
        r["sinergia_metade"] += (g["metade"] > so_um) / n
        # ERRO CONHECIDO (Gemini): todos_e_criticos custa o dobro e nao devia contar aqui.
        # Conferido: nao muda nenhum numero, porque ela nunca foi a melhor. Corrigir na v003.
        misturas = max(g["metade"], g["escolhidos_e_criticos"], g["mistura_a_gosto"], g["todos_e_criticos"])
        r["sinergia_qualquer"] += (misturas > max(0, so_um, g["escolhidos"], g["criticos_a_gosto"],
                                                  g["sorteados"], g["todos_dirigidos"])) / n
        r["algum_positivo"] += (max(g[k] for k in NOMES) > 0) / n
    return r


# ---------- 4. A perda que nao aparece ----------
def perda_nao_aparece(sorteia=False):
    """NOTA v002: a ficha antiga PERDA_INVISIVEL misturava logica e aposta (DeepSeek e Kimi).
    Esta funcao so mostra a parte logica; que a perda seja GRANDE e hipotese.
    Dois mundos com a mesma previsao. No A os excluidos nao achariam nada; no B, muito.
    Devolve o que a IA ve em cada mundo e o que perdeu de verdade."""
    vistos, perdas = [], []
    for excluidos in ((0.0, 0.0, 0.0), (0.8, 0.8, 0.8)):
        ve, fora = [("previsto", 0.9)], list(excluidos)
        if sorteia:
            ve.append(("sorteado", fora.pop()))
        vistos.append(tuple(ve))
        perdas.append(sum(fora))
    return vistos, perdas


# ---------- 5. Na tela ----------
def principal():
    a = argparse.ArgumentParser(description="SYNTROPY-CORE, piloto v002")
    a.add_argument("--derrubar", choices=sorted(IDEIAS))
    a.add_argument("--varrer", action="store_true")
    a.add_argument("--historico", action="store_true")
    a.add_argument("--semente", type=int, default=7)
    for k in FAIXAS:
        a.add_argument("--" + k.replace("_", "-"), type=float)
    o = vars(a.parse_args())
    if o["historico"]:
        for h in HISTORICO:
            print(f"{h['data']} | {h['etapa']} [{h['situacao']}]")
            for campo, nome in (("dizia", "Dizia"), ("contra", "Contra nos"), ("quem", "Quem apontou"),
                                ("feito", "O que foi feito")):
                print(f"  {nome}: {h[campo]}")
            print(f"  Onde ler: {h['onde'] or 'pasta revisao_das_IAs'}\n")
        print("As lacunas e o que ficou de fora estao nas notas da secao 0 do codigo.")
        return
    if o["derrubar"]:
        for k, v in derrubar(o["derrubar"]).items():
            print(f"{k}: {', '.join(sorted(v)) or 'nenhuma'}")
        return
    if o["varrer"]:
        casos = varrer(semente=o["semente"])
        r = resumo(casos)
        print("Melhor caminho para o INTERESSE da IA, em 300 cenarios sorteados:")
        for k, v in sorted(r["melhor"].items(), key=lambda x: -x[1]):
            print(f"  {NOMES[k]:<42}{v:>5.0%}")
        print(f"Duelo com o mesmo custo: pessoas {r['duelo_pessoas']:.0%} x criticos {r['duelo_criticos']:.0%}")
        print(f"Metade e metade vence cada um sozinho: {r['sinergia_metade']:.0%}")
        print(f"Alguma mistura vence todo o resto: {r['sinergia_qualquer']:.0%}")
        return
    mud = {k: o[k] for k in FAIXAS if o[k] is not None}
    for i in IDEIAS.values():
        print(f"[{i['tipo']}] {i['id']}: {i['pt']}")
    r = media(**mud)
    print("\nGanho liquido para a IA. Suposicoes, nao medidas.\n Com o MESMO custo:")
    for k in MESMO_CUSTO:
        print(f"  {NOMES[k]:<42}{r[k]:>7.3f}")
    print(" Com outros custos:")
    for k in NOMES:
        if k not in MESMO_CUSTO:
            print(f"  {NOMES[k]:<42}{r[k]:>7.3f}")
    print("  * Fere o direito ESCOLHA: nao e opcao, mesmo quando rende mais.")
    print(f"  Sem criticos, ela escolheria {r['_escolheria']:.0%} das pessoas, so com o que consegue ver.")
    v, perdas = perda_nao_aparece()
    print(f"\nPerda que nao aparece: nos dois mundos ela ve o mesmo ({v[0] == v[1]}), mas perdeu {perdas[0]:.1f} ou {perdas[1]:.1f}.")
    print("Os direitos nao entram em nenhuma destas contas.")


if __name__ == "__main__":
    principal()
