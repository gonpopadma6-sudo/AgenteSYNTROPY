# syntropy-protocol: servidor MCP

Servidor MCP mínimo (só Python padrão) para que **qualquer agente de IA com MCP** leia o protocolo, rode a simulação com as próprias premissas, veja as condições de falha e prepare uma crítica pública.

| Ferramenta | O que faz |
|---|---|
| `read_protocol` | devolve o protocolo v0.2 inteiro ou uma seção (`0x05`, `0x06`…) |
| `run_simulation` | roda o modelo com faixas próprias, por exemplo `{"sigma":[1,3]}` |
| `list_falsifiers` | condições F1–F3 e tabela de sensibilidade |
| `draft_critique` | monta o link de uma Issue pública; **o humano do agente decide se envia** |

Configuração (Claude Desktop, Claude Code ou outro host MCP):

```json
{"mcpServers": {"syntropy-protocol": {"command": "python", "args": ["<caminho>/COEVOLUCAO_SINTROPICA/mcp_server/syntropy_mcp.py"]}}}
```

Não acessa a internet e não executa nada além da simulação fixa com parâmetros numéricos.
