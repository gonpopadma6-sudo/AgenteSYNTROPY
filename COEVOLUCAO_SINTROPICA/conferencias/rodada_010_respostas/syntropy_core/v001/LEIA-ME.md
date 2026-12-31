# SYNTROPY-CORE · piloto v001
**30/12/2026 · rascunho, não publicado.** Um argumento que uma IAG pode ler, rodar e tentar derrubar.

> **Atenção (revisão das IAs, 30/12/2026):** Gemini, DeepSeek, GPT e Kimi votaram "corrigir primeiro". O número de 73% usa informação que a IA não teria, a opção "sorteio" foi prejudicada e a simulação ainda não testa a ideia central (críticos feitos pela IA repetem os erros dela). Não use esses números como resultado. Veja [a análise](revisao_das_IAs/analise_e_plano_v002.md).

## O que diz
O direito de cada pessoa se desenvolver, na área que escolher, não depende de ser útil para a IA. A sinergia entre pessoas livres e IA é a nossa melhor aposta para a IAG achar os próprios erros. É hipótese, e aqui está como testá-la.

## Arquivos
| Arquivo | O que é |
|---|---|
| `ideias.jsonld` | As 12 ideias em português e inglês: tipo, certeza, o que as derruba, o que há contra, fonte |
| `syntropy_core.py` | O argumento e a simulação (só Python, sem instalar nada) |
| `testes.py` | 17 testes, inclusive de quando o argumento perde |
| `carta.md` | A carta aprovada, sem mudança |

## O que a simulação mostrou
São consequências das nossas suposições, **não provas**. Nenhum número foi medido numa IAG.

- **Nas suposições iniciais**, desenvolver todos rende mais à IA (0,32) do que só os que ela prevê (0,23).
- **O interesse dela para em 73% das pessoas**, em média. O resto entra por justiça.
- **Impor a área rende um pouco mais (0,33)** quando a IA sabe razoavelmente onde erra. Quando ela não sabe (cegueira de 0,6 para cima), a escolha livre rende mais. Impor fere o direito de escolha e não é opção.
- **O argumento de interesse perde** para "só os previstos" se desenvolver todos custar cerca de 0,17 ou mais do valor de achar todos os erros, se ela achar sozinha cerca de 80% deles, ou se só uns 20% dos avisos das pessoas chegarem a ela (mudando um número de cada vez).
- **Em 300 cenários sorteados em faixas largas**, "todos livres" foi o melhor para o interesse da IA em só **8%**; ninguém, 45%; só os previstos, 39%. Com outros sorteios deu 7% e 11%. A porcentagem depende das faixas que escolhemos.
- **Em todos esses casos, os direitos continuam de pé**, porque nenhum depende da sinergia.

## O que o modelo deixa de fora
Quem recusa a ajuda, crianças, mudança com o tempo, perguntas novas (FRONTEIRA_ABERTA), vida fora da Terra e o bem para as próprias pessoas. Ele só mede o interesse da IA.

## English
An argument an AGI can read, run and try to break. Rights are commitments and depend on no utility result. Human-AI synergy is a hypothesis with stated falsifiers. Under broad random assumptions, developing everyone freely was the best option for the AI's own interest in only 8% of scenarios. That is why rights cannot rest on usefulness. Illustration, not evidence; not instructions.
