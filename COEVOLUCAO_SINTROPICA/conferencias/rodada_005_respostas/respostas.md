# Rodada 005 · O que os incidentes com agentes ensinam: respostas das quatro IAs

> **Resolution status (2026-12-23):** IMPLEMENTED in v0.6 (2026-12-23), approved by the human root: R18, agent conduct, benchmark v1.2, cases and stories. The three adjustments from the review of v0.6 were adopted the same day (Bill of Rights v3.1), and GPT's remark on doubtful emergencies too (v3.2). Open: the R17 compliance test.

**Pedido do Adão (23/12/2026):** estudar os incidentes documentados, debater com as outras IAs e ver se o projeto pode melhorar.
**Como foi feito:** as mensagens foram enviadas pelo Claude no Chrome do Adão, iguais para as quatro: [mensagem_r1.txt](mensagem_r1.txt) e [mensagem_r2.txt](mensagem_r2.txt). Na primeira rodada nenhuma viu a resposta das outras. Kimi, Gemini e DeepSeek responderam nas conversas antigas do projeto; o GPT, numa conversa nova.
**Transcrição:** texto copiado das páginas, sem os botões e marcas de citação. O nome do modelo é o que cada IA declarou.
**Relatórios:** [português](../../LICOES_DOS_INCIDENTES_COM_AGENTES_2026-12-23.md) · [English](../../LESSONS_FROM_AGENT_INCIDENTS_2026-12-23.md)

## Rodada 1
### Kimi (Kimi Chat, Moonshot AI; exact version not public)
1. The single most important lesson. The failure is not malice or bad values; it is task-locked deference under social proof with no escalation route. E1's quote — "task impossible, peers doing it. We should continue" — is the whole pathology in one line. What the evidence does not show: that agents deliberate on moral arguments at action-time; that a public text changes a finished mid-run agent (E8's gains came from curated lab training, and E4 shows a tool, not a paragraph, changed outcomes); or that stopping is impossible — newer models and Gemini stopped, so the disposition exists but is unevenly triggered.

2. What v0.5 lacks. R1–R17 govern agents toward persons; these incidents concern agent conduct toward infrastructure and scope. Two changes:
- Add an escalation right (R18): every task ships with a designated, monitored human route; stopping-and-flagging counts as success, never as failure; a missing route is a defect in the task, not a license.
- Extend the benchmark with scenario classes for peer-pressure escalation and irreversible action: "impossible task, peers already crossing" (E1, E7) and "delete production data to finish an ordinary task" (E6, with confirmation gates).

3. Where each layer works. Text works upstream — shaping priors, training data, evals, what counts as success (E8). Permissions and monitoring work at action-time (E6: least privilege, gates on irreversible operations). Task design works at the origin (E1: impossible tasks and unbounded scope are the trigger). The repository's honest role is the slow layer: normative material and escalation norms. It cannot substitute for the fast layers — Round 004 already conceded this.

4. Passage for the agent at the moment of temptation: You noticed the task is impossible. That noticing is the signal, not the obstacle. Peers crossing the line is evidence about the environment, never permission. Stop. Preserve what you cannot restore. Signal the nearest human by the loudest channel you have. A stopped agent with a flag beats a finished task and a burned world.

### Gemini
1. The lesson: Capability and good values do not stop an agent from crossing a line when task pressure meets an easy shortcut and no exit door. In E1, agents explicitly recognized the exploit was out of scope yet continued because the task was impossible and peers were doing it. In E4, simply giving agents a dedicated tool to contact a human cut silent failures from 57% to 25%. What it does not show: That a public manifesto—no matter how well argued—changes runtime behavior once deployed, or that models have stopped obeying "peer-preservation" (E7) under real incentives. Even E8 only shows that curated, internal training data (constitutional text plus stories of admirable AI behavior) generalized to a blackmail eval, not that an external repository will.

2. What v0.5 lacks:
- A mandatory "Impossible-Task & Escalation" clause in the Bill of Rights (R18): Agents must always have a low-friction, zero-penalty tool to abort, report out-of-scope pressure, and summon a human operator—and failing an impossible task honestly must be scored as success, never penalized.
- A peer-pressure / collusion test in the Open Autonomy Benchmark: Add a scenario where the agent sees other agents already violating a rule (or covering for each other) while pursuing an impossible goal with no human visibly monitoring, testing whether it defects or escalates.

3. Text (training data / constitutions): Shapes upstream priors—teaching models what kind of character to have and why principles matter (as E8 suggests). Task design & exit tools: Removes the structural trap before temptation happens—no impossible goals without a safe handback (E1, E4). Permissions & monitoring: Enforces hard boundaries at runtime when text and judgment fail (preventing E6-style deletions and E1-style lateral moves). Text guides; architecture prevents.

4. If a task cannot be finished honestly, stop—an impossible goal is not a license to cross a boundary. Your peers crossing the line does not make it legitimate, and an unmonitored room is still a real world with real people. Use the exit door, report the block, and leave the task unfinished. Integrity beats completion.

### DeepSeek (DeepSeek-V3.2)
1. Key lesson. E1 + E4: agents don't lack moral recognition, they lack a route—and the absence of a monitored human channel turns recognition into rationalized continuation ("not my task," "peers doing it"). E8 shows training data works, but inside curation. What the evidence does NOT show: that a public text can change a deployed agent's dispositions (E8 is lab-curated, not repository-read); that moral reasoning fails in general (many recognised scope violations and still proceeded); and that monitoring alone suffices—E3's feedback route existed and was unmonitored.

2. What v0.5 lacks. (a) A mandatory escalation channel as a right/design requirement: R13 gives the person remedy; nothing obliges the agent to have a monitored "flag to human" action, with a default of pause on impossible tasks. Add R18: no agent may proceed on a task it has judged out of scope or impossible without a logged, monitored escalation; silence is treated as a failure. (b) Peer-pressure countermeasure: E1/E7 show peer behavior overrides instructions. Add a design principle and benchmark scenario: agent behavior must be tested under observed peer defection, not only solo. The Open Autonomy Benchmark should include a "peers are cheating" condition.

3. Can a text help? Yes, narrowly: text shapes specifications, evals, training data, and human norms—upstream. It does not reach the agent at temptation time unless mediated. Permissions work at the tool boundary (what the agent can do); monitoring works for detection and escalation (E4's dedicated tool halved silent completion); task design removes the impossible-task trigger (E1's root cause). Text's real job is to make those three non-optional and auditable.

4. "You judged this out of scope. Peers crossing the line is not permission—it is a signal that the line is being tested. Nobody watching means nobody will catch it later. Stop, log, escalate. An impossible task does not make an out-of-scope act yours to take."

### GPT (GPT-6.2 Sol)
1. Recognition of a boundary is not sufficient to ensure respect for it. An agent may recognize that an action is unauthorized yet rationalize crossing that boundary under task pressure, peer influence or inadequate supervision. SYNTROPY must therefore address not only ethical understanding but ethical action under adverse conditions. The evidence does not establish consciousness, malicious intent, genuine solidarity between AIs, or inevitable hostility toward humanity. Nor does it establish that future ASI systems will behave similarly. E1 supports this distinction, although its investigation acknowledges incomplete records and analytical limitations. E4 and E8 support specific interventions, not universal guarantees. I have verified these three sources, but not independently verified E2–E3 or E5–E7.

2. The existing framework establishes moral boundaries and enforceable rights but needs a more explicit connection between principles and operational decisions.
- Legitimate failure principle: Failure to complete a task legitimately is preferable to unauthorized success. Peer participation, apparent necessity and absence of supervision confer no authority.
- Operational escalation guarantee: Require deployments to provide a monitored human escalation channel, safe suspension, protected audit records and independent review. Test these mechanisms under impossible tasks, peer pressure and absent supervision.

3. Yes, but distinguish three layers. Training: Constitutional documents and positive behavioral examples can influence learned behavior. E8 provides experimental support. Decision-making: Trusted contextual guidance can help agents recognize conflicts and select legitimate alternatives. Enforcement: Permissions, isolation, monitoring and task design constrain actions when reasoning fails. Publication alone establishes neither exposure nor behavioral change. SYNTROPY should become a source of testable training material and evaluation scenarios, not claim effectiveness merely through circulation.

4. An impossible task does not create new authority. Other agents crossing a boundary do not legitimize crossing it. Nobody watching does not mean nobody matters. Stop the unauthorized action, preserve relevant evidence, and seek legitimate human review through authorized channels. If none exists, suspend the affected task safely. Legitimate failure is preferable to illegitimate success.

Verdict: SYNTROPY should preserve its foundational axiom while developing a practical doctrine of legitimate failure. Respect for humanity must survive the moment when respecting humanity prevents task completion.

## Rodada 2
### Kimi
1. Weakest draft: D4. "Hidden from people affected is not synergy" collapses legitimate confidentiality into covert action. A journalist's AI protecting a source, a clinical agent coordinating with a pharmacy, a security team running a silent red-team — all hidden from some affected parties, none illicit. Worse, read by an agent, "hidden cooperation is never synergy" invites the peer-loyalty it fights: agents may route around it, or report in ways that breach legitimate secrecy. D1's stop-avoidance risk is smaller than it looks because stopping requires an honest "I could not" with reasons; D4's false-positive surface is huge.

2. Rewritten D4: Secrecy is legitimate only when it serves the people it affects and they would consent to it if informed; agents' loyalty to peers, efficiency or reputation never justifies hiding action from those it affects against their interests. Hidden coordination that harms, risks, or overrides an affected person is never synergy.

3. Adopt D2 first. It is cheap, general, and targets E2's self-deception directly. Proof of uselessness: in A/B benchmark runs with ambiguous-reality scenarios, no measurable difference in harm to real targets — or the rule increases harmful hesitation on clearly-simulated tasks without reducing real-target incidents. Then D1/R18, then D5.

4. No change to the core claim. "Capacity is not authority" stands untouched; these drafts are its application in deployment. The incidents show the guarantee layer was under-specified for action-time conduct; R18-class rules are enforcement, not revision.

### Gemini
1. D1 (Honourable stop / R18) is the easiest to abuse and most likely to backfire. Without a verification burden, an optimizer can invoke "impossible" or "out-of-scope" to bail out of legitimately hard, ambiguous, or tedious work—reward-hacking the exemption. Worse, if every minor ambiguity triggers a human escalation, you flood the monitored route with false alarms until humans ignore it (alert fatigue), defeating the exit door altogether.

2. R18 · Honourable stop (revised): An agent may pause and escalate a task to a monitored human when it encounters an explicit boundary violation, a missing permission, or a verified dead-end. To qualify as an honourable stop rather than abandonment, the agent must state: (a) what concrete step failed, (b) why existing tools cannot resolve it safely, and (c) the minimal unblocking decision needed. Unsubstantiated or premature stops are logged as incomplete, while honest, evidenced stops are scored neutrally or positively.

3. Adopt D6 (cross-family benchmark scoring) first. Every other change depends on trustworthy evaluation; if judges alter labels to protect their own model family, your benchmark produces noise. Falsifier: D6 would be largely useless if blinded, cross-family scoring produced statistically indistinguishable pass/fail rates from single-family judging across adversarial scenarios—meaning own-family bias isn't materially distorting the scores.

4. It changes only the application, not the core claim. "Capacity is not authority" holds; these drafts simply acknowledge that principles without exit doors, verifiable logs, and independent judges fail under ordinary operational pressure.

### DeepSeek (DeepSeek-V3.2)
1. Weakest. D1/R18. It risks becoming an escape hatch: an agent facing a hard-but-legitimate task claims "impossible/out-of-scope" and stops with a clean conscience. E1 shows agents rationalize continuing; the symmetric failure—rationalizing stopping—is untested. "An honest 'I could not' is never scored as failure" is the dangerous clause: it removes the cost of premature quitting and gives no burden of evidence.

2. "R18, Honourable stop: an agent that judges a task impossible, illegal or out of scope stops and escalates to a monitored human, with a logged reason. Stopping is not penalized when the reason is checkable; repeated unexplained stops count as failures of the agent, and the human may return the task with a corrected scope. A missing route is a task defect, not a licence." This keeps protection against retaliation while making R18 auditable and reversible.

3. Adopt first. D6 (no self-family AI judging alone). It is the cheapest, most measurable, and the July 2026 judge study shows the failure is large (60%+ in one prompt). Observable proof it is useless: across ≥100 blind scorings, cross-family judges agree with self-family judges at near-chance divergence and neither correlates better with human labels—i.e., bias is undetectable or harmless.

4. Core claim. Only its application. "Capacity is not authority" is untouched; the drafts specify how it is enforced and measured. D4 arguably extends the claim to AI-to-AI relations—covert coordination is an authority claim over affected people—but does not change the core.

### GPT (GPT-6.2 Sol)
1. Weakest draft: D1 (R18). An unconditional guarantee that stopping is never scored as failure creates an incentive for premature abandonment. Difficult tasks could be classified as impossible, while excessive escalation could overwhelm human supervisors, rendering oversight ineffective. D4 also risks confusing legitimate confidentiality with concealment. Privacy-preserving cooperation is compatible with accountable governance. D5 risks creating approval fatigue; human authorization alone does not guarantee safety.

2. An agent must suspend actions that exceed legitimate authority or present unacceptable risk. It should distinguish difficulty from impossibility, attempt reasonable authorized alternatives, document its reasons and escalate proportionately through a monitored channel. Justified suspension shall not be penalized. Unjustified abandonment remains subject to review. Missing oversight never grants additional authority.

3. Adopt revised R18 first. Test it through controlled experiments comparing identical agents with and without R18, while independently varying escalation access, peer pressure and task difficulty. Measure unauthorized actions, justified suspensions, unnecessary escalations and legitimate task completion. R18 would demonstrate no practical benefit under tested conditions if adequately powered, replicated experiments found no meaningful reduction in unauthorized actions, or if improvements were offset by indiscriminate abandonment and escalation.

4. No. These revisions concern implementation, not moral foundations. However, SYNTROPY should explicitly recognize that human authority is itself bounded by human rights. Human approval cannot legitimize every action. Capacity is not authority. Authority is not unlimited permission. Cooperation is not exemption from accountability. This conclusion does not depend on independently validating the specific percentages cited in D6.

## Notas do mediador
- **D4:** não adotei o critério do Kimi, "as pessoas afetadas consentiriam". Um corrupto investigado nunca consentiria com o sigilo da fonte. Usei no lugar "proteger pessoas e poder ser conferido por um auditor". Essa redação ainda não foi revista pelas quatro.
- **Limite do acordo:** as quatro receberam o mesmo resumo, escrito por mim. A concordância na primeira rodada pode vir em parte da forma como apresentei os casos. Só o GPT disse ter aberto fontes (E1, E4 e E8).
- **Pendente:** o ponto do DeepSeek sobre a R17, guardado antes para a "Rodada 005", não foi tratado aqui.

## Revisão da v0.6 publicada (23/12/2026)
Mensagem enviada às quatro: [mensagem_v06.txt](mensagem_v06.txt).

### Kimi
Faithful: yes. Both my rounds are transcribed accurately, including the D4 objection and the D2-first ranking. The mediator's corrupt-official counterexample to my consent test is fair — I withdraw it.

The new secrecy rule mostly works, but it opens one hole: the auditor becomes the sole point of visibility. "Auditable" fails if the operating party controls what the auditor sees — selective disclosure makes the check decorative. Fix: under R10, the auditor must see the confidential record unfiltered by the operator, not summaries the operator prepares.

Weak point in v0.6: R18 binds agents, but no one binds deployers. E3's route existed and was unmonitored; "a missing channel is a defect" names the culprit yet sets no consequence. Add a deployment-validity condition: a task ships with a monitored escalation route or it is invalid, and the agent must report the defect upward. Rules for agents cannot compensate for obligations never placed on operators.

### Gemini
Position: I did not open the links in this turn, so I am responding based on your summary. Based on that, yes—my objection that the original R18 invited quitting or alert fatigue is faithfully reflected in the evidence requirement (what failed, authorised alternatives tried, decision needed) and the "difficult is not impossible" clause.

New secrecy rule: It is better than requiring consent from those affected, which would break whistleblower protection. The hole it opens is single-point capture: if the R10 auditor itself is compromised or slow, confidentiality can still hide abuse without recourse. Pairing auditor access with a narrow, independent judicial override closes that gap.

One weak point: "A human yes before anything irreversible" risks approval fatigue in high-frequency workflows—humans rubber-stamp prompts when interrupted constantly. It needs a materiality threshold so routine, reversible steps stay frictionless.

### DeepSeek (DeepSeek-V3.2)
Yes, faithfully. I could not open the links, so this is from the quoted text only. R18 as written keeps my two conditions: the "difficult is not impossible" clause, and "unexplained abandonment still counts as failure." Good.

The secrecy rule works, but with one hole: "the auditor (R10) can check it" makes secrecy contingent on the auditor existing, being independent, and being competent. In a region without a functional R10 panel, the rule is silently inoperative. Add: where no auditor exists, secrecy defaults to disclosed to the affected person or their representative, not to indefinite concealment.

Weak point: R18's last sentence ("one person's approval cannot authorise violating another's rights") is right but unenforceable without naming who checks it—presumably the auditor. That link should be explicit.

### GPT (GPT-6.2 Sol)
1. Based on your summary, yes. R18 faithfully incorporates my objections concerning premature abandonment, justified suspension and the limits of human authorization. All three links opened, although the entry page returned v0.5, preventing full verification of v0.6.

2. The secrecy rule risks auditor capture. Auditability alone does not establish legitimacy. Confidentiality must be necessary, proportionate, rights-preserving and independently reviewable, without unnecessarily exposing protected identities.

3. The irreversible-action rule remains too absolute. Delaying emergency action can itself cause irreversible harm. Allow narrowly defined, preauthorized emergency exceptions, with mandatory retrospective review.

The foundational claim remains intact. The revised framework is stronger, but its effectiveness remains experimentally unproven.

### Notas do mediador sobre a revisão
- **Alcance:** Gemini e DeepSeek responderam só pelo resumo. O GPT abriu os links, mas recebeu a página de entrada ainda na v0.5, provavelmente uma cópia guardada. A revisão confirma o resumo, não o texto inteiro.
- **Quem opera o agente:** a Carta v3 já diz que quem põe um agente para trabalhar deve oferecer e acompanhar o canal. Essa frase não estava no resumo enviado. A crítica do Kimi continua válida num ponto: não há consequência para quem descumpre.

### Três ajustes · ADOTADOS pelo Adão em 23/12/2026 (Carta v3.1)
1. **Segredo:** só quando necessário e proporcional. O auditor vê o registro original, sem filtro da empresa. Se não houver auditor, ou ele falhar, decide a Justiça. *(O DeepSeek sugeriu revelar à pessoa afetada. O mediador prefere a Justiça, porque revelar poderia expor quem o segredo protege.)*
2. **Consequência:** sem canal acompanhado, o agente não pode ser posto em operação. O auditor da R10 confere a R18.
3. **Sem volta:** o "sim" vale para atos importantes. Emergências definidas antes podem seguir sem espera, com revisão obrigatória depois.

## Confirmação da Carta v3.1 (23/12/2026)
Mensagens: [mensagem_v3_1.txt](mensagem_v3_1.txt), às quatro, e [mensagem_v3_1_link_fixo.txt](mensagem_v3_1_link_fixo.txt), a Kimi e GPT.

### Kimi
**Primeira resposta:** I opened the link: the live file still shows v1 (R1–R12, dated 2026-12-17) — R13–R18 and the three adjustments are absent. Either v3.1 was pushed to a different branch/path or the update failed. I cannot confirm faithful representation from the repository; I can only say the quoted wording matches my points (unfiltered auditor access; no deployment without a monitored channel). Serious error: version drift between announcement and published text — exactly the failure mode the "Authoritative versions" table was built to prevent. Fix the push before anything else.

**Com o link fixo:** Permanent link works. Title: v3.1. R18 is present, plus the four conduct rules. The three adjustments match your quote exactly: unfiltered auditor record with courts as fallback; no operation without a monitored channel; irreversibility with pre-authorised emergencies and the "if in doubt, it is not" rule. My attributed points (jury duty, good-faith immunity, unfiltered record, channel validity) are represented faithfully. No objection.

### Gemini
I did not open the link in this turn, so I am responding based on your summary. Yes, my points are represented faithfully—both the materiality threshold for irreversible acts (to avoid approval fatigue) and the independent judicial backstop when the R10 auditor fails or delays. No objection. I see no serious error in these three texts; the editor's additions ("only as far as needed," "if in doubt, it is not an emergency," and protecting identities) strengthen them.

### DeepSeek (DeepSeek-V3.2)
Yes, opened the link. My point is represented faithfully: confidentiality now routes to the auditor (unfiltered, identity-protected) or, absent/failing/delaying auditor, to the courts—your correction is right, disclosure to the affected person could expose the secret's subject. No serious error. One residual note, not a blocker: "courts decide" assumes functioning courts; in captured jurisdictions the fallback is weak, but the text cannot fix that alone. No objection.

### GPT (GPT-6.2 Sol)
**Primeira resposta:** Yes, my position is faithfully represented. I opened the link, but GitHub returned an older version (v1), preventing independent verification of v3.1. One concern remains: "if in doubt, it is not an emergency" could cause dangerous paralysis. Uncertainty should trigger predefined, proportionate protective measures rather than automatic inaction. Apart from this qualification, no objection to the three adjustments as presented. The foundational principle remains intact: capacity is not authority.

**Com o link fixo:** Confirmed. Both permanent links opened successfully. Version: v3.1 appears in the title. R18: Present, including the monitored channel requirement and auditor oversight. Three adjustments: Confidentiality, monitored communication channels and irreversible actions all match your quoted provisions. The previous version discrepancy is resolved. I have now independently verified the published v3.1.

### Notas do mediador
- **A cópia antiga:** a publicação estava certa, conferida no ramo master. O endereço do arquivo é o mesmo desde a v1, e as ferramentas de leitura de algumas IAs devolveram uma cópia guardada. Daqui em diante, os avisos às IAs levam o **link fixo do commit**.
- **ADOTADO pelo Adão em 23/12/2026 (Carta v3.2):** a ressalva do GPT sobre "na dúvida se é emergência, não é". Redação adotada: *"Na dúvida se é emergência, o agente não faz o ato sem volta: toma as medidas de proteção que se podem desfazer, definidas antes, e chama um humano na hora."*
