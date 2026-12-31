import sys; sys.path.insert(0,sys.argv[1]); sd=int(sys.argv[2])
import syntropy_core as s
c=s.varrer(semente=sd); r=s.resumo(c); n=len(c)
F=lambda x:f"{x/n:.1%}"
so=lambda g:max(0,g["criticos"],g["todos_livres"],g["escolhidos"],g["criticos_a_gosto"],g["sorteados"],g["todos_dirigidos"])
A=("metade","escolhidos_e_criticos","mistura_a_gosto")
q=sum(max(g[k] for k in A+("todos_e_criticos",))>so(g) for _,g in c)
q2=sum(max(g[k] for k in A)>so(g) for _,g in c)
q3=sum(max(g[k] for k in A)>max(v for k,v in g.items() if k in s.NOMES and k not in A+("todos_dirigidos","todos_e_criticos")) for _,g in c)
met=det=mud=dp=0; fav=0
for p,g in c:
    # achado bruto = ganho + custos
    fp,fc=p["falso_pessoas"],p["falso_criticos"]
    C=g["criticos"]+fc; T=g["todos_livres"]+fp; M=g["metade"]+.5*fp+.5*fc
    a=g["metade"]>max(g["criticos"],g["todos_livres"]); b=M>max(C,T)
    met+=a; det+=b; mud+=a!=b; dp+=T>C
print(sd,"dirigidos melhor",F(sum(max(s.NOMES,key=lambda k:g[k])=="todos_dirigidos" for _,g in c)),"dobrado melhor",F(sum(max(s.NOMES,key=lambda k:g[k])=="todos_e_criticos" for _,g in c)),
"| mistura",F(q),"sem dobrado",F(q2),"sem dirigidos",F(q3),"| metade liquida",F(met),"so achados",F(det),"mudou",mud,"pessoas>criticos so achados",F(dp))
