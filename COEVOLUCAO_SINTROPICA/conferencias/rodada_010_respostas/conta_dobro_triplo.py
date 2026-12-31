"""E se o desenvolvimento humano tivesse sido o dobro ou o triplo? Ilustracao, nao previsao.
Medida usada: esforco de pesquisa. Ideias ficam mais dificeis: g = c * E / A**beta (Bloom e outros, 2020).
Esforco cresce 4,3% ao ano (EUA desde 1930) ou 6,8% (chips desde 1971). beta 3,1 (economia) ou 0,2 (chips).
E = pessoas**a * maquinas**(1-a): a=1, so gente importa; a=0,5, maquinas e dinheiro pesam metade e nao aumentam.
Resultado: quantos anos ANTES de 2026 o nivel de hoje teria sido alcancado, com mais gente desde 1950 ou desde 1900."""
from math import log, exp
def nivel(m, inicio, gS, beta, a, ate=2026, dt=.02, quando=None):
    # comeca em 1850 no ritmo de equilibrio; A em logaritmo
    c=gS/beta; t=1850.; lA=0.
    while t<ate:
        E=exp(gS*(t-1850))*(m**a if t>=inicio else 1)
        lA+=c*E*exp(-beta*lA)*dt; t+=dt
        if quando is not None and lA>=quando: return t
    return lA
for inicio in (1950,1900):
    print("mais gente desde",inicio)
    for nome,gS,beta in (("economia",.043,3.1),("chips",.068,.2)):
        hoje=nivel(1,inicio,gS,beta,1)
        for a in (1,.5):
            r=[2026-nivel(m,inicio,gS,beta,a,quando=hoje) for m in (2,3)]
            print(f"  {nome:9} a={a}: dobro {r[0]:.1f} anos antes; triplo {r[1]:.1f}; formula ln(m)*a/g: {a*log(2)/gS:.1f} e {a*log(3)/gS:.1f}")
print("Teto, se TUDO andasse 2x ou 3x mais rapido desde 1950: nivel de hoje em",1950+76/2,"e",round(1950+76/3))
print("Pesquisadores por milhao: mundo 1652 (2020), paises ricos 4607 (2022): razao",round(4607/1652,2))
