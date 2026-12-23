# -*- coding: utf-8 -*-
"""Attacks on v3 (autor=1). poucos: only 10 % of people ever open new problems | repete: ideas repeat, distinct novelty saturates |
os_dois: both, no aim effect, AI 3x as inventive (worst case for us) | semente: other seed"""
import sys, json, random, coevolucao_cada_humano_v3 as v
a = sys.argv[1]; base = v.mundo
def mundo(seed):
    p = base(seed); r = random.Random(seed + 99)
    if a in ("poucos", "os_dois"): p["cria"] = [x if r.random() < 0.1 else 0.0 for x in p["cria"]]
    if a in ("repete", "os_dois"): p["dup"] = 0.1
    return p
v.mundo = mundo
print(json.dumps([v.nivel(s, 3.0 if a == "os_dois" else 1.0, a != "os_dois", 22 if a == "semente" else 21, 100, 6) for s in (0.5, 0.9, 1.0)], ensure_ascii=False))
