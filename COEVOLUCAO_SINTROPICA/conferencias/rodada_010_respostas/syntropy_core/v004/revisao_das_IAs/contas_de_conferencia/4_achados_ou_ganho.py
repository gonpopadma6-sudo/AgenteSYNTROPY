"""Critica do GPT a v004: separar erros achados, gasto e ganho; e apoio (juntos) de troca (pessoas no lugar dos criticos)."""
import sys; sys.path.insert(0,sys.argv[1])
import syntropy_core as s
from collections import Counter
T=s.EMPATE; t=Counter(); mais=Counter(); troca=Counter(); acha=Counter(); menos_crit=0; ajuda=0
for sd in (7,8,9):
    for c,r in s.varrer(semente=sd):
        e=s.efeito_das_pessoas(r); d=r["juntos"][0]-r["criticos"][0]; o=s.orcamento({**s.PADRAO,**c})
        t[e]+=1; mais[e]+=d>T; acha["mais" if d>T else "menos" if d<-T else "igual"]+=1
        if e=="ajuda":
            y=r["_parte"][1]; y0=r["criticos"][1]/o
            troca["sem nenhum critico" if y<1e-12 else "menos criticos que antes" if y<y0-1e-9 else "criticos iguais ou mais"]+=1
            troca["tambem vence so pessoas"]+= r["juntos"][2]>r["pessoas"][2]+T
print("efeito no ganho",dict(t)); print("destes, acharam mais erros",dict(mais)); print("erros achados, juntos x so criticos",dict(acha)); print("quando ajuda",dict(troca))
r=s.media(); print("partida: criticos juntos",r["_parte"][1],"so criticos",r["criticos"][1]/s.orcamento(s.PADRAO))
