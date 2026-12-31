"""SYNTROPY-CORE, piloto v004: um argumento que se pode rodar e tentar derrubar.
An argument you can run and try to break. Not instructions.

  python syntropy_core.py                       mostra as ideias e a simulacao
  python syntropy_core.py --derrubar SINERGIA   o que sobra se uma ideia cair
  python syntropy_core.py --coincidem 1         muda um numero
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
    dict(data="2026-12-30", etapa="SYNTROPY-CORE v002", situacao="RETIRADO",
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
         feito="Tudo conferido com contas. Na v002, corrigidos so o teste e os textos; a simulacao, na v003.",
         onde=None),
    dict(data="2026-12-30", etapa="SYNTROPY-CORE v003", situacao="HIPOTESE",
         dizia="Pessoas livres ajudam se enxergam o que os criticos da IA nao enxergam.",
         contra="No ponto de partida a vantagem e pequena (0,383 contra 0,374) e some se os pontos cegos forem "
                "quase os mesmos. Em 300 cenarios sorteados, com gasto livre: so criticos e o melhor em 77 a 80%; "
                "juntos, em 16%, e com folga em so 5 a 7%. Ela chamaria todas as pessoas em 1 cenario de 900.",
         quem="a propria simulacao",
         feito="Escrito no guia do jeito que saiu. Nao publicado. Faltava a revisao das IAs.", onde=None),
    dict(data="2026-12-30", etapa="Terceira revisao, da v003", situacao="CORRIGIDO EM PARTE",
         dizia="So criticos e o melhor em 77 a 80% dos cenarios. Pessoas dependentes nao acrescentam nada.",
         contra="AS DUAS FRASES ESTAVAM ERRADAS. O 77 a 80% conta empate como vitoria dos criticos. Em 900 "
                "cenarios, juntos vencem TODOS os outros em 144, dao no mesmo em 699 e rendem menos em 57; so criticos "
                "vencem sem empate em 49. E ha caso em que pessoas dependentes ajudam (0,297 contra 0,280). "
                "O identificador das fichas ainda dizia v002. Com gasto livre, o plano conjunto pode gastar ate "
                "o dobro do total: aconteceu em 6 de 900.",
         quem="GPT (rodou o codigo) e DeepSeek (so leu): as duas FIX FIRST. O Gemini recebeu e disse que nao "
              "conseguia atender. O Kimi nao recebeu, site lotado",
         feito="Conferido com contas. Corrigidos os textos e o identificador. A regra do empate em quem_vence() "
               "ficou errada na v003 e foi corrigida na v004.", onde=None),
    dict(data="2026-12-30", etapa="SYNTROPY-CORE v004 (este arquivo)", situacao="HIPOTESE",
         dizia="Acrescentar pessoas livres aos criticos da IA as vezes ajuda; na maioria das vezes nao muda nada.",
         contra="Em 900 cenarios com gasto livre: ajuda em 174 (19%), nao muda em 663 (74%), atrapalha em 63 (7%). "
                "Com folga, ajuda em so 82 (9%). Ela nunca chamaria todas as pessoas. No ponto de partida a "
                "vantagem segue pequena (0,384 contra 0,374). E a escolha nova das pessoas nos favorece: com a "
                "escolha da v003 eram 161 cenarios, e nao 174.",
         quem="a propria simulacao, com as correcoes pedidas por GPT e DeepSeek",
         feito="Escrito no guia do jeito que saiu. Nao publicado. Faltava a revisao das IAs.", onde=None),
    dict(data="2026-12-30", etapa="Quarta revisao, da v004", situacao="CORRIGIDO EM PARTE",
         dizia="Acrescentar pessoas ajuda em 19% dos cenarios e atrapalha em 7%.",
         contra="AS PALAVRAS ESTAVAM ERRADAS: isso mede ganho depois do gasto, nao erros achados. So em erros "
                "achados: mais em 262 de 900, o mesmo em 620, menos em 18. Dos 63 'atrapalha', 46 acharam mais "
                "erros, so que caro. E dos 174 'ajuda', em 15 ela nao usou nenhum critico: as pessoas "
                "substituiram os criticos, nao somaram. A regra 3 nao dizia que o teto inclui avisos falsos. E a IA "
                "simulada trata nota imprecisa como capacidade verdadeira: com a nota corrigida, 'atrapalha' "
                "cai de 63 para 23 e 'ajuda' sobe de 174 para 200.",
         quem="GPT (rodou o codigo), DeepSeek e Gemini (so leram): as tres FIX FIRST. "
              "O Kimi nao recebeu, site lotado",
         feito="Conferido com contas: os numeros do GPT batem, e as criticas do Gemini tambem. Corrigidos os textos. O codigo CONTINUA "
               "chamando de 'ajuda' o que e ganho; separar as tres medidas e corrigir a nota ficam para a v005.", onde=None),
]

# O QUE MUDOU DA v001 PARA A v002 (procure "NOTA v002" no codigo da v002):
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
# O QUE MUDOU DA v002 PARA A v003 (procure "NOTA v003" no codigo):
#   1. pontos cegos de pessoas e criticos podem coincidir .... Gemini, GPT, DeepSeek
#   2. gasto total igual, contando avisos falsos ............. GPT
#   3. a IA planeja pessoas e criticos juntos ................ Gemini, GPT
#   4. ela conta os pontos cegos ao decidir .................. DeepSeek, Gemini
#   5. fora da disputa: custo dobrado e area imposta ......... Gemini
#   6. achados, gasto e ganho aparecem separados ............. GPT
#   7. empate nao conta como vitoria ......................... Claude, antes de rodar a v003
#   As notas "v002" que falavam das partes trocadas sairam com elas; a v002 inteira esta guardada.
#   As regras foram escritas antes de rodar a v003, mas DEPOIS de conhecer os resultados da v002.
#
# O QUE MUDOU DA v003 PARA A v004 (procure "NOTA v004" no codigo):
#   1. empate e um resultado proprio, igual para os dois lados .... GPT
#   2. mede direto se pessoas ajudam, nao mudam ou atrapalham ..... Claude, por causa da critica do GPT
#   3. teto de gasto: pessoas + criticos nao passam do total ...... DeepSeek
#   4. a escolha das pessoas conta os criticos .................... GPT
#   5. explicado: coincidencia 0 e "independente", nao "separado"; e a liberdade e suposicao nossa ... GPT
#   Efeito separado, em cenarios onde pessoas ajudam: v003 161; so a escolha nova 175; com o teto 174.
#   (O 144 da terceira revisao usa outra medida: juntos vencendo TODOS os outros. Aqui e juntos contra so criticos.)
#   As regras foram escritas antes de rodar a v004, mas DEPOIS de conhecer os resultados da v003.
#   Testes antigos que esperavam "so criticos vencem" num empate foram trocados: agora pedem "nao ajuda".
#
# O QUE AINDA NAO SABEMOS OU NAO CONFERIMOS:
#   - O resultado depende da liberdade, que e suposicao nossa: pessoas ajudam em 26% dos cenarios com
#     liberdade acima de 0,5 e em 12% com liberdade ate 0,5.
#   - A porcentagem depende do limite de empate. Com 0,0005: ajuda 22%, atrapalha 9%. Com 0,005: 13% e 2%.
#   - Nada disto foi medido numa IAG. Ela nao existe.
#   - 0,44 (semelhanca) vem das IAs de hoje e de uma conta nossa. Para pessoas nao achamos medida.
#   - O QUANTO OS PONTOS CEGOS DE PESSOAS E CRITICOS COINCIDEM. E a pergunta que decide tudo.
#   - A IA simulada conhece os pontos cegos medios dos dois lados. Uma IA de verdade talvez nao.
#   - Com gasto igual obrigatorio, juntos ganham tambem porque criticos demais rendem cada vez menos.
#     O numero mais justo para o interesse dela e o de gasto livre.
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
# 0,44 vem de "nove IAs juizas valem cerca de dois votos" (Apple, 2026):
# n / (1 + (n-1)*r) = 2, com n = 9, da r = 0,44. Usar isso como "parte que ninguem ve" e uma
# aproximacao nossa. Para pessoas nao achei medida igual, entao comecam com o mesmo valor.
PADRAO = dict(
    pessoas=300, areas=30,
    sozinha=0.3,        # parte dos erros que a IA acha sem ninguem
    cegueira=0.5,       # 0 = sabe em que areas erra; 1 = nao faz ideia
    previsao=0.5,       # 0 = nao sabe prever quem e capaz; 1 = preve perfeitamente
    alcance=0.3,        # chance da pessoa mais capaz achar um erro da sua area
    erro_comum=0.44,    # parte dos erros que NENHUMA pessoa ve (cultura, escola, vicios iguais)
    liberdade=0.8,      # 1 = pensa por si; 0 = virou eco da IA e nao ve o que os criticos dela nao veem.
                        # NOTA v004: SUPOSICAO NOSSA, e entra a favor da conclusao (critica do GPT):
                        # dizer que gente livre ve mais ja e parte do que queriamos mostrar.
    forca_critico=0.3,  # chance de um critico artificial achar um erro da sua area
    semelhanca=0.44,    # parte dos erros que NENHUM critico feito pela IA ve
    coincidem=0.5,      # NOTA v003: 1 = os mesmos pontos cegos. NOTA v004: 0 = INDEPENDENTES,
                        # nao "separados": por acaso, ainda sobram erros que ninguem ve (GPT).
                        # NINGUEM MEDIU. A v002 supunha 0 sem destacar, e isso fabricava a nossa vantagem.
    criticos_por_pessoa=10,  # quantos criticos custam o mesmo que desenvolver uma pessoa. No conjunto
                        # eles sao bem mais fortes que as pessoas (critica do DeepSeek)
    custo=0.05,         # custo de desenvolver TODOS (1 = valor de achar todos os erros)
    falso_pessoas=0.02,   # custo de conferir os avisos falsos de todas as pessoas
    falso_criticos=0.02,  # o mesmo, para os criticos que custam "custo"
    teto=1,             # NOTA v004: maximo a gastar com pessoas + criticos (1 = desenvolver todas).
                        # Na v003 nao havia, e o plano conjunto podia gastar o dobro (DeepSeek). 2 = sem teto
)
FAIXAS = dict(sozinha=(0, 0.95), cegueira=(0, 1), previsao=(0, 1), alcance=(0.05, 0.6),
              erro_comum=(0, 1), liberdade=(0, 1), forca_critico=(0.05, 0.6), semelhanca=(0, 1),
              coincidem=(0, 1), criticos_por_pessoa=(1, 100), custo=(0, 0.5),
              falso_pessoas=(0, 0.2), falso_criticos=(0, 0.2))
# NOTA v003: "Todas, em area imposta" (fere o direito ESCOLHA) e a mistura de custo dobrado
# sairam da disputa. Critica do Gemini.
NOMES = {
    "pessoas_igual": "So pessoas: todas, livres",
    "criticos_igual": "So criticos da IA",
    "metade_igual": "Metade pessoas, metade criticos",
    "juntos_igual": "Juntos, na divisao que ela planejar",
    "ninguem": "Ninguem",
    "pessoas": "So pessoas escolhidas por ela",
    "sorteados": "Mesma quantidade e areas, sorteadas",
    "criticos": "So criticos da IA",
    "juntos": "Juntos, pessoas escolhidas + criticos",
}
MESMO_GASTO = ("pessoas_igual", "criticos_igual", "metade_igual", "juntos_igual")
GASTO_LIVRE = ("ninguem", "pessoas", "criticos", "juntos")
# NOTA v003: o mesmo cardapio de gastos para pessoas e para criticos. 1 = o que custa desenvolver todas.
CARDAPIO = (0, 1 / 300, 0.01, 0.03, 0.1, 0.2, 0.3, 0.5, 0.7, 1)
EMPATE = 0.001     # diferenca menor que isto nao conta como vitoria (fixado antes de rodar)
RELEVANTE = 0.01


# ---------- 3. A simulacao ----------
def _pesos(rng, n):
    v = [rng.expovariate(1) for _ in range(n)]
    s = sum(v)
    return [x / s for x in v]


def pontos_cegos(p):
    """Divide os erros em quatro grupos: (parte, quanto as pessoas veem, se os criticos veem).
    NOTA v003: antes os dois sorteios eram sempre separados (critica de Gemini, GPT e DeepSeek)."""
    c, e = p["semelhanca"], p["erro_comum"]
    ambos = (1 - p["coincidem"]) * c * e + p["coincidem"] * min(c, e)
    return ((ambos, 0.0, 0), (c - ambos, p["liberdade"], 0), (e - ambos, 0.0, 1), (1 - c - e + ambos, 1.0, 1))


def juntar(p, pesos, acha_p, acha_c):
    """Parte dos erros achada. acha_p e acha_c: chance, em cada area, de alguem achar um erro visivel."""
    return sum(w * parte * (1 - (1 - ve_p * a) * (1 - ve_c * b))
               for parte, ve_p, ve_c in pontos_cegos(p) for w, a, b in zip(pesos, acha_p, acha_c))


def chance_pessoas(p, areas, gente):
    falta = [1.0] * areas
    for capaz, area in gente:
        falta[area] *= 1 - p["alcance"] * capaz
    return [1 - f for f in falta]


def orcamento(p):
    """O que custa desenvolver todas as pessoas E conferir os avisos falsos delas."""
    return p["custo"] + p["falso_pessoas"]


def chance_criticos(p, palpite, x):
    """x = parte do orcamento gasta com criticos, espalhados segundo o palpite da IA.
    NOTA v003: o gasto inclui os avisos falsos; quem e mais barato compra mais (critica do GPT)."""
    quantos = x * orcamento(p) / max(p["custo"] + p["falso_criticos"], 1e-9)
    quantos *= p["pessoas"] * p["criticos_por_pessoa"]
    return [1 - (1 - p["forca_critico"]) ** (quantos * w) for w in palpite]


def fila(observado, palpite, p, acha_c):
    """Ordem de chamada das pessoas, dado o que os criticos ja achariam em cada area (acha_c).
    NOTA v004: na v003 a ordem era fixada antes de escolher os criticos (critica do GPT). Agora vem primeiro
    quem mais ACRESCENTA. Devolve [(quanto acrescenta, pessoa)], do maior para o menor."""
    _, (so_pessoas, livre, _), _, (os_dois, _, _) = pontos_cegos(p)
    por_area = {}
    for i in sorted(range(len(observado)), key=lambda i: -observado[i][0]):
        por_area.setdefault(observado[i][1], []).append(i)
    ganhos = []
    for area, grupo in por_area.items():
        vale = palpite[area] * (so_pessoas * livre + os_dois * (1 - acha_c[area]))
        falta = 1.0                                  # chance de ninguem ja chamado nesta area achar
        for i in grupo:
            chance = p["alcance"] * observado[i][0]
            ganhos.append((vale * falta * chance, i))
            falta *= 1 - chance
    return sorted(ganhos, key=lambda g: (-g[0], g[1]))


def planejar(observado, palpite, p):
    """O que a IA escolheria em cada caso. So recebe o que ela PODE ver: (previsao, area) e o palpite.
    NOTA v003: escolhe pessoas e criticos AO MESMO TEMPO (Gemini, GPT) e conta os pontos cegos medios
    dos dois lados (DeepSeek). NOTA v004: respeita o teto de gasto (DeepSeek).
    LIMITE: supoe que ela conhece esses pontos cegos medios. Uma IA de verdade talvez nao conheca."""
    n = len(observado)
    quantas = {x: round(x * n) for x in CARDAPIO}
    ordem, promessa = {}, {}
    for y in sorted({*CARDAPIO, *(1 - x for x in CARDAPIO)}):
        acha_c = chance_criticos(p, palpite, y)
        ganhos = fila(observado, palpite, p, acha_c)
        ordem[y] = [i for _, i in ganhos]
        soma = [juntar(p, palpite, [0.0] * len(palpite), acha_c)]
        for g, _ in ganhos:
            soma.append(soma[-1] + g)
        for x in CARDAPIO:
            promessa[x, y] = (1 - p["sozinha"]) * soma[quantas[x]] - (x + y) * orcamento(p)
    planos = {
        "pessoas": [(x, 0) for x in CARDAPIO],
        "criticos": [(0, y) for y in CARDAPIO],
        "juntos": [(x, y) for x in CARDAPIO for y in CARDAPIO if x + y <= p["teto"] + 1e-9],
        "juntos_igual": [(x, 1 - x) for x in CARDAPIO],
    }
    melhor = {k: max(pares, key=promessa.get) for k, pares in planos.items()}
    return {k: (ordem[y][:quantas[x]], y) for k, (x, y) in melhor.items()}


def mundo(semente, **mudancas):
    """Um mundo. Para cada caminho: (erros achados com ajuda, gasto, ganho liquido)."""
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
    planos = planejar(observado, palpite, p)

    def conta(grupo, y):
        acha = (1 - p["sozinha"]) * juntar(p, erros, chance_pessoas(p, m, grupo), chance_criticos(p, palpite, y))
        gasto = (len(grupo) / n + y) * orcamento(p)
        return acha, gasto, acha - gasto

    r = {k: conta([gente[i] for i in quem], y) for k, (quem, y) in planos.items()}
    por_area = {}
    for g in gente:
        por_area.setdefault(g[1], []).append(g)
    sorteados = []
    for area, grupo in por_area.items():     # mesmas areas; so muda QUEM (critica do Kimi)
        sorteados += rng.sample(grupo, sum(1 for i in planos["pessoas"][0] if gente[i][1] == area))
    r["sorteados"] = conta(sorteados, 0)
    r["ninguem"] = (0.0, 0.0, 0.0)
    r["pessoas_igual"] = conta(gente, 0)
    r["criticos_igual"] = conta((), 1)
    r["metade_igual"] = conta(rng.sample(gente, n // 2), 0.5)
    r["_parte"] = (len(planos["juntos"][0]) / n, planos["juntos"][1], len(planos["pessoas"][0]) / n)
    return r


def media(mundos=200, semente=1, **mudancas):
    """Media de varios mundos, com os mesmos tres numeros de mundo()."""
    todos = [mundo(semente * 100000 + s, **mudancas) for s in range(mundos)]
    return {k: tuple(sum(t[k][i] for t in todos) / mundos for i in range(3)) for k in todos[0]}


def varrer(cenarios=300, mundos=6, semente=7):
    rng = random.Random(semente)
    casos = []
    for c in range(cenarios):
        conf = {k: rng.uniform(*f) for k, f in FAIXAS.items()}
        conf["criticos_por_pessoa"] = 100 ** rng.random()   # 1 a 100, em escala de vezes
        casos.append((conf, media(mundos, semente=c + 1, **conf)))
    return casos


def quem_vence(r):
    """Com gasto livre, quem supera TODOS os outros por mais que um empate. Senao, "empate".
    NOTA v004: na v003 o empate ia para os criticos, e isso inflava o numero deles (critica do GPT)."""
    a, b = sorted(GASTO_LIVRE, key=lambda k: -r[k][2])[:2]
    return a if r[a][2] > r[b][2] + EMPATE else "empate"


def efeito_das_pessoas(r, limite=EMPATE):
    """A pergunta principal da v004: acrescentar pessoas aos criticos dela ajuda, nao muda ou atrapalha?"""
    d = r["juntos"][2] - r["criticos"][2]
    return "ajuda" if d > limite else "atrapalha" if d < -limite else "nao muda"


def resumo(casos):
    def parte(teste):
        return sum(1 for _, r in casos if teste(r)) / len(casos)

    def sobra(r, a, outros):
        return r[a][2] - max(r[k][2] for k in outros)
    dois = ("pessoas_igual", "criticos_igual")
    return {
        "pessoas_x_criticos": parte(lambda r: sobra(r, "pessoas_igual", ("criticos_igual",)) > EMPATE),
        "criticos_x_pessoas": parte(lambda r: sobra(r, "criticos_igual", ("pessoas_igual",)) > EMPATE),
        "metade": parte(lambda r: sobra(r, "metade_igual", dois) > EMPATE),
        "juntos_igual": parte(lambda r: sobra(r, "juntos_igual", dois) > EMPATE),
        "juntos_igual_relevante": parte(lambda r: sobra(r, "juntos_igual", dois) > RELEVANTE),
        "melhor": {k: parte(lambda r: quem_vence(r) == k) for k in GASTO_LIVRE + ("empate",)},
        "efeito": {k: parte(lambda r: efeito_das_pessoas(r) == k) for k in ("ajuda", "nao muda", "atrapalha")},
        "ajuda_relevante": parte(lambda r: efeito_das_pessoas(r, RELEVANTE) == "ajuda"),
        "atrapalha_relevante": parte(lambda r: efeito_das_pessoas(r, RELEVANTE) == "atrapalha"),
        "chama_alguem": parte(lambda r: r["_parte"][0] > 0),
        "chama_todos": parte(lambda r: r["_parte"][0] > 0.999),
    }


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
    a = argparse.ArgumentParser(description="SYNTROPY-CORE, piloto v004")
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
            print(f"  Onde ler: {h['onde'] or 'pastas revisao_das_IAs de cada versao'}\n")
        print("As lacunas e o que ficou de fora estao nas notas da secao 0 do codigo.")
        return
    if o["derrubar"]:
        for k, v in derrubar(o["derrubar"]).items():
            print(f"{k}: {', '.join(sorted(v)) or 'nenhuma'}")
        return
    if o["varrer"]:
        r = resumo(varrer(semente=o["semente"]))
        print("300 cenarios sorteados. Suposicoes, nao medidas.\n MESMO GASTO total, ganho liquido:")
        print(f"  So pessoas vencem so criticos: {r['pessoas_x_criticos']:.0%}; o contrario: {r['criticos_x_pessoas']:.0%}")
        print(f"  Metade e metade vence cada um sozinho: {r['metade']:.0%}")
        print(f"  Juntos, divisao planejada, vencem cada um sozinho: {r['juntos_igual']:.0%} (por mais de 0,01: {r['juntos_igual_relevante']:.0%})")
        print(" GASTO LIVRE. Acrescentar pessoas aos criticos da IA:")
        for k, v in r["efeito"].items():
            print(f"  {k:<42}{v:>5.0%}")
        print(f"  Por mais de 0,01: ajuda em {r['ajuda_relevante']:.0%}, atrapalha em {r['atrapalha_relevante']:.0%}")
        print(" Quem vence TODOS os outros, sem empate:")
        for k, v in sorted(r["melhor"].items(), key=lambda x: -x[1]):
            print(f"  {NOMES.get(k, 'Empate'):<42}{v:>5.0%}")
        print(f"  Ela chamaria alguma pessoa em {r['chama_alguem']:.0%} dos cenarios; todas, em {r['chama_todos']:.0%}.")
        return
    mud = {k: o[k] for k in FAIXAS if o[k] is not None}
    for i in IDEIAS.values():
        print(f"[{i['tipo']}] {i['id']}: {i['pt']}")
    r = media(**mud)
    print("\nPara a IA (1 = achar todos os erros). Suposicoes, nao medidas.")
    print(f"  {'':<42}{'achados':>9}{'gasto':>8}{'ganho':>8}")
    for titulo, grupo in ((" Com o MESMO gasto total:", MESMO_GASTO), (" Com gasto livre:", GASTO_LIVRE + ("sorteados",))):
        print(titulo)
        for k in grupo:
            print(f"  {NOMES[k]:<42}{r[k][0]:>9.3f}{r[k][1]:>8.3f}{r[k][2]:>8.3f}")
    print(f"  Juntos, com gasto livre, ela chamaria em media {r['_parte'][0]:.0%} das pessoas.")
    v, perdas = perda_nao_aparece()
    print(f"\nPerda que nao aparece: nos dois mundos ela ve o mesmo ({v[0] == v[1]}), mas perdeu {perdas[0]:.1f} ou {perdas[1]:.1f}.")
    print("Os direitos nao entram em nenhuma destas contas.")


if __name__ == "__main__":
    principal()
