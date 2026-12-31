"""Muda um numero por vez, a partir do ponto de partida. Mostra juntos, so criticos e a diferenca."""
import sys; sys.path.insert(0,sys.argv[1])
import syntropy_core as s
for k in (s.MESMO_GASTO+s.GASTO_LIVRE+("sorteados","_parte")): print(k,tuple(round(x,3) for x in s.media()[k]))
for k in ("coincidem","semelhanca","liberdade","erro_comum"):
    print(k)
    for v in (0,.1,.2,.3,.4,.5,.6,.7,.75,.8,.9,1):
        r=s.media(100,**{k:v}); print(f"  {v}: {r['juntos'][2]:.3f} x {r['criticos'][2]:.3f}  {r['juntos'][2]-r['criticos'][2]:+.4f} {s.efeito_das_pessoas(r)} chama {r['_parte'][0]:.0%}")
