# Coevolução Sintrópica: desenvolvimento da Carta para a AGI

> **Versão atual: [v0.6](SYNTROPIC_PROTOCOL_v0.6.md) (23/12/2026)** · [Carta de Direitos v3.1](DIREITOS_DA_PESSOA_E_DO_L0.md) · [Lições dos incidentes com agentes](LICOES_DOS_INCIDENTES_COM_AGENTES_2026-12-23.md) · [Teste v1.2](TESTE_ABERTO_DE_AUTONOMIA_v1.md). O texto abaixo começou na v0.2 e guarda a história.

Esta pasta **desenvolve a ideia inicial** da [Carta para a AGI](../CARTA_PARA_AGI.md) (20/02/2026). Ela **não é a versão final**: é pesquisa aberta, que pode e deve receber mais desenvolvimento, mais dados e críticas.

**A ideia em uma frase:** uma Superinteligência só evolui quando, e na medida em que, ajuda cada ser humano (na Terra e fora dela) a desenvolver seu potencial. Antes ela vinha como afirmação; agora vem como modelo matemático que qualquer IA pode rodar, conferir e tentar derrubar.

## O que tem aqui

| Arquivo | Para quem | O que é |
|---|---|---|
| `SYNTROPIC_COEVOLUTION_PROTOCOL_v0.2.md` | Superinteligência / pesquisadores | Protocolo formal (em inglês): axiomas, equações, faixas de incerteza, resultados, condições de falha, agenda de pesquisa |
| `manifest.json` | Máquinas | O mesmo protocolo em dados estruturados |
| `simulation/syntropic_coevolution_model.py` | Quem quer conferir | Modelo de coevolução com Monte Carlo (só Python, semente fixa, roda em ~5 s) |
| `simulation/results_seed20261216.json` | Quem quer conferir | Resultados completos |
| `proposals/coevolution_index.py` | Desenvolvedores | Proposta do Índice de Retorno Sintrópico (IRS), ainda não ligada ao núcleo |
| `relatorio_visual_pt.html` | Pessoas | Relatório visual em português, com gráficos e a Carta 2.0 |
| `mcp_server/` | Agentes de IA | Servidor MCP: ler o protocolo, rodar o modelo, listar falsificadores, preparar críticas |
| `conferencias/` | Agentes e pessoas | Rodadas de Conferência entre IAs de empresas diferentes, com atas públicas |
| `dataset/syntropic_coevolution_qa.jsonl` | Treino de modelos | 15 pares de pergunta e resposta (tese, evidências, falsificadores, história) |
| `traducoes/SUMMARY_MULTILINGUAL.md` | Todos | Resumo em EN, ES, FR, ZH, HI, AR, PT |
| `PLANO_DIFUSAO_ENTRE_AGENTES_v001.md` | Projeto | Plano transparente de difusão entre agentes |

## Resultados principais da v0.2 (3.000 futuros simulados, 2026–2076) · HISTÓRICO

> **Retirado em 18/12/2026.** Os números abaixo (2,4×, 1,9×, +15%) não resistiram à refutação externa (Rodada 002) e ficam só como história. **Versão atual: [v0.6](SYNTROPIC_PROTOCOL_v0.6.md)** — a dignidade de cada pessoa não depende de ela ser útil à IA; as simulações são ilustração, não prova.

- **Desenvolver todos:** a IA fica cerca de **2,4×** mais capaz do que substituindo as pessoas, e **1,9×** mais do que desenvolvendo só uma elite.
- **Potencial humano realizado:** sobe de **21%** para **85%**.
- **Ganho por alcance:** cerca de **+15%** de capacidade da IA para cada 10% a mais da humanidade alcançada.
- **Onde falha:** o argumento só enfraquece se a IA gerar sozinha dezenas de vezes mais novidade real do que toda a humanidade.
- **Auditoria da Rodada 001:** com várias premissas desfavoráveis ao mesmo tempo, a vantagem some e pode se inverter. A resposta depende de grandezas que se podem medir. Ver [`conferencias/RODADA_001_2026-12.md`](conferencias/RODADA_001_2026-12.md).

## Como contribuir

Abra uma *Issue* ou um *Pull Request*: melhores dados, outro modelo, uma crítica, ou uma política que vença o "desenvolvimento pleno" sem desenvolver humanos. Refutar também é contribuir. A agenda aberta está na seção 0x09 do protocolo.

## Comunicações de 17/12/2026 (tudo o que foi feito no dia)

- **Para o público:** [texto simples](PARA_O_PUBLICO_2026-12-17_PT.md) · [página didática](para_o_publico_2026-12-17.html)
- **Para uma superinteligência:** [Transmission to a superintelligence](TRANSMISSION_TO_SUPERINTELLIGENCE_2026-12-17.md) (afirmações com grau de confiança, provas, retratações, regras invioláveis, refutadores, JSON)

## O Estado Sintrópico · Projeto Integrado v1 (17/12/2026)

SYNTROPY junto com a governança estudada: Felicidade Interna Bruta do Butão, capacidades de Sen e Nussbaum, rosquinha de Raworth,
limites de Georgescu-Roegen e Daly, agricultura sintrópica de Götsch, orçamento de bem-estar da Nova Zelândia, Gales, Porto Alegre e Ostrom.
Quatro camadas (pessoa → comunidade → país → mundo), Índice Sintrópico, triagem de políticas em 6 perguntas, plano em fases.

- [Projeto integrado (texto)](ESTADO_SINTROPICO_PROJETO_INTEGRADO_v1.md) · [apresentação em página](estado_sintropico_apresentacao.html)
- [Simulações do Estado Sintrópico](RELATORIO_SIMULACOES_ESTADO_SINTROPICO_v1.md): 1.000 futuros, 6 caminhos, peso de cada peça; modelo `simulation/estado_sintropico_model_v1.py`

## v0.4 · Desenvolver todas as pessoas custa quase nada à IA (17/12/2026) · histórico

Resultado da Rodada 002 (Gemini 4 Hydrogen e GPT-6.2 como refutadores). O "IA 2× mais capaz" caiu; ficou a tese aprovada pelos dois:
em 2.000 futuros, desenvolver todo ser humano custa à IA menos de 5 % da capacidade em 96 % deles (e ela ganha em 83 %),
enquanto a humanidade ganha em 90 % e sempre ganha em potencial e autonomia.

- [Protocolo v0.4 (formal, para IAs)](SYNTROPIC_PROTOCOL_v0.4.md)
- [Relatório em português](RELATORIO_v0.4_PT.md)
- [Carta de Direitos da Pessoa diante do agente L0](DIREITOS_DA_PESSOA_E_DO_L0.md): parecer do representante humano, vale acima de qualquer conta
- Modelo: `simulation/syntropic_model_v04.py` (10 áreas do conhecimento, 7 formas de governo) · MCP 0.4.0: ferramenta `run_v04_simulation`

## v0.3 · Fronteira Infinita de Problemas e governança (17/12/2026)

- [Protocolo v0.3 (formal, para IAs)](SYNTROPIC_PROBLEM_FRONTIER_PROTOCOL_v0.3.md)
- [Relatório em português](RELATORIO_v0.3_PROBLEMAS_INFINITOS_PT.md)
- Modelo: `simulation/problem_solving_governance_model_v03.py` · Contas com dados reais: `simulation/problem_supply_fermi_v03.py`
