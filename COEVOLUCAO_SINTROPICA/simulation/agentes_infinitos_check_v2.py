# -*- coding: utf-8 -*-
"""Robustness check of agentes_infinitos_model_v2: other seeds, all objections on. Usage: python agentes_infinitos_check_v2.py SEED"""
import sys, json
import agentes_infinitos_model_v1 as v1, agentes_infinitos_model_v2 as v2
s = int(sys.argv[1]); ps = v1.amostra(1000, s, v2.FAIXAS)
print(json.dumps({"seed": s, **{k: {m: "%.1f%%/%.2f" % ((lambda c: (100 * c["ruptura"], c["problemas"]))(v2.celula(r, ps, m, v2.CRIT))) for m in (1, 10, 100)} for k, r in v2.R.items() if k != "I2"}}))

# I8 (default to slowing without a valid audit) and an earlier start of hiding
f = lambda c: "%.1f%%/%.2f" % (100 * c["ruptura"], c["problemas"])
I7 = v2.R["I7"]
for nome, kw in {"I7": {}, "I8_capture_noticed_half": {"sabe": 0.5}, "I8_capture_always_noticed": {"sabe": 1.0},
                 "I7_hides_from_zero": {"limiar": 0.0}, "I8half_hides_from_zero": {"limiar": 0.0, "sabe": 0.5}}.items():
    print(s, nome, {m: f(v2.celula(I7, ps, m, v2.CRIT, **kw)) for m in (1, 10, 100)})
