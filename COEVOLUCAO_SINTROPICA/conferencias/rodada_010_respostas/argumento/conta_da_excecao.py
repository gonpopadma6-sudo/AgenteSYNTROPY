"""Usa a simulacao v004 (suposicoes nossas, nao medidas). Tres perguntas:
A. Desenvolver TODAS compensa so pelo interesse da IA? Com que custo passaria a compensar?
B. Quanto vale a ULTIMA pessoa para a IA, e para ela mesma?
C. Se excluir UMA pessoa deixar todas um pouco menos livres (medo de ser a proxima), quanto medo basta para nao compensar?
Rodar: python conta_da_excecao.py PASTA_V004"""
import sys, random; sys.path.insert(0,sys.argv[1])
import syntropy_core as s
def achados(L,quantos=300,y=.2,mundos=300,**k):
    p={**s.PADRAO,"liberdade":L,**k}; t=0
    for w in range(mundos):
        r=random.Random(1000+w); er,ru=s._pesos(r,p["areas"]),s._pesos(r,p["areas"])
        pal=[(1-p["cegueira"])*a+p["cegueira"]*b for a,b in zip(er,ru)]
        g=[(r.random()**3,r.randrange(p["areas"])) for _ in range(300)][:quantos]
        t+=(1-p["sozinha"])*s.juntar(p,er,s.chance_pessoas(p,p["areas"],g),s.chance_criticos(p,pal,y))
    return t/mundos
o=s.orcamento(s.PADRAO)
for co in (0,.5,1):
    k={"coincidem":co}; so=achados(.8,0,**k)
    for L in (.8,1):
        extra=achados(L,**k)-so; print(f"A coincidem={co} liberdade={L}: todas acrescentam {extra:.4f}; custam {o:.3f}; compensa se o custo cair para {extra/o:.0%} do atual")
    tudo,menos=achados(.8,**k),achados(.8,299,**k); c1=o/300
    print(f"B ultima pessoa rende {tudo-menos:.6f} e custa {c1:.6f}")
    incl=(achados(.85,**k)-achados(.75,**k))/.1
    if incl<1e-9: print("C liberdade nao pesa aqui: a regra sem excecao NAO se paga"); continue
    print(f"C excluir uma economiza {c1:.6f}, perde {tudo-menos:.6f}; medo que anula a economia: queda de {(c1-(tudo-menos))/incl:.4f} na liberdade (de 0,8)")
