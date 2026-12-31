"""Critica do DeepSeek: com gasto livre, o plano conjunto pode gastar mais que o total? Quantas vezes, e isso muda quem vence?"""
import sys; sys.path.insert(0, sys.argv[1])
import syntropy_core as s
n=passa=venceu=0; maior=0
for sd in (7,8,9):
    for conf,r in s.varrer(semente=sd):
        p={**s.PADRAO,**conf}; razao=r["juntos"][1]/s.orcamento(p); n+=1
        maior=max(maior,razao)
        if razao>1.0001: passa+=1; venceu+= s.quem_vence(r)=="juntos"
print("cenarios",n,"| acima do total:",passa,"| desses, juntos vencem:",venceu,"| maior gasto (1 = total):",round(maior,2))
