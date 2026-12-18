# Simulações do Estado Sintrópico · Relatório v1

> **Aviso (18/12/2026): ilustração, não prova.** Os números deste documento saem de modelos de brinquedo: mostram as consequências do que nós supusemos, não fatos do mundo. Convidamos qualquer pessoa ou IA a refazer as contas com regras definidas antes. Versão atual do projeto: [v0.5](SYNTROPIC_PROTOCOL_v0.5.md).


*Projeto Integrado v1 · Adão Pedro Albino e Claude · 17/12/2026*
*Modelo: `simulation/estado_sintropico_model_v1.py` (Python padrão, semente 20261219). Resultados: `simulation/estado_sintropico_v1_seed20261219.json`.*

## A pergunta
Até onde o Estado Sintrópico chega de verdade? Ele melhora a vida das pessoas? Cabe dentro dos limites do planeta?
Quais peças fazem mais diferença? Onde ele falha?

## Como foi feito, em palavras simples
- Simulamos uma sociedade com **5 grupos de renda**, do mais pobre ao mais rico, de **2026 a 2076**.
- Cada grupo tem as **10 capacidades de Nussbaum**, de 0 a 1. A média delas é o **Índice Sintrópico**.
- A **rosquinha** usa duas réguas:
  - **piso social:** capacidade abaixo de 0,55 é privação;
  - **teto ecológico:** a pegada ecológica, que hoje é de cerca de 1,7 planeta e deveria caber em 1.
- Cada uma das **12 peças** do projeto liga ou desliga. Assim dá para comparar com o mundo real e medir o peso de cada uma.
- Usamos **1.000 futuros diferentes**, sorteando as incertezas. Por exemplo: quanto um agente de IA ajuda a aprender, quanto a IA tira empregos, quanto a poluição cai por ano.
- Os pontos de partida vêm de dados reais aproximados:
  - IDH do mundo (Pnud);
  - pegada ecológica (Global Footprint Network);
  - jovens sem oportunidade (OIT);
  - desemprego jovem no Butão (Banco Mundial, 2025);
  - efeito de tutores e o dano de a IA dar respostas prontas (Nickow 2020; Bastani 2024);
  - reversões quando o governo muda (Nova Zelândia).

## Os 6 cenários comparados
| Cenário | O que tem |
|---|---|
| Mercado guiado pelo PIB | só crescimento econômico |
| Tipo Butão | Felicidade Interna Bruta, triagem, floresta na Constituição; sem agente de IA e sem trabalho para os jovens |
| Tipo Nova Zelândia | orçamento de bem-estar, que pode ser desfeito nas eleições |
| **Estado Sintrópico completo** | as 12 peças |
| Estado Sintrópico **sem a Carta e sem o auditor** | agente de IA imposto, com vigilância e respostas prontas |
| **Só tecnologia** | agente de IA vendido no mercado, sem governança |

## Resultados em 2076 (mediana de 1.000 futuros)

| Cenário | Índice Sintrópico | Grupo mais pobre | Pessoas abaixo do piso | Pegada (planetas) | Jovens com oportunidade | Confiança | Controle da própria vida | Colapso | Dentro da rosquinha |
|---|---|---|---|---|---|---|---|---|---|
| Mercado (PIB) | 0,75 | 0,48 | 18% | 5,0 | 35% | 0,53 | 0,75 | 52% | 0% |
| Tipo Butão | 0,82 | 0,66 | 2% | 1,06 | 35% | 0,56 | 0,81 | 40% | 37% |
| Tipo Nova Zelândia | 0,81 | 0,68 | 0% | 3,2 | 49% | 0,58 | 0,82 | 46% | 0% |
| **Estado Sintrópico** | **0,93** | **0,89** | **0%** | **0,99** | **72%** | **0,87** | **0,97** | **9%** | **52%** |
| Sem a Carta e o auditor | 0,83 | 0,76 | 1% | 0,99 | 73% | 0,63 | **0,61** | 9% | 35% |
| Só tecnologia | 0,71 | 0,46 | 20% | 3,8 | 36% | 0,51 | **0,59** | 49% | 0% |

*Ponto de partida: Índice 0,72; grupo mais pobre 0,45; 20% abaixo do piso; pegada 1,7; 80% dos jovens com oportunidade.*

### O que isso quer dizer

1. **Nas pessoas, o projeto vai muito longe.** O Estado Sintrópico ganhou do mercado, do Butão e da Nova Zelândia
   em **100% dos futuros**, tanto no Índice quanto no grupo mais pobre. Ninguém fica abaixo do piso, e o grupo mais pobre quase dobra (de 0,45 para 0,89).
2. **No planeta, é o ponto mais difícil.** O projeto chega ao teto ecológico (cerca de 1 planeta), mas só fica **dentro
   da rosquinha em cerca de metade dos futuros (52%)**. Quando consegue, isso acontece por volta de **2062**.
3. **As lições reais aparecem nas contas:**
   - O tipo **Butão** protege bem a natureza, mas deixa só **35% dos jovens com oportunidade**, e eles emigram, como no Butão de hoje.
   - O tipo **Nova Zelândia** sofre em média **4,8 reversões** com as trocas de governo, porque as regras não estão protegidas.
4. **Tecnologia sozinha piora as coisas.** O "agente de IA no mercado, sem governança" ficou **abaixo do próprio mercado**
   e com a menor liberdade de todas (0,59): mais vigilância, mais dependência, e só os mais ricos usam.
5. **A Carta de Direitos é decisiva.** Sem ela e sem o auditor, o controle das pessoas sobre a própria vida cai de
   0,97 para **0,61**, pior que no mercado. A confiança cai de 0,87 para 0,63.

## Quanto vale cada peça (tirando uma de cada vez)

| Peça retirada | O que se perde nas pessoas | O que se perde no planeta e na segurança |
|---|---|---|
| **Carta de Direitos** | a maior perda no Índice (−0,064) e na liberdade (−0,13) | — |
| **Constituição de Diretrizes** | −0,038 no Índice, −0,072 no grupo mais pobre | pegada +0,39; dentro da rosquinha cai de 52% para **11%** |
| **Triagem em 6 perguntas** (regra de Daly) | pequena | pegada +0,96; dentro da rosquinha cai para **1,5%**; colapso +17 pontos |
| **Auditor independente** | −0,13 na liberdade | +0,5 ano sob captura |
| **Orçamento por capacidades** | −0,075 no grupo mais pobre | — |
| **Trabalho com sentido** | −0,025 no Índice, −0,06 na liberdade | — |
| **Bens comuns e economia regenerativa** | pequena | dentro da rosquinha cai para **28%** |
| **Conselho eleito sem recondução e desenho híbrido** | — | **+4,9 anos sob captura**; colapso +7 pontos |
| **Acordos diplomáticos globais** | pequena | colapso **+16 pontos** |
| **Agente L0** | +0,018 no Índice, +0,031 no grupo mais pobre | — |

**Lição honesta:** o agente de IA sozinho é uma peça **útil, mas pequena**. O que faz o projeto funcionar é a
**governança**:
- a Carta, a Constituição e o auditor protegem as pessoas;
- a triagem e os bens comuns protegem o planeta;
- o conselho e a diplomacia protegem contra a captura e o colapso.

O agente de IA só ajuda **dentro** dessas regras.

## Sozinho ou com o mundo?
| Parte do mundo que segue o mesmo caminho | Pegada do mundo | Risco de colapso |
|---|---|---|
| ninguém (o país sozinho) | 1,38 | 10% |
| 25% | 1,28 | 7% |
| 50% | 1,19 | 4% |
| 75% | 1,09 | 2% |
| o mundo todo | 1,00 | 2% |

Um país sozinho já melhora muito a vida do seu povo, mas o planeta é um só: **o risco cai pela metade quando metade do mundo adere**.

## Teste de estresse (tudo pessimista ao mesmo tempo)
No teste, tudo foi colocado no lado pessimista:
- agente de IA que ajuda pouco e cria dependência;
- mais automação, poluição que cai pouco, mais captura e mais reversões;
- menos dinheiro para as pessoas.

| Cenário | Índice | Grupo mais pobre | Pegada | Colapso |
|---|---|---|---|---|
| Mercado | 0,67 | 0,42 | 6,8 | 59% |
| Tipo Butão | 0,74 | 0,55 | 1,4 | 38% |
| Tipo Nova Zelândia | 0,72 | 0,55 | 4,3 | 51% |
| **Estado Sintrópico** | **0,86** | **0,77** | **1,3** | **16%** |

Mesmo no pior caso, o projeto continua sendo o melhor para as pessoas e o mais seguro. **Mas nenhum cenário consegue entrar na rosquinha**:
com a poluição caindo devagar, o teto ecológico não é alcançado.

## O que mais decide o resultado
- **Para as pessoas:** quanto se **investe** em capacidades (correlação 0,89). Depois vêm o dano climático (−0,26) e a eficácia do agente de IA (0,19).
- **Para o planeta:** a **velocidade com que a poluição cai** por ano (−0,94). Depois vem a economia regenerativa (−0,27).

Em resumo, o projeto depende de duas decisões humanas: **investir nas pessoas** e **acelerar a transição ecológica**.

## Limites (o que este modelo não prova)
- É um modelo simplificado, escrito por nós. As peças foram programadas com efeitos que **supomos** positivos; o tamanho de cada efeito é uma premissa com faixa de incerteza.
- Por isso, o "100% dos futuros" diz que o projeto vence **dentro deste modelo**, não no mundo real.
- O que só a vida real responde:
  - se o agente de IA ajuda tanto quanto supomos;
  - se as pessoas aceitam o projeto;
  - quanto custa;
  - se a política deixa.
- Por isso, o próximo passo certo é a **Fase 0**: um piloto do Índice Sintrópico pessoal nos seus apps, com dados reais.
- Falta revisão independente. O modelo pode ir para a Rodada 003, para outras IAs tentarem derrubá-lo.

## Em uma frase
Nas simulações, **o Estado Sintrópico alcança praticamente todas as pessoas**: ninguém abaixo do piso, o grupo mais
pobre quase dobra e a liberdade fica alta. Mas ele **só cabe no planeta em cerca de metade dos futuros**, e isso depende
da regra de crescer em conhecimento e não em matéria, das regras na Constituição e da adesão do resto do mundo.
