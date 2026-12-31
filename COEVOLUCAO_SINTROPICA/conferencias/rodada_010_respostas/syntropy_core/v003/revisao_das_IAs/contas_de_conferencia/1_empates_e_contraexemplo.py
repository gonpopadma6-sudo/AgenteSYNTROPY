"""Confere a critica do GPT-6 a v003. Rodar: python 1_empates_e_contraexemplo.py PASTA_DA_V003"""
import sys; sys.path.insert(0, sys.argv[1])
import syntropy_core as s
from collections import Counter
T=.001; tot=Counter(); av=Counter()
for sd in (7,8,9):
    for _,r in s.varrer(semente=sd):
        g={k:r[k][2] for k in s.GASTO_LIVRE}; o=sorted(g,key=g.get,reverse=True)
        tot[o[0] if g[o[0]]>g[o[1]]+T else "empate"]+=1
        # de que tipo e o empate? e: acrescentar pessoas ajuda, atrapalha ou da no mesmo que so criticos?
        d=g["juntos"]-max(g["ninguem"],g["pessoas"],g["criticos"])
        av["pessoas ajudam" if d>T else "da no mesmo" if d>=-T else "plano conjunto rende menos"]+=1
        if abs(d)<=T: av["empate: ela nao chama ninguem" if r["_parte"][0]==0 else "empate: chama alguem sem efeito"]+=1
print(dict(tot)); print(dict(av))
r=s.media(40,liberdade=0,coincidem=1,criticos_por_pessoa=1,forca_critico=.2,alcance=.6,previsao=1)
print("contraexemplo",{k:round(r[k][2],3) for k in s.GASTO_LIVRE})
