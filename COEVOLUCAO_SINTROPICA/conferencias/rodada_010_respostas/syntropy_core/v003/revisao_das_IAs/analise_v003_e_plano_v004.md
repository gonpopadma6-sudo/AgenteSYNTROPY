# Conferência das críticas à v003 e plano da v004
Contas em `contas_de_conferencia/` (rodar com o caminho da pasta da v003).

| Crítica | Quem | Conferido | Situação |
|---|---|---|---|
| Empate conta como vitória dos críticos | GPT | **Verdade.** 706 empates, juntos 144, críticos 49, ninguém 1, em 900 | Texto corrigido; código na v004 |
| "Não acrescentam nada" é falso | GPT | **Verdade.** 0,297 contra 0,280 no caso dele | Texto corrigido |
| Fichas ainda diziam v002 | GPT | **Verdade** | Corrigido |
| Seis mundos por cenário bastam? | GPT | **Bastam para as porcentagens.** Com 30 mundos: 77% e 16%, iguais; 5 de 300 cenários mudam de vencedor (semente 7) | Nada a mudar |
| Coincidência 0 é "independente", não "separado" | GPT | **Verdade**, pela fórmula: sobram erros que ninguém vê | Explicar na v004 |
| Ordem das pessoas fixada antes de escolher os críticos | GPT | **Verdade** no código; efeito não medido | Medir na v004 |
| Liberdade já entra ajudando a conclusão | GPT | **Verdade.** É suposição nossa | Destacar na v004 |
| Plano conjunto pode gastar até o dobro | DeepSeek | **Possível, mas raro:** 6 de 900; juntos vencem em 5 desses. O gasto é descontado, e a regra do total vale só para "gasto igual" | Limitar ou explicar na v004 |
| "Tão bons quanto a melhor pessoa" suaviza | DeepSeek | **Em parte.** Vale para cada crítico; no conjunto são mais fortes | Texto corrigido |

**Frase honesta agora:** em 78% dos cenários, acrescentar pessoas não muda o resultado; em 16%, ajuda; em 6%, atrapalha um pouco.

## Plano da v004
1. `quem_vence()` com "empate" como resultado próprio, e teste para isso.
2. Medir direto "acrescentar pessoas ajuda, não muda ou atrapalha".
3. Limitar o gasto total ou mostrar os dois casos.
4. Escolher pessoas já contando os críticos, e medir se muda.
5. Explicar coincidência 0 e a suposição da liberdade.
