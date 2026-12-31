"""Critica do Gemini a v004: a IA trata a nota imprecisa da pessoa (visto) como capacidade verdadeira.
Aqui ela usa a media da capacidade verdadeira de quem tem aquela nota. So muda a decisao dela, nao o mundo."""
import sys, random, bisect; sys.path.insert(0,sys.argv[1])
import syntropy_core as s
from concurrent.futures import ProcessPoolExecutor
rng=random.Random(99); PARES=[(rng.random()**3,rng.random()**3) for _ in range(12000)]
antigo=s.planejar; tabela={}
def tab(q):
    if q not in tabela:
        v=sorted((q*c+(1-q)*r,c) for c,r in PARES); J=200
        tabela.clear(); tabela[q]=([sum(x for x,_ in v[i:i+J])/J for i in range(0,len(v),J)],[sum(c for _,c in v[i:i+J])/J for i in range(0,len(v),J)])
    return tabela[q]
def estima(q,visto):
    X,Y=tab(q); i=bisect.bisect(X,visto)
    if i==0: return Y[0]
    if i==len(X): return Y[-1]
    f=(visto-X[i-1])/(X[i]-X[i-1]); return Y[i-1]+f*(Y[i]-Y[i-1])
def novo(obs,palpite,p): return antigo([(estima(p["previsao"],v),a) for v,a in obs],palpite,p)
def roda(a):
    sd,corr=a; s.planejar=novo if corr else antigo
    return [(c["previsao"],s.efeito_das_pessoas(r),r["juntos"][0]-r["criticos"][0],r["juntos"][2]-r["criticos"][2],r["_parte"][0]) for c,r in s.varrer(semente=sd)]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as e: res=list(e.map(roda,[(k,c) for c in (0,1) for k in (7,8,9)]))
    for c,nome in ((0,"como esta"),(1,"nota corrigida")):
        x=sum(res[c*3:c*3+3],[]); print(nome,{k:sum(z[1]==k for z in x) for k in ("ajuda","nao muda","atrapalha")},
          "| nao compensa com previsao ate 0,5:",sum(z[1]=="atrapalha" and z[0]<=.5 for z in x),"| com folga:",sum(z[3]>.01 for z in x),sum(z[3]<-.01 for z in x),
          "| acha mais:",sum(z[2]>.001 for z in x),"| ganho medio",round(sum(z[3] for z in x)/900,5),"| chama alguem",sum(z[4]>0 for z in x),"todas",sum(z[4]>.999 for z in x))
    for f,n in ((antigo,"como esta"),(novo,"nota corrigida")):
        s.planejar=f; r=s.media(); print("partida",n,[round(r["juntos"][2],4),round(r["criticos"][2],4)],"chama",round(r["_parte"][0],3))
