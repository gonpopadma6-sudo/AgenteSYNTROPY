# O que conferi e o que a v003 precisa corrigir (30/12/2026)
Contas em `contas_de_conferencia/`. Feitas **depois** de ver os resultados e as críticas: servem para saber o tamanho de cada erro, não como resultado novo.

| Crítica | Quem | É verdade? | Efeito |
|---|---|---|---|
| Pontos cegos separados fabricam a vantagem de estar juntos | Gemini, GPT, DeepSeek | **Sim** | Com os mesmos pontos cegos, a vantagem **some** no ponto de partida: 0,322 × 0,322 e, com gasto livre, 0,370 × 0,370 |
| "Mesmo custo" não é igual: os avisos falsos custam diferente | GPT | Sim, números dele reproduzidos | Metade/metade vence cada um sozinho em 43-49% no ganho líquido e em 73-76% se contarmos só erros achados |
| A IA não planeja pessoas e críticos juntos | Gemini, GPT | Sim | Com plano conjunto, alguma mistura vence em 21-23% (era 6-8%); com os mesmos pontos cegos, em 14-17% |
| A IA gasta com críticos sem contar os pontos cegos deles | DeepSeek, Gemini | Sim | Muda pouco: mistura 7-9%, só críticos 82-87% |
| A mistura de custo dobrado conta como sinergia | Gemini | Sim, fere a nossa regra 4 | Nenhum: ela nunca foi a melhor |
| O caminho que fere ESCOLHA disputa o melhor | Gemini | Sim | Nenhum: nunca foi o melhor |
| O teste do vazamento não testava o vazamento | Gemini, GPT | Sim | Teste refeito; o código passou |
| 0,37 e 0,14 mal explicados no histórico | as três | Sim | Texto corrigido |

Em todas as variantes, "só críticos, no gasto dela" continua sendo o melhor na maioria dos cenários: de 68% a 87%.

## Plano da v003
1. Pôr um número novo: **quanto os pontos cegos de pessoas e críticos coincidem** (de 0 a 1).
2. Plano conjunto de gasto, contando os pontos cegos.
3. Mostrar separado: erros achados, gasto total e ganho líquido; e igualar o gasto total de verdade.
4. Tirar da disputa a mistura de custo dobrado e o caminho que fere ESCOLHA.
5. Fixar regras e faixas antes de rodar.
