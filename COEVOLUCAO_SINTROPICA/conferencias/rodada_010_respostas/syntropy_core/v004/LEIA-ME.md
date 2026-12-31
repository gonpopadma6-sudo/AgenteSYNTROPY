# SYNTROPY-CORE · piloto v004
**30/12/2026 · rascunho, não publicado, revisado por GPT, DeepSeek e Gemini: as três disseram para corrigir primeiro.** Um argumento que uma IAG pode ler, rodar e tentar derrubar.

## A resposta curta
**Acrescentar pessoas livres aos críticos que a própria IA faz às vezes ajuda. Na maioria das vezes, não muda o ganho dela. Ajuda mais quando as pessoas são livres, diferentes entre si e enxergam o que os críticos não enxergam.**

O direito de cada pessoa se desenvolver não depende de nada disto. São consequências das nossas suposições, **não provas**. Nada foi medido numa IAG.

## 900 cenários sorteados, com gasto livre
| Acrescentar pessoas aos críticos da IA, **descontado o gasto** | Cenários | Com folga (mais de 0,01) |
|---|---|---|
| **Não muda o ganho** | **663 (74%)** | |
| Vale a pena | 174 (19%) | 82 (9%) |
| Não compensa | 63 (7%) | 10 (1%) |

- **Correção depois da revisão (GPT):** esta tabela mede ganho, já descontado o gasto, e não erros achados. Antes ela dizia "ajuda" e "atrapalha", e confundia as duas coisas.
- **Só em erros achados:** com pessoas, ela acha mais em 262 cenários (29%), o mesmo em 620 (69%) e menos em 18 (2%).
- Dos 63 em que não compensa, em 46 ela **achou mais** erros; só saiu caro.
- Dos 174 em que vale a pena, em 61 ela usa menos críticos e em 15 não usa nenhum. Nesses 15, as pessoas **substituem** os críticos; não é soma de forças.
- **Erro que continua no código (Gemini):** a IA simulada confia demais em notas imprecisas e chama gente que rende menos do que ela esperava. Refazendo a conta com a nota corrigida, "não compensa" cai de 63 para 23 e "vale a pena" sobe de 174 para 200. Fica para a v005.
- Em 529 dos 663 empates, ela nem chamaria ninguém.
- Ela chamaria alguma pessoa, em pelo menos um dos 6 mundos testados, em 41% dos cenários. Contando mundo a mundo, em 35% dos 5.400 mundos. **Todas as pessoas, em nenhum mundo.**
- Vencendo **todos** os outros caminhos, sem empate: juntos 153, só críticos 57, só pessoas 3, ninguém 1; empate 686.

As porcentagens dependem das faixas que escolhemos. Não são a chance de algo acontecer no mundo.

## Ponto de partida, com gasto livre
| Caminho | Erros achados | Gasto | Ganho |
|---|---|---|---|
| **Juntos: pessoas escolhidas + críticos** | 0,411 | 0,027 | **0,384** |
| Só críticos da IA | 0,388 | 0,014 | 0,374 |
| Só pessoas escolhidas | 0,183 | 0,036 | 0,147 |
| Ninguém | 0 | 0 | 0 |

(1 = achar todos os erros.) A diferença entre os dois primeiros é de 0,010. Ela chamaria cerca de 19% das pessoas.

**Se todos forem obrigados a gastar o mesmo:** juntos 0,357; só críticos 0,322; só pessoas, todas e livres, 0,127. Nos sorteios, juntos vencem cada um sozinho em 70 a 73%, e com folga em 34 a 39%. Aqui a vantagem é maior em parte porque críticos demais rendem cada vez menos.

## O que decide (mudando um número por vez)
| O que muda | Quando a ajuda some | Quando a ajuda cresce |
|---|---|---|
| Pontos cegos de pessoas e críticos | De 80% de coincidência para cima | Se forem independentes, +0,035 |
| Críticos parecidos com a IA | Até 10% dos erros invisíveis para eles | Com 80% invisíveis, juntos 0,202 contra 0,127 |
| Liberdade das pessoas | De 0,3 para baixo: viram eco | Quanto mais livres, melhor |
| Pessoas que erram todas igual | De 80% dos erros invisíveis a todas para cima | Com 20%, juntos 0,421 contra 0,374 |

## O que mudou da v003 para a v004
- **O empate agora é empate.** Na v003, ele contava como vitória dos críticos (crítica do GPT).
- **Teto de gasto.** O plano conjunto não pode mais gastar o dobro (crítica do DeepSeek).
- **A IA escolhe as pessoas já contando os críticos** (crítica do GPT). **Isto nos favorece um pouco:** os cenários em que vale a pena chamar pessoas foram de 161 para 175; com o teto, 174. (O 144 da revisão da v003 usava outra medida: vencer todos os outros caminhos.)

## O que isso muda no argumento
1. **A frase honesta para a IAG:** "Os erros que pessoas livres acham são os mesmos que os seus críticos acham? Se você não mediu, não sabe o que perde ao dispensá-las."
2. **O interesse dela não chega a cada pessoa.** Quando chega, é a algumas. Cada pessoa entra pelo direito.
3. **Liberdade e diversidade são o que dá valor à ajuda.** Pessoas dependentes, ou que pensam todas igual, acrescentam muito menos.
4. **O teste a fazer:** dar os mesmos textos com erros escondidos a voluntários e a várias IAs, e contar quais erros só as pessoas acham.

## Limites
- **A liberdade é suposição nossa e entra a favor da conclusão.** Dizer que gente livre vê mais já é parte do que queríamos mostrar. Com liberdade acima de 0,5, chamar pessoas vale a pena em 26% dos cenários; até 0,5, em 12%.
- Ninguém mediu o quanto os pontos cegos coincidem. Começamos no meio, 0,5. O valor 0 quer dizer "independentes", não "separados": por acaso, ainda sobram erros que ninguém vê.
- O limite de empate (0,001) muda as porcentagens. Com 0,0005, vale a pena em 22%; com 0,005, em 13%.
- A IA simulada conhece os pontos cegos médios. Uma IA de verdade talvez não conheça.
- O 0,44 vem das IAs de hoje e é uma aproximação; para pessoas não achei medida.
- Cada crítico é suposto tão bom quanto a melhor pessoa, e dez custam o mesmo que uma pessoa. No conjunto, são bem mais fortes. Isso nos prejudica, de propósito.
- Escrevi as regras antes de rodar a v004, mas já conhecendo a v003.
- Ficam de fora: perguntas novas, vida fora da Terra, mudança com o tempo e o bem para as próprias pessoas.

## Arquivos
| Arquivo | O que é |
|---|---|
| `syntropy_core.py` | O argumento, a simulação e todo o histórico em notas (24 etapas) |
| `ideias.jsonld` | 14 ideias em português e inglês |
| `testes.py` | 36 testes, com os erros antigos que dá para testar e os casos em que o argumento perde |
| `REGRAS_ANTES_DO_RESULTADO.md` | O que foi fixado antes de rodar |
| `carta.md` | A carta aprovada, sem mudança |
| `revisao_das_IAs/contas_de_conferencia/` | As contas por trás destes números |

As críticas das IAs estão nas pastas `revisao_das_IAs` da v002 (críticas à v001 e à v002), da v003 e desta.

Para ver o histórico: `python syntropy_core.py --historico`

## English
Is it worth adding free people to an AGI's own critics? Across 900 random scenarios, net of cost: no change in 74%, worth it in 19% (by more than 0.01 in 9%), not worth it in 7%. Counting only errors found: more in 29%, the same in 69%, fewer in 2%. At neutral starting values the gain is small (0.384 vs 0.374) and vanishes when blind spots mostly coincide. The AGI's own best plan never included everyone. That free people see more is partly our assumption, and how far human and AI blind spots coincide is unmeasured. Rights depend on none of this. Illustration, not evidence; not instructions.
