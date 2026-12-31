# Conferência das críticas à v004 e plano da v005
Contas: `contas_de_conferencia/4_achados_ou_ganho.py` e `resultado_4.txt`.

| Crítica | Quem | Conferido | Situação |
|---|---|---|---|
| "Ajuda/atrapalha" mede ganho, não erros achados | GPT | **Verdade, números iguais aos dele** (165, 51 e 46 cenários acharam mais erros) | Texto corrigido; código na v005 |
| Em 15 dos 174, ela não usa nenhum crítico: é troca, não soma | GPT | **Verdade.** Em outros 61, usa menos críticos | Texto corrigido; código na v005 |
| Histórico dizia "pessoas ajudam em 144" | GPT | **Verdade.** Era "vencem todos os outros" | Corrigido |
| Liberdade a nosso favor; críticos fortes contra nós | GPT, DeepSeek | **Verdade**, já estava nos limites | Mantido |
| O teto inclui avisos falsos, e a regra 3 não dizia | DeepSeek | **Verdade no texto.** Não muda nenhum número | Esclarecido, sem apagar a regra |
| A IA conhece os pontos cegos, mas trata nota imprecisa como capacidade verdadeira | Gemini | **Verdade, e pesa.** Com a nota corrigida (`5_nota_corrigida.py`): vale a pena 200, não muda 677, não compensa 23. No ponto de partida, quase nada muda | Avisado no guia; código na v005 |
| "Chama alguém" conta 1 pessoa em 1 de 6 mundos; "chama todas" exige os 6 | Gemini | **Verdade na medida.** Mundo a mundo: alguém em 35% de 5.400 mundos; todas em nenhum. A conclusão não muda | Texto corrigido; código na v005 |

As três confirmam: empate, teto e escolha das pessoas foram corrigidos no código.

## Plano da v005
1. Mostrar três medidas separadas: erros achados, ganho depois do gasto, e soma ou troca.
2. Trocar no código as palavras "ajuda/atrapalha" por "vale a pena/não compensa" onde a medida é o ganho.
3. Testes para as três medidas.
4. Fazer a IA descontar a imprecisão da nota ao escolher pessoas (Gemini). **Isto nos favorece**: mostrar antes e depois.
5. Contar "chama alguém/todas" mundo a mundo (Gemini).
6. A IA continua sabendo o quanto a nota é imprecisa, os pontos cegos médios e a força dos críticos. Dizer isso nos limites.
