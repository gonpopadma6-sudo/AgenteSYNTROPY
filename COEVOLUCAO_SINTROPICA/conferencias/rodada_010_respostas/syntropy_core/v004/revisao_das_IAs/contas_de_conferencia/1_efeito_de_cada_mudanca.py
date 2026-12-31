"""Mesmos 900 cenarios em v003, v004 sem teto e v004. Rodar: python 1_... PASTA_V004 PASTA_V003"""
import sys, importlib.util
from collections import Counter
def abre(pasta,nome):
    sp=importlib.util.spec_from_file_location(nome,pasta+"/syntropy_core.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
n,v=abre(sys.argv[1],"n"),abre(sys.argv[2],"v")
def casos(m,**extra):
    if extra: m.PADRAO.update(extra)
    r=[(sd,c,x) for sd in (7,8,9) for c,x in m.varrer(semente=sd)]
    if extra: m.PADRAO.update(teto=1)
    return r
def mostra(nome,cs):
    N=len(cs); d=[x["juntos"][2]-x["criticos"][2] for _,_,x in cs]
    print(f"\n{nome}: vence", dict(Counter(n.quem_vence(x) for *_,x in cs)))
    for l in (.0005,.001,.005,.01):
        print(f"  limite {l}: ajuda {sum(a>l for a in d)} nao muda {sum(abs(a)<=l for a in d)} atrapalha {sum(a<-l for a in d)}")
    print("  por sorteio, ajuda:",[f"{sum(n.efeito_das_pessoas(x)=='ajuda' for s,_,x in cs if s==k)/300:.1%}" for k in (7,8,9)],
          "| chama alguem",sum(x["_parte"][0]>0 for *_,x in cs),"todas",sum(x["_parte"][0]>.999 for *_,x in cs),"| ganho medio",round(sum(d)/N,5),"maior perda",round(min(d),4),"maior ganho",round(max(d),4))
    print("  nao muda e nao chama ninguem:",sum(abs(a)<=.001 and x["_parte"][0]==0 for a,(_,_,x) in zip(d,cs)), "| gasto acima do total:",sum(x["juntos"][1]>n.orcamento({**n.PADRAO,**c})+1e-9 for _,c,x in cs))
mostra("v003",casos(v)); mostra("v004 sem teto",casos(n,teto=2)); final=casos(n); mostra("v004",final)
print("\nOnde ajuda (v004):")
for k in ("liberdade","coincidem","semelhanca","erro_comum","sozinha","criticos_por_pessoa"):
    corte=10 if k=="criticos_por_pessoa" else .5
    for nome,f in (("ate",lambda z:z<=corte),("acima de",lambda z:z>corte)):
        g=[x for _,c,x in final if f(c[k])]; print(f"  {k} {nome} {corte}: {sum(n.efeito_das_pessoas(x)=='ajuda' for x in g)/len(g):.0%} de {len(g)}")
for sd in (7,8,9):
    r=n.resumo([(c,x) for s,c,x in final if s==sd]); print(sd,{k:round(z,3) for k,z in r.items() if not isinstance(z,dict)})
