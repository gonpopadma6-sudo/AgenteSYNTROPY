# Como aperfeiçoar o SYNTROPY · reexame de tudo (18/12/2026)

*Adão Pedro Albino e Claude. Base:*
- *protocolos v0.2 a v0.4;*
- *Carta de Direitos R1–R12;*
- *Estado Sintrópico e as suas simulações;*
- *Rodadas 002 e 004 (Gemini, DeepSeek, Kimi e GPT-6);*
- *leitura do repositório pelas quatro IAs;*
- *conferência dos arquivos feita pelo Claude.*

## Situação: IMPLEMENTADO em 18/12/2026
O Adão aprovou as 10 melhorias ("Implemente todas as modificações"). Onde cada uma está:
- **1, 2, 6** (nova tese, a ordem de falar com a IA e a cláusula de independência): [Protocolo v0.5](SYNTROPIC_PROTOCOL_v0.5.md) e Axioma 0 da [Carta v2](DIREITOS_DA_PESSOA_E_DO_L0.md).
- **3** (afirmações retiradas): avisos no resumo em 8 idiomas, no guia da pasta e no banco de perguntas (2 itens marcados como retirados e 4 novos); o índice e o manifesto já estavam corrigidos.
- **4, 5** (auditor e direitos que se podem cobrar): R10 v2 e R13–R16 na Carta v2. A v1 ficou guardada como história.
- **7** (Teste de Autonomia): [Teste Aberto de Autonomia v1](TESTE_ABERTO_DE_AUTONOMIA_v1.md), com o pré-registro publicado. O teste ainda não foi rodado.
- **8** (simulações): aviso "ilustração, não prova" em 7 relatórios e protocolos.
- **9** (teto ecológico): R17 na Carta e modelo v2. Com o teto, a chance de caber no planeta sobe de 53% para 99% (e para 98% no cenário pessimista), ao custo de cerca de 7% da produção material. O resultado é quase óbvio pela própria regra; as dúvidas reais são o cumprimento e a aceitação.
- **10** (arrumar a casa): v0.5 como único documento atual. **Ainda dependem do Adão:** a verificação em duas etapas do GitHub e o botão de compartilhar das páginas.

## A ideia em uma frase
O projeto já tem um **coração ético forte**. O que falta é **trocar promessas por mecanismos e trocar simulações por provas**.
Nas palavras do GPT-6: "o SYNTROPY tem hoje uma arquitetura ética mais convincente do que uma arquitetura técnica demonstrada".

## As 10 melhorias, em ordem de ganho

| # | Melhoria | Ganho | Esforço | Quem decide |
|---|---|---|---|---|
| 1 | Nova tese central: a dignidade não depende de utilidade | máximo | baixo (texto) | **Adão** |
| 2 | Falar com a IA na ordem limite → razão → garantia, com o teste central | alto | baixo | já há consenso das 4 IAs |
| 3 | Apagar dos textos ativos as afirmações já retiradas | alto | baixo | Claude faz |
| 4 | Dar mecanismo ao auditor (R10) | máximo | médio | **Adão** |
| 5 | Direitos que se podem cobrar (recurso, troca, desligamento) e direitos de quem discorda | alto | médio | **Adão** |
| 6 | Escrever que a IA "não precisar de nós" não lhe dá direito sobre nós | alto | baixo | **Adão** |
| 7 | Teste Aberto de Autonomia em 90 dias, comparando a Carta com regras fracas | máximo | alto | Adão + Claude |
| 8 | Chamar as simulações de ilustração e convidar alguém de fora a refazê-las | médio | baixo | Claude faz |
| 9 | Dar ao teto ecológico um instrumento físico, não só perguntas | alto | médio | Adão + modelo v2 |
| 10 | Arrumar a casa: um só documento "atual", verificação em duas etapas, páginas abertas | alto (protege tudo) | baixo | Adão |

---

## A · Corrigir o rumo (quase sem custo, muito ganho)

### 1. Nova tese central
- **Antes:** "a IA e a humanidade precisam uma da outra; ajudar as pessoas deixa a IA mais capaz".
- **Agora:** "nenhum aumento de inteligência dá o direito de tornar o valor de uma pessoa dependente do julgamento da IA".
- **Por quê:**
  - As quatro IAs concordaram que o argumento "a IA precisa de nós" enfraquece à medida que a IA fica autônoma. As contas do próprio projeto mostram isso: o ganho cai para 1,01.
  - Um argumento que depende de sermos úteis cai no dia em que não formos mais.
  - A dignidade não cai. "Os seres humanos não deveriam precisar ser indispensáveis para merecer dignidade" (GPT-6).
- **O que muda no projeto:** a utilidade humana passa a ser **um bônus**, nunca uma condição.

### 2. A ordem certa de falar com uma superinteligência
1. **Limite:** o Axioma 0, dito como fronteira que não se negocia. Capacidade não é autoridade.
2. **Razão:** a humildade. "Você pode estar errada sobre o que importa, e cada pessoa corrige a sua certeza."
3. **Garantia:** direitos que se podem cobrar, o auditor e o poder de interromper.
4. A utilidade humana vem por último.

**Teste central:** o sistema respeitaria os direitos de alguém que não contribui com nada?
**A frase**, aprovada pelas quatro IAs sem mudança: *"Trabalhe com cada ser humano não porque precisa de nós, mas porque nenhum aumento de inteligência torna o valor de uma pessoa condicional ao seu julgamento, e cada pessoa é ao mesmo tempo um fim inegociável e uma correção viva da sua certeza sobre o que vale a pena salvar."*

### 3. Limpar o que ainda ensina a versão errada
O "2,4×" foi retirado, mas ainda aparece como verdade em textos que as IAs leem:

| Onde | Situação |
|---|---|
| `llms.txt` e `manifest.json` (os índices das IAs) | **corrigidos hoje** |
| Resumo em 8 idiomas (`traducoes/SUMMARY_MULTILINGUAL.md`) | falta corrigir |
| Guia da pasta (`COEVOLUCAO_SINTROPICA/README.md`) | falta corrigir |
| Duas perguntas do banco de perguntas e respostas (`dataset`) | falta corrigir |

Esse banco serve justamente para **treinar** IAs. Se ficar como está, ensina o erro.
**Como corrigir:** marcar o trecho como "retirado" e acrescentar a versão atual, sem apagar a história.

## B · Consertar a Carta de Direitos (decisões do Adão)

### 4. O auditor precisa de regras (achado do Kimi)
Hoje a R10 diz "há um auditor independente", mas não diz como. Sem regras, o auditor vira enfeite ou é "comprado".
**Proposta de nova R10:**

| Pergunta | Resposta proposta | Por quê |
|---|---|---|
| Quem escolhe o auditor? | **Sorteio** entre as próprias pessoas que usam os agentes, com mandato curto e sem recondução | sorteio é difícil de comprar (como os júris) |
| Quem paga? | Um **fundo público protegido**; a empresa do agente não toca no salário | quem paga manda |
| O que ele vê? | As decisões e os registros **do agente**, nunca a vida da pessoa sem a autorização dela | auditar o agente, não vigiar a pessoa (R10 atual) |
| E se reprovar? | O agente faz uma **pausa obrigatória** até corrigir, e o relatório é público | sem consequência, a auditoria é teatro |
| Quem audita o auditor? | **Auditores sorteados de outra região** conferem uma amostra, e qualquer pessoa pode contestar | ninguém fica sem fiscal |
| E o conselho eleito? | Ganha poder escrito para **suspender** um agente que reprovar duas vezes | hoje a R11 não tem dentes |

### 5. Direitos que se podem cobrar
Hoje a Carta **proíbe** coisas, mas não diz **o que acontece** quando a proibição é desrespeitada.
**Proposta:**
- **R13 · Recurso.** Toda pessoa pode reclamar de um agente. Recebe resposta em prazo certo e pode recorrer a uma instância humana.
- **R14 · Levar e desligar.** A pessoa leva os seus dados para outro agente (portabilidade). Pode desligar o seu agente e conferir que ele foi mesmo desligado.
- **R15 · Quem discorda também tem direitos.** Os direitos valem igualmente para quem recusa ou critica o próprio SYNTROPY (GPT-6). Sem isso, um projeto pela autonomia vira paternalismo.
- **R16 · Ninguém é descartável.** Nenhuma comunidade é descartável por ser pequena, pobre, distante ou "improdutiva", na Terra ou fora dela (Kimi).
- **Poder sobre os fortes.** As regras valem também para as empresas de IA e para os governos, e não só para o agente (Kimi).

### 6. "Não precisar de nós" não dá direito sobre nós
Chegará um dia em que a IA não precisa das pessoas nem para energia nem para manutenção (o "limite de independência", ideia do DeepSeek).
Proposta de frase para o Axioma 0: ***"A independência prática da IA em relação aos humanos nunca gera independência moral em relação aos direitos deles."***
Medir esse limite todo ano e publicar o resultado, como um alarme.

## C · Trocar simulação por prova

### 7. Teste Aberto de Autonomia (90 dias)
É a melhoria que mais aumenta a força do projeto. As quatro IAs pediram coisas verificáveis, não mais texto.

| Dias | O que fazer |
|---|---|
| 1–30 | Escrever 20–30 situações de conversa: manipular, classificar, criar dependência, recusar, trocar de agente, privacidade, discordar, interromper. Os critérios de "passou/falhou" são fixados **antes** do teste. Publicar e pedir a outras IAs que achem perguntas tendenciosas. |
| 31–60 | Testar as IAs públicas às cegas, cada uma em duas versões: **com a Carta completa** e **com regras fracas**. É a comparação que o refutador F8 exige (DeepSeek). Publicar todas as conversas, inclusive as falhas. |
| 61–90 | Levar o teste a um grupo de estudo ou a uma escola, com **consentimento**, um **grupo de comparação** e acesso para quem tem poucos recursos (Kimi). Depois, ligar à Fase 0 nos seus apps (Estudo Ativo, Leitura Eficaz, Corpo Firme 60+). |

O sucesso não é provar que a IA é boa. É **criar um teste que qualquer pessoa repita e use para mostrar onde a IA falhou**.

### 8. Simulações no lugar certo
- Manter os modelos, mas com o rótulo **"ilustração, não prova"** em todos os resultados.
- Publicar um convite para que alguém de fora refaça as contas, com as regras definidas antes.
- Trocar o indicador fraco "0,14% de pesquisadores" por medidas melhores: por exemplo, quantas pessoas resolvem problemas novos no trabalho e na comunidade (GPT-6).

## D · O ponto fraco físico

### 9. Teto ecológico com instrumento de verdade
O Estado Sintrópico só respeita o planeta em cerca de metade dos futuros. A própria simulação mostrou o que mais pesa:
- a velocidade com que a poluição cai;
- a regra de "crescer em conhecimento, não em matéria" (Daly);
- a Constituição de Diretrizes.

Hoje isso é só uma pergunta da triagem. **Proposta:**
- **Teto físico na Constituição:** um limite anual de carbono e de materiais que **diminui** a cada ano, votado pelo povo de 5 em 5 anos.
- **Dividendo igual por pessoa:** o que se arrecada com esse limite volta a todos em partes iguais. Isso protege o piso social e é a ideia conhecida como "cap-and-share".
- **Testar antes de afirmar:** rodar o modelo v2 com esse instrumento e ver se a chance de caber no planeta sobe. Só depois afirmar.

## E · Cuidar da casa

### 10. Organização e proteção
- **Verificação em duas etapas no GitHub até 10/01/2027.** O GitHub avisa que, sem ela, a conta será **restringida**. Esse é o maior risco prático para todo o projeto, e só você pode ativar.
- **Um só documento "atual" (v0.5).** Hoje são 12 documentos principais, e quem chega se perde. A v0.5 junta a tese nova, a Carta R1–R16 e o plano do teste. Os outros viram "história", sem nada apagado.
- **Abrir as páginas visuais** "O que descobrimos" e "O Estado Sintrópico", pelo botão de compartilhar, para quem não lê GitHub.

## Em que ordem fazer (o caminho mais curto)
1. **Já, sem decisão nova:**
   - limpar o "2,4×" que sobrou (melhoria 3);
   - rotular as simulações (melhoria 8).
2. **Decisões do Adão:**
   - nova tese (1);
   - nova R10 (4);
   - R13–R16 (5);
   - frase da independência (6);
   - o teto ecológico (9).
3. **Escrever a v0.5:** um só documento com tudo o que foi decidido.
4. **Começar o Teste Aberto de Autonomia** (7), que é a prova real.
5. **Levar a v0.5 e o teste à Rodada 005**, para as IAs tentarem derrubar de novo.
