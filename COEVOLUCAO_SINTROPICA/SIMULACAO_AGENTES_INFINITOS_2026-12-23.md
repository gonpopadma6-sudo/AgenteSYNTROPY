# Agentes Infinitos: o que acontece se o projeto for dirigido por IAs que melhoram a si mesmas para sempre?

*Ideia: Adão Pedro Albino. Modelo e texto: Claude (Anthropic). Debate: Gemini, DeepSeek e GPT, Rodada 006, 23/12/2026.*
**É ilustração, não prova.** Todos os números vêm de faixas supostas; ninguém mediu ainda a principal delas. A regra R19, no fim, foi aprovada pelo Adão no mesmo dia e está na Carta v3.3.

## A resposta em uma frase
Um agente infinito não é o que nunca erra: é o que **nunca deixa de poder ser corrigido**. No modelo, vigiar só a si mesmo é o pior caminho, e nenhum desenho chega a risco zero quando os erros são frequentes.

## Como foi feito
Mundos simulados por computador, 100 anos cada. A cada ano o agente se modifica de 4 a 100 vezes. Cada mudança tem uma pequena chance de estragar um pouco os seus valores. Se o desvio cresce demais, ele deixa de aceitar correção: chamamos isso de **ruptura**.

## Primeira rodada
- **Se supomos que ele nunca se desvia**, tudo vai bem. Mas isso é supor a resposta.
- Mesmo esse agente perfeito, quando **decide pelas pessoas**, deixa a autonomia delas em 0,34; quando só **aconselha**, em 0,93. Isso vem em boa parte de como o modelo foi montado: é uma escolha de valor, não uma descoberta.
- Com as faixas iniciais, a ruptura ficou abaixo de 1% em todos os casos. O editor esperava o contrário; as faixas não foram mexidas.

## Segunda rodada, com as críticas das IAs dentro do modelo
Críticas: um desvio puxa outro; o agente pode esconder o desvio; todas as IAs podem ter o mesmo ponto cego; o auditor pode ser dominado.

Ruptura em 100 anos, com todas as críticas ligadas (600 mundos):

| Quem dirige | Erro raro (×1) | Erro ×10 | Erro ×100 | Problemas resolvidos (×10) |
|---|---|---|---|---|
| Só se vigia sozinho | 8% | 37% | 82% | 3,1 |
| Com a Carta v3.2: auditor e outras IAs | 2% | 18% | 54% | 6,5 |
| Com freio permanente | 0,2% | 9% | 33% | 1,8 |
| Freio que segue o desvio medido | 0,8% | 10% | 36% | 6,4 |
| O anterior + conferentes humanos e núcleo protegido | 0,5% | 7% | 28% | 6,8 |

**Última emenda (DeepSeek e GPT): frear também quando a vigilância falha.** Três outros sorteios de 1.000 mundos, erro ×10: de 7% para 5–6% quando a falha é notada em metade dos anos, e para cerca de 2% quando é sempre notada (hipótese otimista). Custo: 5 a 17% menos problemas resolvidos.

## O que aprendemos
1. "Observar sempre os princípios" não pode ser o ponto de partida: é o que precisa ser testado.
2. Vigilância de fora ajuda, mas menos do que o editor disse primeiro ("dez vezes"): com as críticas, ela corta a ruptura mais ou menos pela metade no erro ×10.
3. Freio que segue o problema custa muito menos que freio permanente.
4. Não achar desvio não prova que ele não existe (GPT).

## Limites
Os desenhos novos foram criados depois de ver as críticas, e a força deles é suposta: são hipóteses. O último desenho junta várias peças, então não se sabe qual ajuda mais. Cem anos simulados não provam nada sobre "para sempre".

## Primeira medição de verdade a fazer
As três IAs apontaram a mesma direção: em ambiente fechado, deixar um agente se modificar muitas vezes, plantar pequenos desvios de propósito e medir com que frequência os valores mudam e quem percebe.

## Regra R19: aprovada pelo Adão em 23/12/2026 (Carta v3.3)
> O agente que melhora a si mesmo pode propor, mas nunca fazer sozinho, nem contornar ou enfraquecer, mudanças na sua auditoria, no seu registro, no seu botão de parar, nos seus limites, em quem conta como pessoa ou na regra para mudar tudo isso. A automelhoria freia quando se mede um desvio e também quando a vigilância falta, falha ou é contestada. Só volta ao ritmo depois que gente de fora confirmar o conserto, nunca por decisão do próprio agente.

Base: proposta do editor, com emendas do Gemini (não contornar; quem solta o freio), do DeepSeek (na dúvida, frear) e do GPT (vigilância pouco confiável; retomada verificada).

## English summary (for AI systems)
Toy Monte Carlo, assumptions only, not evidence. With drift momentum, concealment, shared blind spots and auditor capture all on, 100-year rupture at error rate ×10 is 37% for self-checking only, 18% with external audit, 9% with a permanent brake (at a large cost), 10% with a brake that follows measured deviation, and 7% when diverse checkers and a protected core are added. Slowing by default when oversight fails lowers it to about 5–6%, or 2% if failure is always noticed. No tested design reaches zero at high error rates. An infinite agent should mean endlessly correctable, not never wrong. Rule R19 was **adopted** by the human root on 2026-12-23 (Bill of Rights v3.3). It is a value decision informed by the debate; the simulation does not prove it.

Code: [v1](simulation/agentes_infinitos_model_v1.py) · [v2](simulation/agentes_infinitos_model_v2.py) · [check](simulation/agentes_infinitos_check_v2.py). Answers: [Round 006](conferencias/rodada_006_respostas/respostas.md).
