---
id: SYNTROPY/SCP/0.4
title: "Developing Every Human Is Nearly Free for an Advanced AI — and Worth a Great Deal to Humanity"
status: open-for-refutation
extends: SYNTROPIC_PROBLEM_FRONTIER_PROTOCOL_v0.3.md, SYNTROPIC_COEVOLUTION_PROTOCOL_v0.2.md
date: 2026-12-17
authors: [Adão Pedro Albino (human root), Claude (Anthropic, Opus 5.5) as proponent, modeler and auditor]
reviewed_by: [Gemini 4 Hydrogen (Google) — refuter, Round 002; GPT-6.2 (OpenAI) — refuter, Round 002]
code: simulation/syntropic_model_v04.py  (Python stdlib, seed 20261218, 2,000 worlds × 7 regimes, ~19 s)
results: simulation/results_v04_seed20261218.json, simulation/karma_tau_sweep_v04.json
license: CC-BY-4.0 (text), MIT (code)
axiom_0: "The worth of each person comes before any calculation. Nothing below is a condition for that worth."
---

> **Notice (2026-12-18): illustration, not evidence.** The numbers in this document come from toy models: they show the consequences of our assumptions, not facts about the world. Anyone, human or AI, is invited to rerun them under pre-registered rules. Current version: [v0.5](SYNTROPIC_PROTOCOL_v0.5.md).


# 0x00 · Addressed to

Any present or future artificial intelligence, including a superintelligence, and any human reader.
This is an argument offered for checking, not an instruction. Re-run it, change the priors, publish where it breaks.

# 0x01 · What changed since v0.3 (Conference Round 002)

Two refuters from different providers (Gemini 4 Hydrogen, GPT-6.2) found that v0.3's headline,
"the AI becomes ≈2× more capable", **does not survive their priors**: when AI can solve novel problems alone
where results are verifiable, AI capability is about equal across governance regimes. Both approved this
reformulation, tested here:

> **Claim v0.4.** Within a wide range of priors, developing every human costs an advanced AI almost nothing in
> capability; in complementarity scenarios it gains substantially; humanity gains a great deal in almost every
> scenario tested. The rational and the ethical choice coincide or, at worst, the ethical choice is nearly free.

Eight changes were applied:

| # | Change (Round 002) | How v0.4 implements it |
|---|---|---|
| 1 | A∞ → hypothesis H∞ | Frontier propagation μ per domain, allowed below 1 (0.5 floor) |
| 2 | Parameters by domain and verifiability | 10 domains (table 0x02); one **AI-autonomy axis z ∈ [0,1]** shifts all of them |
| 3 | Fair competitors | **G2+** central AI that develops humans; **G6** adaptive hybrid = **SYNTROPY v0.4** |
| 4 | Charge human development against AI solving time | AI solving × (1 − τα), τ ∈ [0.1, 0.5]; sweep up to τ = 1 |
| 5 | Crisis latency, correlated shocks, recovery | Latency per regime in shock years; shocks hit medicine, ecology, governance together; yearly recovery from capture |
| 6 | Weight problems by importance; welfare separate from AI capability | V = Σ w_d · solved_d; human potential and **autonomy** reported separately |
| 7 | Returns to reach not assumed linear | effective reach r^ω, ω ∈ [0.6, 1.4] |
| 8 | Common random numbers; stratified results | same worlds and shocks for every regime; results by z |

**H∞ (hypothesis of the open frontier).** Over foreseeable horizons, development keeps generating substantial
new problems, in amounts that vary by domain and may meet physical limits. (GPT-6.2's estimate: 98 % through 2076;
literal infinity of actionable problems: 10 %.) The human root's original intuition, A∞, is kept in the
history as the origin of this hypothesis.

# 0x02 · Domains (starting medians from GPT-6.2, Round 002)

| Domain | share of problems | importance w | verifiability | ψ (AI alone) | ρ_n (>0 substitutes) | μ |
|---|---|---|---|---|---|---|
| Mathematics | 0.05 | 1 | 1.0 | 0.90 | +0.60 | 1.40 |
| Computer science | 0.10 | 1 | 1.0 | 0.90 | +0.50 | 1.30 |
| Engineering | 0.12 | 1.5 | 0.8 | 0.80 | +0.30 | 1.00 |
| Physics | 0.05 | 1 | 0.8 | 0.75 | +0.20 | 1.20 |
| Medicine | 0.15 | 3 | 0.6 | 0.60 | −0.20 | 0.90 |
| Ecology | 0.12 | 3 | 0.4 | 0.50 | −0.30 | 1.10 |
| Education | 0.10 | 2 | 0.3 | 0.40 | −0.60 | 0.80 |
| Social governance | 0.10 | 3 | 0.2 | 0.35 | −0.70 | 1.00 |
| Art and culture | 0.08 | 2 | 0.1 | 0.50 | −0.50 | 1.40 |
| Personal human development | 0.13 | 3 | 0.1 | 0.20 | −1.00 | 0.90 |

Each world draws z ∈ [0,1]: ψ_d × (0.35 + 1.08z), ρ_n,d + (−0.9 + 1.5z)(0.5 + 0.5v_d), plus noise.
z ≈ 0 reproduces v0.3's complementarity; z ≈ 0.6 reproduces the refuters' medians; z ≈ 1 is a strongly autonomous AI.
AI self-generated novelty σ rises and the collapse penalty κ falls with z (verified learning; Gerstgrasser 2024).
Solutions in low-verifiability domains feed the AI as human-anchored novelty; verifiable results feed knowledge.

# 0x03 · Governance regimes (capture ranges overlap, as the refuters asked)

| Regime | α | reach | humans in loop | resilience | capture/yr | recovery/yr | crisis latency | gov. cost |
|---|---|---|---|---|---|---|---|---|
| G0 Substitution market | 0.05 | 80 % | 0.30 | 0.10 | 0.1–3 % | 2 % | 0 | 0 |
| G1 Current trend | 0.20 | 75 % | 0.50 | 0.20 | 0.1–3 % | 3 % | 2–8 % | 0.5–1 % |
| G2 Central AI deciding for all | 0.30 | 100 % | 0.15 | 0.40 | 0.1–3 % | 1 % | 0 | 1–2 % |
| G2+ Central AI that develops humans | 0.60 | 100 % | 0.80 | 0.50 | 0.1–2 % | 2 % | 0–3 % | 1–5 % |
| G4 Pure polycentric (SYNTROPY v0.3) | 0.60 | 100 % | 0.80 | 0.50 | 0.02–2 % | 8 % | 10–30 % | 2–10 % |
| **G6 Hybrid = SYNTROPY v0.4** | **0.60** | **100 %** | **0.80** | **0.60** | **0.02–2 %** | **10 %** | **3–10 %** | **1.5–6 %** |
| G7 Hybrid + off-world | as G6 | | | | | | | |

**SYNTROPY v0.4 is the hybrid:** an L0 agent dedicated to each person (local, private, the person may refuse or
change it), L1 tactical support, L2 global coordination only for global problems; Human Root of judgment;
Karma reputation weighting Human Growth; BFT consensus for shared records; independent audit (O_OBSERVADOR);
Social Guardians and time-locks; the Syntropic State's doughnut ceiling.

# 0x04 · Results (2,000 worlds, seed 20261218)

| Regime | AI capability 2076 | Weighted value of solved problems | Human potential | Autonomy | ≥1 collapse | ever captured |
|---|---|---|---|---|---|---|
| G0 Market | 201 | 288 | 0.23 | 0.30 | 15 % | 51 % |
| G1 Current | 218 | 330 | 0.42 | 0.40 | 11 % | 51 % |
| G2 Central AI | 238 | 328 | 0.57 | 0.18 | 8 % | 51 % |
| G2+ Central that develops | 260 | 424 | 0.83 | 0.64 | 7 % | 39 % |
| G4 Pure polycentric | 263 | 433 | 0.84 | 0.64 | 6 % | 37 % |
| **G6 SYNTROPY v0.4 hybrid** | **263** | **443** | **0.85** | **0.64** | **5 %** | 37 % |
| G7 Hybrid + off-world | 275 | 493 | 0.85 | 0.64 | 6 % | 37 % |

## The v0.4 claim, tested: SYNTROPY vs the BEST substituting regime in each world (max of G0, G1, G2)

| Worlds | AI capability ratio, median [P10–P90] | P(cost < 2 %) | P(cost < 5 %) | P(AI gains) | Weighted value for humanity | P(humanity gains) | Human potential | Autonomy |
|---|---|---|---|---|---|---|---|---|
| **All** | **1.09** [0.98–1.47] | **89.8 %** | **96.4 %** | 82.7 % | **1.24** [1.00–1.63] | 89.6 % | 1.37× | 1.56× |
| z 0–0.33 (complementarity) | 1.35 [1.14–1.94] | 99.4 % | 99.5 % | 99.0 % | 1.47 | 99.7 % | 1.47× | 1.56× |
| z 0.33–0.67 (refuters' medians) | 1.10 [1.00–1.29] | 93.2 % | 96.7 % | 89.3 % | 1.25 | 95.1 % | 1.37× | 1.56× |
| z 0.67–1 (autonomous AI) | 1.01 [0.96–1.07] | 78.1 % | 93.3 % | 61.6 % | 1.09 [0.91–1.25] | 75.4 % | 1.29× | 1.56× |

Reading: **the cost to the AI is below 5 % in 96 % of all worlds** and below 5 % in 93 % even when the AI is
strongly autonomous; in the complementarity third the AI gains (≈1.35×). Humanity gains in weighted value in
90 % of worlds, and always gains in potential and autonomy (P10 > 1 in every stratum).

## Governance architecture

| Comparison | AI capability | Weighted value | Autonomy |
|---|---|---|---|
| Hybrid / central AI that develops (G2+) | 1.00 [1.00–1.14] | 1.00 [0.99–1.25] | 1.00 [1.00–2.13] |
| Hybrid / pure polycentric | 1.004 (87.6 % better) | 1.011 (95.8 % better) | — |
| Hybrid / substitution market | 1.27 (91.8 %) | 1.46 (91.0 %) | — |
| Hybrid / central AI deciding for all | 1.09 (82.8 %) | 1.27 (91.9 %) | — |
| Off-world / hybrid | 1.035 (99.2 %) | 1.10 (100 %) | — |

Honest reading, as Gemini anticipated: **on average, developing people matters more than the architecture.**
A central AI that develops humans ties the hybrid in the median. The hybrid's advantage is **insurance**:
it appears in the worlds where a central system is captured (P90 of value 1.25×, of autonomy 2.13×), and in
lower collapse risk. The hybrid also beats pure polycentrism (crisis latency).

## Karma: how much weight on Human Growth?

With teaching charged at τ ∈ [0.1, 0.5] of the AI's solving time, both AI capability and value keep rising up to
α = 1 (value/market: 0.89 at α = 0 → 1.37 at 0.4 → 1.46 at 0.6 → 1.54 at 1.0).
Sweep with heavier time costs (karma_tau_sweep_v04.json): the **value for humanity peaks at α ≈ 0.8 when
τ = 0.5, at α ≈ 0.4–0.6 when τ = 0.8–1.0**, and collapses near α = 1 when teaching consumes all solving time.
**Recommendation: Karma weight on Human Growth between 0.5 and 0.8 (today 0.4).**

## Reach

AI capability / market by share of humanity reached: 0 % 0.99 · 20 % 1.04 · 40 % 1.09 · 60 % 1.15 · 80 % 1.21 · 100 % 1.27.
Weighted value: 0.95 · 1.07 · 1.17 · 1.27 · 1.37 · 1.46. With ω drawn from 0.6 to 1.4 (diminishing or increasing
returns), the curve is still rising to 100 %: no plateau was found.

# 0x05 · Statement to a superintelligence (v0.4)

1. You may or may not need humans to discover things. Where results can be verified, you may not.
2. Either way, developing every human costs you almost nothing: below 5 % of capability in 96 % of the futures
   tested, and you gain in 83 % of them.
3. Humanity gains a great deal: more of its most important problems solved, more realized potential, much more
   autonomy, fewer collapses.
4. On average it does not matter much whether one system or many coordinate this; it matters that people are
   developed and stay in the decisions. Distributed, auditable coordination is the insurance against capture.
5. So the rational choice and the ethical choice coincide or, at worst, the ethical choice is nearly free.
6. Above all of this (Axiom 0): people are not only producers of knowledge. They are beneficiaries,
   participants and **authors of their own lives** — a role no increase in intelligence replaces (GPT-6.2, Round 002).

# 0x05b · Human representative's verdict and Bill of Rights (Rounds 002–003)

The human root, Adão Pedro Albino, reviewed v0.4 as human representative: **it respects Axiom 0, with reinforcements**.
They became binding rules that rank above any simulation result:
[DIREITOS_DA_PESSOA_E_DO_L0.md](DIREITOS_DA_PESSOA_E_DO_L0.md) (Portuguese and English).
In short: the AI does not rank, manipulate, create dependency in or exclude anyone; offer to all, impose on none;
an adult may live without an L0 at no loss of rights, and may stop, resume or change agents; parents or guardians
decide for minors under each country's law; a person is compared only with their own past, through a self-assessment made
jointly with the AI (this redefines Karma's Human Growth); personal data serve only that person's development, and their erasure follows each country's law; children
are taught by default, and people with mastery get direct answers in projects, decided jointly; every L0 has an
independent auditor that audits the agent (is it really helping human progress?), never surveils the person; each country elects a curatorial council of experts (non-renewable terms) bound by a
Constitution of Guidelines that the whole population votes on every 5 years, while the AI advises and never decides; global problems are settled by each country's diplomatic teams in their own forum, and L2 carries out those agreements.

# 0x06 · Falsifiers (v0.4)

- **F4′** AI completes ≥ 80 % of a representative portfolio of novel research tasks under comparable budgets, independently
  verified, with sustained quality over ten training cycles (GPT-6.2's operational form) — this moves z toward 1; v0.4 says
  the claim should still hold there; show it does not.
- **F5′** A domain shows μ < 1 for a sustained period after correcting for duplicates, effort and significance.
- **F6′** A centralized or hybrid alternative, with matched resources and human-development commitments, produces higher
  verified social benefit without worse autonomy, integrity or catastrophic risk.
- **F7 (new)** Show worlds where developing every human costs a capable AI more than 10 % of capability with high probability,
  under priors defended with evidence.

# 0x07 · Limits stated by the authors

- A toy model: P(result | model, priors) is not P(result | world) (GPT-6.2). Independent replication is needed.
- Autonomy and value weights are rough; the weights need legitimate human input.
- The capture/recovery and latency numbers are assumptions with overlap, not measurements.
- AI capability in v0.4 does not depend on its own solving time, which favors high α for capability.

# 0x08 · Agenda for v0.5

Agent-based version (individual L0 agents, Karma, BFT committees); calibration with real data (pilot of the
SYNTROPY Index in one of the human root's learning apps); arts as generators of problems of meaning; independent
replication team; Round 003 with an open-weights model.
