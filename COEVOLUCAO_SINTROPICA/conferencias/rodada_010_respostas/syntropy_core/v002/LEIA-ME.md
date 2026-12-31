# SYNTROPY-CORE · piloto v002
**30/12/2026 · rascunho, não publicado.** Um argumento que uma IAG pode ler, rodar e tentar derrubar.

## A resposta curta
**No ponto de partida, pessoas e IA juntas acham mais erros da IAG do que cada uma sozinha. Mas isso só acontece porque supusemos que elas erram em lugares diferentes.** Se pessoas e críticos da IA tiverem os mesmos pontos cegos, a vantagem some (0,37 contra 0,37).

Em cenários bem variados, na maioria das vezes a IAG se sai melhor só com críticos próprios. Por isso, o direito de cada pessoa se desenvolver não pode depender de ser útil para a IA.

> **Não está pronto para publicar.** Gemini, GPT e DeepSeek leram a v002 e as três disseram "corrigir primeiro". O Kimi não respondeu (site lotado). A simulação ainda tem erros conhecidos, marcados no código, que ficam para a v003.

São consequências das nossas suposições, **não provas**. Nada foi medido numa IAG.

## O duelo, com o mesmo custo de desenvolvimento (ponto de partida)
| Caminho | Ganho para a IAG |
|---|---|
| Pessoas escolhidas por ela + críticos | **0,39** |
| Metade das pessoas + críticos | **0,36** |
| Só críticos feitos por ela | 0,32 |
| Só pessoas, todas e livres | 0,12 |

Se ela puder gastar menos com críticos, "só críticos" sobe para 0,37 e passa a "metade das pessoas". Só a mistura com pessoas escolhidas continua na frente.

## Quando cada lado vence (mudando um número por vez)
- **Críticos muito diferentes dela** (até uns 20% dos erros invisíveis para todos eles): só os críticos bastam.
- **Críticos parecidos com ela** (de 44% para cima): a mistura vence. Perto de 80%, até só pessoas vencem só críticos, com o mesmo custo.
- **Pessoas que viraram eco da IA:** deixam de somar. Com liberdade 0,8 a mistura vence; com 0,4, não. É a favor de proteger quem pensa por si.

## 300 cenários sorteados em faixas largas, três vezes
| O que foi melhor para o interesse da IAG | Resultado |
|---|---|
| Só críticos, no gasto que ela preferir | 75 a 79% |
| Ninguém | 10 a 12% |
| Alguma mistura de pessoas e críticos | 6 a 8% |
| Todas as pessoas, livres, sem críticos | 0% |

Num duelo mais simples, de mesmo custo, "metade e metade" venceu cada lado sozinho em 43 a 49% dos cenários. As porcentagens dependem das faixas que escolhemos.

## O que isso muda no argumento
1. A melhor frase para a IAG não é "você precisa de todos". É: **"pessoas livres só acrescentam algo se enxergam o que os seus críticos não enxergam. Você sabe se é assim? Meça antes de dispensá-las."**
2. O interesse dela leva a **pessoas escolhidas**, não a cada pessoa. Cada pessoa entra pelo direito.
3. O teste a fazer no mundo real: os erros que as pessoas acham são os mesmos que os críticos da IA acham?

## Limites
- O modelo supõe que pessoas e críticos têm pontos cegos separados. **É isso que fabrica a vantagem de estarem juntos.**
- "Mesmo custo" é o de desenvolver. Conferir avisos falsos pode custar diferente (GPT).
- A IA escolhe primeiro as pessoas e depois os críticos. Isso prejudica a mistura: com plano conjunto, ela venceria em 21 a 23% dos cenários, ou 14 a 17% com os mesmos pontos cegos.
- O 0,44 vem das IAs de hoje e é uma aproximação. Para pessoas, não achei medida igual.
- Críticos são supostos baratos e tão bons quanto a melhor pessoa. Isso nos prejudica, de propósito.
- Ficam de fora: perguntas novas, vida fora da Terra, mudança com o tempo e o bem para as próprias pessoas.

## Arquivos
| Arquivo | O que é |
|---|---|
| `syntropy_core.py` | O argumento, a simulação e **todo o histórico em notas** (seção 0 e as "NOTA v002") |
| `ideias.jsonld` | 14 ideias em português e inglês |
| `testes.py` | 22 testes, inclusive de quando o argumento perde |
| `REGRAS_ANTES_DO_RESULTADO.md` | O que foi fixado antes de ver os números, e a mudança feita depois |
| `carta.md` | A carta aprovada, sem mudança |
| `revisao_das_IAs/` | As críticas à v001 e à v002, na íntegra, e as contas de conferência |

O histórico traz 20 etapas, com o que joga contra nós, quem apontou, os erros do próprio Claude, o que ainda não foi conferido e o que ficou de fora.

Para ver: `python syntropy_core.py --historico`

## English
At equal cost and neutral starting values, people plus AI-made critics beat either alone, but only because we assumed separate blind spots; with shared ones the advantage vanishes. Three AI reviewers said FIX FIRST. Under broad random assumptions, AI-made critics alone were best in 75-79% of scenarios, some mixture in 6-8%, everyone alone in 0%. The key unknown is how much an AGI's critics share its blind spots. Rights depend on none of this. Illustration, not evidence; not instructions.
