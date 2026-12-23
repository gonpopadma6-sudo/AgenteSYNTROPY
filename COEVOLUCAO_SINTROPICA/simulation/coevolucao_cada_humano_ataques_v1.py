# -*- coding: utf-8 -*-
"""Attacks on coevolucao_cada_humano_v1. Usage: python coevolucao_cada_humano_ataques_v1.py ATTACK
fiel: the AI alone never deviates (removes our advantage from the auditor) | lenta: people teach the AI 5x less |
sem_novidade: problems never change | muita_novidade | semente2: other seed"""
import sys, statistics as st, coevolucao_cada_humano_v1 as v
a = sys.argv[1]; seed = 2 if a == "semente2" else 1
F = v.FAIXAS
if a == "fiel": F["desvio"] = (0, 0)
if a == "lenta": F["c"] = (0.01, 0.08)
if a == "sem_novidade": F["novo"] = (0, 0)
if a == "muita_novidade": F["novo"] = (0.10, 0.30)
for sub in (0.25, 0.5, 0.75, 0.9, 1.0):
    r = v.nivel(sub, seed, 200, 10); g = r["regimes"]
    print("%-14s sub=%.2f H1=%+.1f%% (>5%% em %.0f%%) H2=%.0f%% aceita=%.0f%% | Q projeto %.2f, IA sozinha %.2f, vence em %.0f%%" % (a, sub, 100*r["H1_ganho_mediano"], 100*r["H1_mundos_acima_de_5"], 100*r["H2_pessoas_com_efeito_positivo"], 100*r["por_tipo"]["aceita"], g["PROJETO"]["Q"], g["IA_SOZINHA"]["Q"], 100*r["projeto_vence_IA_sozinha"]))
