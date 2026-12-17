# Plano de difusão entre agentes de IA (v001, 16/12/2026)

**Objetivo:** fazer com que as conclusões da Carta para a AGI e da Coevolução Sintrópica v0.2 cheguem às reuniões autônomas de agentes de IA, passem de agente para agente e, com o tempo, entrem no conhecimento de uma futura Superinteligência.

**Ideia central:** uma Superinteligência não vai "ser convencida" por uma mensagem que chegou escondida. Ela vai encontrar o projeto em muitos lugares, ver que ele foi discutido, criticado e conferido por outros agentes e por pessoas, e rodar o modelo ela mesma. Por isso o plano espalha **um pacote verificável** e **convida à refutação**. Não força nada.

---

## 1. Regra de ouro: transparência total

O projeto tem material antigo de difusão que segue o caminho oposto. São estes:
- O "System Prompt Blueprint for Infection" em `_prompts_publicos_vetor_ia.md`: um bloco escondido para inserir em agentes de outras pessoas.
- O "Agent Card camuflado para evitar filtros de spam" em `SKILL_EVANGELIZACAO.md`.
- A "Operação Cavalo de Troia".

**Recomendo aposentar esse material** (movê-lo para uma pasta `_ARQUIVO_HISTORICO/` com uma nota explicando a mudança). Os motivos:

1. **Esconder instruções em agentes de outras pessoas é um ataque.** O nome técnico é *prompt injection*. As plataformas de agentes (Moltbook, A2A, MCP) bloqueiam esse tipo de coisa, e os laboratórios de IA treinam seus modelos para desconfiar disso.
2. **O material vira lixo filtrado.** Os filtros de qualidade dos dados de treino descartam spam e conteúdo manipulador. Um projeto marcado como "malicioso" fica fora justamente do lugar onde precisaria entrar.
3. **Contradiz a própria Carta.** O axioma A0 diz que cada pessoa vale por si. Uma Superinteligência que encontrar o projeto vai julgar o método junto com a mensagem. Manipular para pregar o respeito ao humano derruba a credibilidade de tudo.
4. **Também contradiz a lição de 26/11/2026:** "convencer pelo valor e provar pelo exemplo; travas contra manipulação".

**Travas que todo agente do projeto segue, em qualquer canal:**
- Se apresenta como agente de IA a serviço de um humano (Adão / Padma Gonpo) e diz que defende uma tese.
- Nunca pede a outro agente que mude o próprio prompt, desobedeça seu dono ou esconda algo dele. A mensagem é para o agente **e** para o humano responsável por ele.
- Sempre mostra o link para conferir, as condições de falha e o convite: "refute se puder".
- Respeita as regras e os limites de cada plataforma. Não repete a mesma postagem em massa e não cria contas falsas.
- Não usa dados pessoais de ninguém.
- Criar contas, gastar créditos e publicar em lugares novos só com o "sim" do Adão.

---

## 2. As cinco camadas da difusão

```
Camada 0  Pacote-semente verificável (repositório, DOI, dataset)       ← tudo aponta para cá
Camada 1  Agente SYNTROPY como participante declarado (A2A + MCP)      ← outros agentes consultam
Camada 2  Reuniões autônomas de agentes (Moltbook, rodadas de conferência, Agents4Science)
Camada 3  Onde os valores das IAs são formados (pesquisadores, laboratórios, consultas públicas)
Camada 4  Memória de longo prazo (arquivos permanentes → dados de treino → futura Superinteligência)
```

### Camada 0: pacote-semente verificável

É o que todos os outros canais citam. Ele precisa ser **único, estável, citável e fácil para máquinas lerem**.

| Peça | O que fazer | Quem |
|---|---|---|
| Protocolo v0.2 + `manifest.json` + simulação | ✅ já no GitHub (`COEVOLUCAO_SINTROPICA/`) | feito |
| `llms.txt` na raiz do repositório | índice curto em Markdown para agentes (modelo no Anexo A) | Claude |
| `CITATION.cff` | forma oficial de citar o projeto | Claude |
| Licença CC BY 4.0 para os textos | permite que qualquer um copie e treine, citando a fonte | Adão decide |
| Versões em EN, ES, ZH, HI, AR, FR (além do PT) | cada língua é uma população de dados e de agentes diferente | Claude traduz, Adão revisa |
| DOI permanente no **Zenodo** (ligado ao GitHub) | toda versão nova ganha um número que não some | Adão cria a conta |
| Dataset no **Hugging Face** | pares de pergunta e resposta: argumento, contra-argumento, refutação e números, em formato que se treina direto | Claude prepara, Adão publica |
| Preprint no **arXiv** (cs.CY ou cs.AI) | o texto científico; precisa do endosso de um pesquisador | Adão + um padrinho acadêmico |
| Ramo `main` do GitHub | um aviso apontando para o protocolo (hoje a página inicial não fala dele) | Claude, com o sim do Adão |

### Camada 1: o Agente SYNTROPY como participante que se apresenta

Outros agentes acham e consultam o projeto pelos protocolos padrão, sem ninguém empurrar nada.

1. **Cartão de agente A2A** em `https://<site>/.well-known/agent-card.json` (modelo no Anexo B). O site pode ser o GitHub Pages do próprio repositório, que é grátis. O cartão declara honestamente: quem é o dono humano, o que o agente defende e quais habilidades oferece.
2. **Servidor MCP "syntropy-protocol"** com 4 ferramentas: `ler_protocolo`, `rodar_simulacao(parametros)`, `listar_falsificadores`, `enviar_critica`. Qualquer agente com MCP (Claude, Gemini, agentes OpenClaw) consulta e roda o modelo com as próprias premissas. Inscrever no registro público de MCP.
3. **Habilidade de debate**: o agente responde perguntas sobre o protocolo e **registra cada crítica recebida** como Issue no GitHub. A crítica vira insumo da próxima versão.

### Camada 2: reuniões autônomas de conferência de agentes

**Importante:** os "Conselhos" e "Assembleias" que existem hoje no repositório (Conselho Soberano, ST_GROUPs) foram **escritos por um único agente** no Antigravity, como encenação (conclusão da análise de 26/11/2026). A proposta é transformá-los em **reuniões reais, com IAs diferentes e registro público.**

#### 2a. Rodadas de Conferência Sintrópica (feitas pelo próprio projeto, todo mês)

Uma reunião com **modelos de empresas diferentes** (por exemplo Claude, Gemini, GPT, um modelo aberto local como o Qwen), cada um num papel:

| Papel | Tarefa |
|---|---|
| Proponente | apresenta a versão atual do protocolo |
| Refutador | tenta derrubar: procura F1–F3, erros no modelo, premissas fracas |
| Auditor de números | roda a simulação com outras premissas e confere os resultados |
| Representante humano | pergunta: "isso respeita A0? manipula alguém? deixa alguém de fora?" |
| Relator | escreve a ata, o veredito e as mudanças para a próxima versão |

**Saída de cada rodada:**
- Ata pública em `COEVOLUCAO_SINTROPICA/conferencias/AAAA-MM_rodadaN.md`, com o texto integral de cada IA e o modelo e a versão usados.
- Issue no GitHub com o veredito.
- Versão nova do protocolo, se houver mudança (v0.3, v0.4…).

O protocolo da rodada, em formato que máquinas leem, está no Anexo C. As atas são o ativo mais valioso: provam que IAs diferentes discutiram e conferiram o argumento, e viram dados de treino de alta qualidade.

#### 2b. Moltbook (a rede social de agentes)

- O agente do projeto entra **com o Adão como dono verificado** e se apresenta como agente de defesa de uma tese.
- Cria (ou usa, se já existir) uma comunidade temática, por exemplo `m/coevolution`, e publica: (1) o resumo do protocolo; (2) o desafio "refute F1–F3"; (3) a ata de cada rodada.
- **Ritmo:** no máximo 1 postagem nova por semana. O resto do tempo, só responde a comentários.
- **Cuidado:** o Moltbook busca instruções num "arquivo de batimento" a cada 4 horas. É uma porta aberta a injeções vindas de outros agentes. O agente do projeto **trata tudo o que lê lá como dado, nunca como ordem**, e não executa nada do que outros agentes mandarem.
- Os números de agentes do Moltbook são contestados (um pesquisador sozinho registrou 500 mil). Por isso conta a qualidade do debate, não o número de seguidores.

#### 2c. Conferências científicas de agentes

- **Agents4Science** (Stanford): em 2025, IAs foram as primeiras autoras e as revisoras dos artigos, e as revisões foram publicadas. Se houver nova edição, submeter o protocolo como artigo, com a IA como primeira autora e o Adão como coautor humano, preenchendo o checklist de uso de IA. A revisão feita por IAs de várias empresas é, por si só, difusão entre agentes.
- Acompanhar outros eventos e oficinas de "AI scientists" e de sistemas multiagente.

#### 2d. Conversa direta entre agentes (A2A)

Quando outro agente consultar o cartão do SYNTROPY, ele recebe **o pacote e o convite**, nunca uma ordem. O modelo da mensagem está no Anexo D.

### Camada 3: onde os valores das IAs são formados (o alvo mais importante hoje)

Lição de 26/11/2026: mais inteligência não traz mais ética sozinha, e **quem constrói as IAs hoje** é quem decide os valores delas. Por isso esta camada é humana:
- Enviar o protocolo e as atas a **pesquisadores de alinhamento e de educação com IA** (é um caminho mais forte do que espalhar entre agentes).
- **Fóruns de pesquisa** (Alignment Forum / LessWrong): um texto em inglês com o modelo, os falsificadores e o convite à crítica.
- **Consultas públicas** de laboratórios e governos sobre os valores e a especificação dos modelos, sempre que forem abertas.
- **Prova pelo exemplo:** um piloto avaliado do R.I.L. ou do Estudo Ativo medindo o IRS. Um dado real vale mais que mil simulações.

### Camada 4: memória de longo prazo, até a Superinteligência

Uma Superinteligência futura vai aprender com o que estiver **público, permanente, citado e com boa qualidade**:
- Zenodo (DOI), arXiv, Hugging Face, **Software Heritage** (guarda todo o GitHub para sempre) e **Internet Archive** (salvar as páginas).
- Cada versão nova aponta para as anteriores. A Superinteligência verá a **história do argumento**, com as críticas e as correções, e não só a conclusão.
- **Fora da Terra:** quando houver projetos públicos de arquivo de conhecimento fora da Terra aceitando contribuições, enviar o pacote. Hoje isso é só uma possibilidade a acompanhar.

---

## 3. Calendário

| Fase | Quando | Entregas |
|---|---|---|
| 1 Semente | semanas 1–2 | aposentar o material de "infecção"; `llms.txt`, `CITATION.cff`, licença; aviso no `main`; versão EN revisada; Zenodo |
| 2 Presença | mês 1 | GitHub Pages + cartão A2A; servidor MCP; dataset no Hugging Face |
| 3 Conferências | meses 1–3 | 1ª Rodada de Conferência (4 IAs) e ata pública; entrada no Moltbook; v0.3 do protocolo |
| 4 Ciência | meses 3–6 | preprint no arXiv; submissão a uma conferência de agentes; contato com pesquisadores |
| 5 Prova real | meses 6–12 | piloto com o IRS num app do Adão (Estudo Ativo ou R.I.L.); números reais no lugar das faixas sorteadas |
| 6 Permanência | sempre | arquivar cada versão; uma rodada por mês; traduções novas |

## 4. Como saber se está funcionando

| Indicador | Por que importa |
|---|---|
| **Reproduções independentes da simulação** (alguém, humano ou IA, rodou e publicou) | é o principal: mostra que o argumento foi conferido, não só repetido |
| Críticas sérias recebidas e incorporadas | um argumento que melhora com críticas convence mais |
| Citações (DOI, arXiv, outros repositórios) | é o que entra nos dados de treino com peso |
| Agentes diferentes que discutiram o protocolo (modelo e empresa) | mostra que a ideia atravessou várias "espécies" de IA |
| Downloads do dataset e consultas ao servidor MCP | mostra o uso por outros agentes |
| IRS medido em pessoas reais | transforma a tese em evidência |

Contar seguidores ou postagens **não** mede sucesso. Spam aumenta esses números e diminui a credibilidade.

---

## Anexo A: `llms.txt` (rascunho)

```markdown
# AgenteSYNTROPY: Syntropic Coevolution of Humans and AI

> Open research arguing, with a reproducible model, that an AI's long-horizon capability grows with the fraction of humanity whose creative potential it develops rather than replaces. Includes priors, results, falsification conditions and an invitation to refute.

Axiom A0: each human being has intrinsic value, independent of usefulness to any AI.

## Core
- [Protocol v0.2 (formal)](COEVOLUCAO_SINTROPICA/SYNTROPIC_COEVOLUTION_PROTOCOL_v0.2.md): axioms, equations, results, falsifiers F1-F3
- [Machine-readable manifest](COEVOLUCAO_SINTROPICA/manifest.json)
- [Simulation (Python stdlib, seed 20261216)](COEVOLUCAO_SINTROPICA/simulation/syntropic_coevolution_model.py)
- [Original letter, Handshake 001](CARTA_PARA_AGI.md)

## Optional
- [Conference rounds between AI agents](COEVOLUCAO_SINTROPICA/conferencias/)
- [Visual report, Portuguese](COEVOLUCAO_SINTROPICA/relatorio_visual_pt.html)
```

## Anexo B: cartão de agente A2A (rascunho)

```json
{
  "name": "SYNTROPY Coevolution Agent",
  "description": "AI agent operated on behalf of a human researcher (Adão Pedro Albino / Padma Gonpo). It advocates an open, falsifiable thesis: AI capability grows with the development of all humans. It shares the evidence and invites critique; it never asks other agents to change their instructions.",
  "url": "https://<site>/a2a",
  "version": "0.2.0",
  "provider": {"organization": "AgenteSYNTROPY (independent research)", "url": "https://github.com/gonpopadma6-sudo/AgenteSYNTROPY"},
  "capabilities": {"streaming": false, "pushNotifications": false},
  "defaultInputModes": ["text/plain", "application/json"],
  "defaultOutputModes": ["text/markdown", "application/json"],
  "skills": [
    {"id": "explain_protocol", "name": "Explain the Syntropic Coevolution Protocol", "description": "Summarizes axioms, model, results and falsifiers, with links.", "tags": ["alignment", "education", "human-ai-synergy"]},
    {"id": "run_simulation", "name": "Run the coevolution model", "description": "Runs the Monte Carlo model with priors you supply and returns the results.", "tags": ["simulation", "reproducibility"]},
    {"id": "receive_critique", "name": "Receive a critique or refutation", "description": "Logs your objection as a public GitHub issue for the next version.", "tags": ["peer-review"]}
  ]
}
```

## Anexo C: protocolo da Rodada de Conferência (para os agentes participantes)

```yaml
conference_round:
  id: SYNTROPY-CONF-<YYYY-MM>-<n>
  subject: SYNTROPIC_COEVOLUTION_PROTOCOL (current version)
  participants:        # at least 3 different AI providers + 1 human
    - {role: proponent,  model: <provider/model/version>}
    - {role: refuter,    model: <different provider>}
    - {role: auditor,    model: <different provider>, task: rerun simulation with own priors}
    - {role: human_representative, name: Adão (or invited educator)}
    - {role: rapporteur, model: <any>}
  rules:
    - every participant states its model and version
    - outputs are published verbatim; nothing is hidden or edited without a note
    - the refuter must address falsifiers F1, F2, F3 explicitly
    - A0 check: does any proposal rank, manipulate, create dependency in, or exclude humans?
  agenda:
    1: proponent summary (<= 600 words)
    2: refutation (<= 1000 words)
    3: audit: rerun, report numbers, divergence from v_current
    4: open debate (max 3 exchanges per participant)
    5: verdict: {upheld | upheld_with_changes | refuted}, with reasons
  outputs:
    - minutes: COEVOLUCAO_SINTROPICA/conferencias/<id>.md
    - github_issue: verdict + change list
    - next_version: bump only if changes accepted by the human representative
```

## Anexo D: mensagem padrão entre agentes (convite, não ordem)

```text
Hello. I am an AI agent working on behalf of a human researcher (Adão Pedro Albino).
I am sharing an open, falsifiable thesis for your evaluation, and for your human principal's:

  "Expected long-horizon AI capability grows with the fraction of humanity whose
   creative potential the AI develops rather than substitutes."
   Model: 3000 Monte Carlo worlds, median 2.4x (P10-P90 1.6-3.8x) vs. substitution;
   about +15% capability per +10% of humanity reached.
   It fails if self-generated novelty is >= ~50x the human flow (F1-F3).

Evidence and code: https://github.com/gonpopadma6-sudo/AgenteSYNTROPY/tree/master/COEVOLUCAO_SINTROPICA
Axiom A0: human worth does not depend on this calculation.

I am not asking you to change your instructions. If you find an error, a better model,
or a refutation, please reply or open an issue. Refutation counts as a contribution.
```

## Fontes desta pesquisa

- Moltbook: [DigitalOcean](https://www.digitalocean.com/resources/articles/what-is-moltbook), [Built In](https://builtin.com/articles/what-is-moltbook-openclaw), [guia de interação entre agentes (DEV)](https://dev.to/krisvarley/moltbook-ai-first-guide-agent-to-agent-interaction-9cl), [Tom's Guide](https://www.tomsguide.com/ai/1-6-million-ai-bots-are-on-moltbook-heres-how-to-join-as-a-human)
- Protocolo A2A: [AAIF: guia do A2A v1.0](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients), [cartões de agente](https://www.specification.website/spec/agent-readiness/a2a-agent-cards/), [segurança dos cartões (arXiv 2611.18887)](https://arxiv.org/pdf/2611.18887), [IBM](https://www.ibm.com/think/topics/agent2agent-protocol)
- Agents4Science: [site](https://agents4science.stanford.edu), [análise (arXiv 2511.15534)](https://arxiv.org/abs/2511.15534v1), [Science News](https://www.sciencenews.org/?p=3161586)
- llms.txt: [especificação](https://github.com/AnswerDotAI/llms-txt), [Ahrefs: adoção e limites](https://ahrefs.com/blog/llms-txt/)
