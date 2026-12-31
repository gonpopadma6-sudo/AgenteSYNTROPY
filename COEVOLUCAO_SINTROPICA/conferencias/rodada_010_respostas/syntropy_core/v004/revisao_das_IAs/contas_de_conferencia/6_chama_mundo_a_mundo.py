"""Critica do Gemini a v004: chama_alguem e chama_todos usam a media de 6 mundos. Aqui, mundo a mundo.
Tambem confere o excesso de confianca com previsao=0: ganho esperado x ganho de verdade."""
import sys; sys.path.insert(0,sys.argv[1])
import syntropy_core as s
orig=s.mundo; reg=[]
def m(sem,**k):
    r=orig(sem,**k); reg.append(r["_parte"][0]); return r
s.mundo=m
for sd in (7,8,9): s.varrer(semente=sd)
g=[reg[i:i+6] for i in range(0,len(reg),6)]
print("mundos",len(reg),"chama alguem",sum(x>0 for x in reg),"todas",sum(x>.999 for x in reg))
print("cenarios",len(g),"alguem em algum mundo",sum(max(x)>0 for x in g),"alguem na maioria",sum(sum(y>0 for y in x)>3 for x in g),"todas em algum mundo",sum(max(x)>.999 for x in g))
s.mundo=orig; pl=s.planejar; esp=[]
def planejar(o,q,p):
    r=pl(o,q,p); quem,y=r["juntos"]
    esp.append((1-p["sozinha"])*s.juntar(p,q,s.chance_pessoas(p,len(q),[o[i] for i in quem]),s.chance_criticos(p,q,y))-(len(quem)/len(o)+y)*s.orcamento(p)); return r
s.planejar=planejar
for pv in (0,.5,1):
    esp.clear(); r=s.media(100,previsao=pv,cegueira=0); print("previsao",pv,"esperava",round(sum(esp)/100,4),"teve",round(r["juntos"][2],4))
