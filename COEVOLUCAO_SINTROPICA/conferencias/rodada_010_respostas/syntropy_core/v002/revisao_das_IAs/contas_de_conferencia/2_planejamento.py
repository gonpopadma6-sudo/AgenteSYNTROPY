import sys; sys.path.insert(0,sys.argv[1]); sd=int(sys.argv[2]); modo=sys.argv[3]
import syntropy_core as s
G0=s.gasto_em_criticos; D0=s.decidir
def G(obs,esc,pal,p,ret=False):
    f=[1.0]*len(pal)
    for i in esc: f[obs[i][1]]*=1-p["alcance"]*obs[i][0]
    n=len(obs)*p["criticos_por_pessoa"]; S,E,L=p["semelhanca"],p["erro_comum"],p["liberdade"]
    def esp(x):
        t=0
        for w,q in zip(pal,f):
            ap=1-q; ac=1-(1-p["forca_critico"])**(x*n*w)
            t+=w*(S*(1-E)*L*ap+(1-S)*(1-(1-(1-E)*ap)*(1-ac)))
        return (1-p["sozinha"])*t-x*(p["custo"]+p["falso_criticos"])-len(esc)/len(obs)*(p["custo"]+p["falso_pessoas"])
    x=max(s.GASTOS,key=esp); return (x,esp(x)) if ret else x
if modo!="base": s.gasto_em_criticos=G
if modo=="conjunto":
    # mistura_a_gosto passa a usar o melhor par (pessoas, criticos) segundo o que a IA ve e as cegueiras medias
    def mundo2(sem,**m):
        r=M0(sem,**m); return r
    M0=s.mundo
    def decidir(obs,pal,p):
        o=sorted(range(len(obs)),key=lambda i:-obs[i][0]*pal[obs[i][1]])
        return max((o[:k] for k in (0,3,8,15,30,60,100,150,225,300)),key=lambda e:G(obs,e,pal,p,True)[1])
    s.decidir=decidir
g=s.media(200)
r=s.resumo(s.varrer(semente=sd,mundos=6))
print(modo,sd,"base: crit",round(g["criticos_a_gosto"],3),"mist",round(g["mistura_a_gosto"],3),"escolhe",round(g["_escolheria"],2),"| melhor",{k:f"{v:.0%}" for k,v in r["melhor"].items() if v>=.01},"| mistura",f"{r['sinergia_qualquer']:.1%}")
