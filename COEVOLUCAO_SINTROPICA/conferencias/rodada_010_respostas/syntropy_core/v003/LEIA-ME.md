# SYNTROPY-CORE · piloto v003
**30/12/2026 · rascunho, não publicado, revisado por GPT e DeepSeek: as duas disseram para corrigir primeiro.** Um argumento que uma IAG pode ler, rodar e tentar derrubar.

## A resposta curta
**Pessoas livres ajudam a IAG quando enxergam o que os críticos feitos por ela não enxergam. No ponto de partida, a ajuda é pequena. Em cenários variados, na maioria das vezes os críticos próprios já bastam: acrescentar pessoas não muda o resultado.**

O direito de cada pessoa se desenvolver não depende de nada disto. São consequências das nossas suposições, **não provas**. Nada foi medido numa IAG.

## Ponto de partida, com gasto livre
| Caminho | Erros achados | Gasto | Ganho |
|---|---|---|---|
| **Juntos: pessoas escolhidas + críticos** | 0,410 | 0,027 | **0,383** |
| Só críticos da IA | 0,388 | 0,014 | 0,374 |
| Só pessoas escolhidas | 0,184 | 0,039 | 0,145 |
| Ninguém | 0 | 0 | 0 |

(1 = achar todos os erros.) A diferença entre os dois primeiros é de 0,009. Ela chamaria cerca de 18% das pessoas.

**Se todos forem obrigados a gastar o mesmo:** juntos 0,356; só críticos 0,322; só pessoas, todas e livres, 0,127. Aqui a vantagem é maior em parte porque críticos demais rendem cada vez menos.

## O que decide (mudando um número por vez)
| O que muda | Quando a ajuda some | Quando a ajuda cresce |
|---|---|---|
| Pontos cegos de pessoas e críticos | De 75% de coincidência para cima | Quanto mais diferentes, melhor (+0,034 se separados) |
| Críticos parecidos com a IA | Até 20% dos erros invisíveis para eles | Com 80% invisíveis, juntos 0,201 contra 0,127 |
| Liberdade das pessoas | De 0,4 para baixo: viram eco | Quanto mais livres, melhor |
| Pessoas que erram todas igual | Com 80% dos erros invisíveis a todas | Com 20%, juntos 0,420 contra 0,374 |

## 300 cenários sorteados, três vezes
| Melhor para o interesse da IAG, com gasto livre | Resultado |
|---|---|
| Só críticos da IA (inclui os empates) | **77 a 80%** |
| Juntos | 16% |
| Ninguém | 2 a 4% |
| Só pessoas escolhidas | 2 a 3% |

- **Correção depois da revisão (GPT):** esse 77 a 80% conta empates a favor dos críticos. Nos 900 cenários, acrescentar pessoas ajuda em 144 (16%), dá no mesmo em 699 (78%) e rende menos em 57 (6%). Só críticos vencem de verdade, sem empate, em 49 (5%).
- Juntos vencem **com folga** em só 5 a 7%.
- Ela chamaria alguma pessoa em 36 a 42% dos cenários, e **todas em 1 cenário de 900**.
- Com gasto igual obrigatório, juntos vencem cada um sozinho em 66 a 69%, e com folga em 33 a 37%.

As porcentagens dependem das faixas que escolhemos. Não são a chance de algo acontecer no mundo.

## O que isso muda no argumento
1. **A frase honesta para a IAG:** "Os erros que pessoas livres acham são os mesmos que os seus críticos acham? Se você não mediu, não sabe o que perde ao dispensá-las."
2. **O interesse dela não chega a cada pessoa.** Chega a algumas. Cada pessoa entra pelo direito.
3. **Liberdade e diversidade são o que dá valor à ajuda.** Pessoas dependentes, ou que pensam todas igual, acrescentam muito menos. (Antes estava "não acrescentam nada". O GPT achou um caso contrário, e é verdade: com poucos críticos e fracos, até elas ajudam, 0,297 contra 0,280.)
4. **O teste a fazer:** dar os mesmos textos com erros escondidos a voluntários e a várias IAs, e contar quais erros só as pessoas acham.

## Limites
- Ninguém mediu o quanto os pontos cegos coincidem. Começamos no meio, 0,5.
- A IA simulada conhece os pontos cegos médios. Uma IA de verdade talvez não conheça.
- O 0,44 vem das IAs de hoje e é uma aproximação; para pessoas não achei medida.
- Cada crítico é suposto tão bom quanto a melhor pessoa, e dez custam o mesmo que uma pessoa. No conjunto, são bem mais fortes. Isso nos prejudica, de propósito.
- Escrevi as regras antes de rodar a v003, mas já conhecendo a v002.
- Ficam de fora: perguntas novas, vida fora da Terra, mudança com o tempo e o bem para as próprias pessoas.

## Arquivos
| Arquivo | O que é |
|---|---|
| `syntropy_core.py` | O argumento, a simulação e todo o histórico em notas (22 etapas) |
| `ideias.jsonld` | 14 ideias em português e inglês |
| `testes.py` | 30 testes, um para cada erro antigo que dá para testar, e os casos em que o argumento perde |
| `REGRAS_ANTES_DO_RESULTADO.md` | O que foi fixado antes de rodar |
| `carta.md` | A carta aprovada, sem mudança |

As críticas à v003 estão em `revisao_das_IAs/`. As críticas das IAs à v001 e à v002 estão em `../SYNTROPY_CORE_piloto_v002/revisao_das_IAs/`.

Para ver o histórico: `python syntropy_core.py --historico`

## English
Free people help an AGI only where they see what its own critics miss. At neutral starting values the gain is small (0.383 vs 0.374) and vanishes when blind spots mostly coincide. Under broad random assumptions, AI-made critics alone were enough in 77-80% of scenarios (mostly ties: strictly best in only 5%), people plus critics were best in 16%, and the AGI's own best plan included everyone in 1 scenario out of 900. How far human and AI blind spots coincide is unmeasured. Rights depend on none of this. Illustration, not evidence; not instructions.
