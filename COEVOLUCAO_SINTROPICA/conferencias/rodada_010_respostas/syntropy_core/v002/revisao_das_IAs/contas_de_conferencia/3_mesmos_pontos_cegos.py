import sys; sys.path.insert(0,sys.argv[1]); sd=int(sys.argv[2]); conj=sys.argv[3]=="conjunto"
import syntropy_core as s
def cel(p):
    S,E=p["semelhanca"],p["erro_comum"]; ec=min(S,E)      # pontos cegos encaixados: os mesmos
    # (chance, ve_pessoa, ve_critico)
    return ((S-ec,p["liberdade"],0),(ec,0,0),(E-ec,0,1),(1-S-(E-ec),1,1))
def ach(p,erros,gente=(),criticos=()):
    f=[1.0]*len(erros)
    for c,a in gente: f[a]*=1-p["alcance"]*c
    t=0
    for d,e in enumerate(erros):
        ap=1-f[d]; ac=1-(1-p["forca_critico"])**criticos[d] if criticos else 0
        t+=sum(e*c*(1-(1-vp*ap)*(1-vc*ac)) for c,vp,vc in cel(p))
    return t
s.achados=ach
def G(obs,esc,pal,p,ret=False):
    f=[1.0]*len(pal)
    for i in esc: f[obs[i][1]]*=1-p["alcance"]*obs[i][0]
    n=len(obs)*p["criticos_por_pessoa"]
    def esp(x):
        t=sum(w*sum(c*(1-(1-vp*(1-q))*(1-vc*(1-(1-p["forca_critico"])**(x*n*w)))) for c,vp,vc in cel(p)) for w,q in zip(pal,f))
        return (1-p["sozinha"])*t-x*(p["custo"]+p["falso_criticos"])-len(esc)/len(obs)*(p["custo"]+p["falso_pessoas"])
    x=max(s.GASTOS,key=esp); return (x,esp(x)) if ret else x
if conj:
    s.gasto_em_criticos=G
    s.decidir=lambda obs,pal,p:(lambda o:max((o[:k] for k in (0,3,8,15,30,60,100,150,225,300)),key=lambda e:G(obs,e,pal,p,True)[1]))(sorted(range(len(obs)),key=lambda i:-obs[i][0]*pal[obs[i][1]]))
g=s.media(200); r=s.resumo(s.varrer(semente=sd))
print("MESMOS PONTOS CEGOS","conjunto" if conj else "v002",sd,{k:round(v,3) for k,v in g.items() if k in("criticos","metade","escolhidos_e_criticos","criticos_a_gosto","mistura_a_gosto")},{k:f"{v:.0%}" for k,v in r["melhor"].items() if v>=.02},f"mistura {r['sinergia_qualquer']:.1%} metade {r['sinergia_metade']:.0%}")
