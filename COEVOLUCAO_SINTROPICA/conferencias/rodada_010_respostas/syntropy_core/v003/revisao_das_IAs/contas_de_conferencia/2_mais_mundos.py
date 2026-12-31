"""Seis mundos por cenario bastam? Mesmos cenarios da semente 7, com 6 e com 30 mundos."""
import sys; sys.path.insert(0, sys.argv[1])
import syntropy_core as s
a,b=s.varrer(semente=7,mundos=6),s.varrer(semente=7,mundos=30)
print({m:{k:f"{v:.0%}" for k,v in s.resumo(x)["melhor"].items()} for m,x in (("6",a),("30",b))}, "mudaram", sum(s.quem_vence(x[1])!=s.quem_vence(y[1]) for x,y in zip(a,b)),"de 300")
