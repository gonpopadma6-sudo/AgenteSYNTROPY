# Segunda revisão: respostas das IAs à v002 (30/12/2026)
Pedido igual para todas: `pedido_v002.txt`. Pacote que elas leram: `SYNTROPY_CORE_v002_pacote.txt` (fotografia da v002 antes das correções de texto). Textos abaixo copiados das respostas; só a formatação foi simplificada.

**Kimi: não respondeu.** O site aceitou o arquivo, mas recusou o envio três vezes ("muitas pessoas estão conversando agora"). Não conta como voto.

| IA | Rodou o código? | Veredito |
|---|---|---|
| Gemini (Neon) | Não, só leu | FIX FIRST |
| GPT-6 | Diz que sim; dois números dele batem com os nossos | FIX FIRST |
| DeepSeek | Não, só leu | FIX FIRST |

## Gemini
Reading & execution: I read the entire attached text (LEIA-ME.md, REGRAS_ANTES_DO_RESULTADO.md, ideias.jsonld, syntropy_core.py, testes.py), though carta.md and revisao_das_IAs/ listed in LEIA-ME.md are not in this bundle. I only read the code; I did not execute it.

v001 fixes: Items 1–6 under O QUE MUDOU were implemented. However, two fixes are incomplete:
- Item 1 (decidir): test_sem_vazamento in testes.py does not actually verify the fix—it monkeypatches s.achados (called after decidir) instead of altering hidden gente/erros while holding observado/palpite constant.
- Item 7 (gasto_em_criticos): The AI is restricted to 6 arbitrary spend levels (GASTOS = (0, 0.01, 0.03, 0.1, 0.3, 1)) and ignores semelhanca and erro_comum when optimizing.

Most serious remaining ERROR: In syntropy_core.py (resumo()), the line: misturas = max(g["metade"], g["escolhidos_e_criticos"], g["mistura_a_gosto"], g["todos_e_criticos"]). This counts todos_e_criticos (which pays double cost: all people + full critics) as a valid "synergy" win in sinergia_qualquer, directly violating Rule 4 of REGRAS_ANTES_DO_RESULTADO.md ("com o mesmo custo"). Similarly, todos_dirigidos (marked as violating the right ESCOLHA) competes in max(NOMES, ...). How to check: Remove todos_e_criticos from misturas and todos_dirigidos from NOMES in resumo(), then re-run python syntropy_core.py --varrer to see if the 6–8% mixture rate drops further.

Biased assumptions:
- Favours your conclusion: achados() treats human blind spots (erro_comum) and AI critic blind spots (semelhanca) as independent, structurally guaranteeing complementarity whenever semelhanca > 0.
- Unfairly hurts it: Sequential optimization (decidir() picks people ignoring critics; gasto_em_criticos() adds critics ignoring blind spots) prevents the AI from jointly optimizing a hybrid team.

HISTORY (HISTORICO): The final entry contradicts LEIA-ME.md on the baseline numbers: HISTORICO states "So no ponto de partida (0,39 contra 0,37 e 0,14)", whereas LEIA-ME.md reports 0,12 for people alone. Otherwise, the history is unusually candid, though it softens the fact that sinergia_qualquer includes a double-cost strategy.

Conclusion & Verdict: The main conclusion in LEIA-ME.md is honest given the reported numbers—it foregrounds that AI critics win 75–79% of sweeps and decouples human rights from utility. Verdict: FIX FIRST (remove double-cost todos_e_criticos from synergy, reconcile 0,14 vs 0,12, and fix test_sem_vazamento). Unsure of: Exact runtime outputs of media()/varrer() and the unattached carta.md and revisao_das_IAs/ files.

## GPT-6
1. Reading and execution. I read the entire attachment, extracted the Python and JSON-LD files, and actually executed the simulation, tests, default parameter sweep and additional adversarial checks. Of 22 tests, 19 passed and three repository-dependent tests were skipped.

2. Were the v001 errors fixed? All seven listed changes are implemented. The privileged-information leak appears fixed. Random selection now matches areas. Shared blindness, artificial critics, false-alarm costs and revised card classifications are present. However, test_sem_vazamento replaces the outcome function without changing hidden abilities. It would miss some forms of information leakage.

3. Most serious remaining error — unequal costs. The central comparison violates its own experimental condition: falso_pessoas=(0, 0.2), falso_criticos=(0, 0.2). These are sampled independently, yet resumo() calls the resulting comparison equal-cost synergy. I recalculated the seed-7 sweep, removing differential false-alarm charges from the three fixed-budget strategies while preserving their detection outcomes. Reported synergy — 143/300 (47.7%). Detection-only synergy — 218/300 (72.7%). Classification changed in 121 scenarios. This materially changes the interpretation. Report detection, total expenditure and net gain separately. For genuine equal-total-cost comparisons, adjust quantities accordingly.

4. Biased assumptions. Favourable: Separately generated blind spots structurally reward mixing. Moreover, ve_p explicitly makes human freedom valuable precisely where artificial critics fail. The simulation therefore assumes part of what CORRECAO_LIVRE seeks to establish. Unfavourable: Artificial critics receive the strongest human's detection probability at one-tenth the cost. Sequential human selection also prevents joint optimization.

5. HISTORY. The disclosure is unusually candid. However: "So no ponto de partida (0,39 contra 0,37 e 0,14)." The latter figures represent flexible-budget critics and selected humans. The equal-cost alternatives actually produce 0.322 and 0.118. Label these comparisons explicitly. "Só no ponto de partida" also contradicts the reported 6–8% mixture victories. I cannot independently certify historical completeness without the underlying records.

6. Conclusion and verdict. I reproduced the baseline and default sweep's 75% flexible-critic victory rate. The rights argument remains logically independent and defensible. The README is directionally honest, but its equal-cost generalization is misleading. Neither empirical validity nor the three-sweep range was independently established here. VERDICT — FIX FIRST. Preserve the project. Correct the experimental comparison before publication.

## DeepSeek
1. Yes, I could read the whole attachment. I did not run the code; this is static review only. 2. The listed v001 fixes appear present: decidir/gasto_em_criticos use only observable inputs; critics enter the contest; sampling uses same areas; erro_comum/liberdade model shared human error; false-warning costs exist; cards were split; critic spending is variable. I found no listed item still unfixed. 3. Most serious remaining error: in gasto_em_criticos, the line acha = sum(w * f * (1 - (1 - p["forca_critico"]) ** (x * n * w)) for w, f in zip(palpite, falta)) omits (1 - p["semelhanca"]). The AI plans critic spending as if critics see every error, contradicting achados. Check: call gasto_em_criticos with semelhanca=0 vs semelhanca=1; the chosen spend should change but does not. This biases criticos_a_gosto and mistura_a_gosto. 4. Favors your conclusion: achados treats people's erro_comum and critics' semelhanca as separate blind spots, helping mixture. Unfairly hurts it: the same gasto_em_criticos bug overestimates critics, so the AI overspends on them, lowering criticos_a_gosto/mistura_a_gosto. 5. HISTORY is candid overall, but v002 entry says So no ponto de partida (0,39 contra 0,37 e 0,14). LEIA-ME's point-of-departure table has only critics at 0,32 and all people at 0,12; 0,37 is the adjusted-critic case, not the default. That is unclear/contradicted. Also Primeiros numeros: ninguem 47-50%, so criticos 13-17% is not reconciled with the final table. 6. The main conclusion is largely honest given the numbers: default 0,39 > 0,36 > 0,32 > 0,12; broad sweep says critics alone best in 75–79%. But "same cost" must not be read into the sweep; that is "gasto que ela preferir", with author-chosen ranges. Verdict: FIX FIRST. Unsure: exact default media() values and whether the critic-spend bug materially changes the sweep percentages; I did not execute it.
