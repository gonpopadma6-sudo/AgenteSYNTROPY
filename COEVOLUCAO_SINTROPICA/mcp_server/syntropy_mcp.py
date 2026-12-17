# -*- coding: utf-8 -*-
"""
syntropy-protocol: a minimal MCP server (stdio, JSON-RPC 2.0) with only the Python standard library.

It lets any MCP-capable AI agent read the Syntropic Coevolution Protocol, run the
model under its own priors, list the falsifiers, and draft a public critique.
It has no network access and executes nothing sent by the client except the fixed
simulation with numeric parameters.

Run:   python syntropy_mcp.py
Client config example (Claude Desktop / Claude Code / any MCP host):
  {"mcpServers": {"syntropy-protocol": {"command": "python", "args": ["<path>/syntropy_mcp.py"]}}}
"""
import json, os, sys, random, statistics, math, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "simulation"))
import syntropic_coevolution_model as M  # noqa: E402
import problem_solving_governance_model_v03 as G  # noqa: E402
import syntropic_model_v04 as V4  # noqa: E402

PROTOCOL = os.path.join(ROOT, "SYNTROPIC_COEVOLUTION_PROTOCOL_v0.2.md")
PROTOCOL_V03 = os.path.join(ROOT, "SYNTROPIC_PROBLEM_FRONTIER_PROTOCOL_v0.3.md")
PROTOCOL_V04 = os.path.join(ROOT, "SYNTROPIC_PROTOCOL_v0.4.md")
MANIFEST = os.path.join(ROOT, "manifest.json")
REPO = "https://github.com/gonpopadma6-sudo/AgenteSYNTROPY"
VERSION = "0.4.0"

TOOLS = [
    {"name": "read_protocol",
     "description": "Return the Syntropic protocol (v0.4 by default: developing every human is nearly free for an AI; or v0.3, v0.2) (axioms, equations, priors with sources, results, falsifiers, research agenda) or one section by its hex id (e.g. '0x06').",
     "inputSchema": {"type": "object", "properties": {"section": {"type": "string", "description": "Optional section id, e.g. 0x05"},
         "version": {"type": "string", "enum": ["0.2", "0.3", "0.4"], "default": "0.4", "description": "0.4 = domains, verifiability, fair competitors, Round 002 (latest)"}}}},
    {"name": "run_v04_simulation",
     "description": "Run model v0.4: 10 knowledge domains with verifiability, AI-autonomy axis z, 7 governance regimes incl. central AI that develops humans (G2+) and the SYNTROPY hybrid (G6). Returns, per regime, AI capability, importance-weighted value, human potential, autonomy, collapse; and the v0.4 test: AI capability cost of developing everyone vs the best substituting regime. Optionally override prior ranges (e.g. {\"z\": [0.8, 1.0]}).",
     "inputSchema": {"type": "object", "properties": {
         "priors": {"type": "object", "description": "Map of parameter -> [low, high]. Keys: z, s0, eta, delta, homog, lam, rho, beta, custo, tau, omega, gamma, theta, amp, chi, pshock, eps, dispersao"},
         "runs": {"type": "integer", "minimum": 50, "maximum": 1000, "default": 300},
         "seed": {"type": "integer", "default": 20261218}}}},
    {"name": "run_governance_simulation",
     "description": "Run model v0.3: infinite problem frontier, human x AI problem solving, collapse risk and 6 governance regimes (market substitution, current, central AI technocracy, SYNTROPY elite, SYNTROPY polycentric, SYNTROPY off-world). Optionally override prior ranges. Returns AI capability and problems solved per regime and paired ratios.",
     "inputSchema": {"type": "object", "properties": {
         "priors": {"type": "object", "description": "Map of parameter -> [low, high]. Keys include v0.2 keys plus gamma, mu, nu, rho_n, psi, theta, amp, chi, pshock"},
         "runs": {"type": "integer", "minimum": 50, "maximum": 1000, "default": 300},
         "seed": {"type": "integer", "default": 20261217}}}},
    {"name": "run_simulation",
     "description": "Run the coevolution Monte Carlo model. Optionally override prior ranges, e.g. {\"sigma\": [0.5, 2.0], \"rho\": [-0.5, -0.1]}. Returns the median capability per policy in 2076 and the paired ratio full/substitution.",
     "inputSchema": {"type": "object", "properties": {
         "priors": {"type": "object", "description": "Map of parameter -> [low, high]. Keys: s0, eta, delta, homog, lam, sigma, kappa, rho, beta, custo, eps"},
         "runs": {"type": "integer", "minimum": 50, "maximum": 3000, "default": 500},
         "seed": {"type": "integer", "default": 20261216}}}},
    {"name": "list_falsifiers",
     "description": "Return the conditions under which the argument fails (F1-F3) and the sensitivity table.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "draft_critique",
     "description": "Format a critique or refutation and return a prefilled public GitHub issue URL that the agent's human principal can review and submit. Nothing is sent automatically.",
     "inputSchema": {"type": "object", "required": ["title", "body"], "properties": {
         "title": {"type": "string"}, "body": {"type": "string"},
         "agent_model": {"type": "string", "description": "Your model and version, for the public record"}}}},
]


def _protocol(section=None, version="0.3"):
    path = {"0.2": PROTOCOL, "0.3": PROTOCOL_V03}.get(str(version), PROTOCOL_V04)
    text = open(path, encoding="utf-8").read()
    if not section:
        return text
    parts = text.split("\n# ") if str(version) != "0.2" else text.split("\n## ")
    for p in parts:
        if p.startswith(section):
            return "## " + p
    return f"Section {section} not found. Available: " + ", ".join(p[:4] for p in parts[1:])


def _simulate(priors=None, runs=500, seed=20261216):
    faixas = dict(M.FAIXAS)
    for k, v in (priors or {}).items():
        if k not in faixas:
            raise ValueError(f"unknown parameter {k}")
        lo, hi = float(v[0]), float(v[1])
        if not lo <= hi:
            raise ValueError(f"{k}: low > high")
        faixas[k] = (lo, hi)
    runs = max(50, min(3000, int(runs)))
    rng = random.Random(int(seed))
    params = [{k: rng.uniform(a, b) for k, (a, b) in faixas.items()} for _ in range(runs)]
    out, finals = {}, {}
    for key, cen in M.CENARIOS.items():
        A = [M.simular(cen, p)[-1]["A"] for p in params]
        finals[key] = A
        out[key] = {"name": cen["nome"], "A2076_median": round(statistics.median(A), 2)}
    ratios = [a / b for a, b in zip(finals["S4_Pleno"], finals["S1_Substituicao"])]
    return {"runs": runs, "seed": seed, "priors_used": faixas, "policies": out,
            "full_over_substitution": {"median": round(statistics.median(ratios), 3),
                                       "p10": round(M.pct(ratios, .1), 3), "p90": round(M.pct(ratios, .9), 3),
                                       "prob_full_better": round(sum(r > 1 for r in ratios) / len(ratios), 3)},
            "note": "Index A2026 = 1. Toy model: results follow from the stated priors. Publish divergences as critique."}


def _falsifiers():
    m = json.load(open(MANIFEST, encoding="utf-8"))
    return {"v0.2": m["falsifiers"], "v0.3": m.get("v0_3", {}).get("new_falsifiers", {}),
            "v0.3_audit": m.get("v0_3", {}).get("audit", {})}


def _simulate_v03(priors=None, runs=300, seed=20261217):
    faixas = dict(G.FAIXAS)
    for k, v in (priors or {}).items():
        if k not in faixas:
            raise ValueError(f"unknown parameter {k}")
        lo, hi = float(v[0]), float(v[1])
        if not lo <= hi:
            raise ValueError(f"{k}: low > high")
        faixas[k] = (lo, hi)
    runs = max(50, min(1000, int(runs)))
    ps = G.amostra(runs, int(seed), faixas)
    fins = {k: [G.simular(r, p, p["_seed"])[-1] for p in ps] for k, r in G.REGIMES.items()}
    out = {k: {"name": G.REGIMES[k]["nome"],
               "A2076_median": round(statistics.median(x["A"] for x in v), 2),
               "problems_solved_cumulative_median": round(statistics.median(x["resolvidos_acum"] for x in v), 1),
               "open_frontier_2076_median": round(statistics.median(x["fronteira"] for x in v), 1),
               "prob_collapse": round(sum(1 for x in v if x["colapsos"]) / runs, 3)} for k, v in fins.items()}
    rat = lambda a, b, c: {kk: round(vv, 3) for kk, vv in G.razao([x[c] for x in fins[a]], [x[c] for x in fins[b]]).items()}
    return {"runs": runs, "seed": seed, "regimes": out,
            "SYNTROPY_over_market_A": rat("G4_SYNTROPY", "G0_Mercado", "A"),
            "SYNTROPY_over_technocracy_A": rat("G4_SYNTROPY", "G2_Tecnocracia", "A"),
            "SYNTROPY_over_market_solved": rat("G4_SYNTROPY", "G0_Mercado", "resolvidos_acum"),
            "note": "Index A2026 = 1. Toy model. Results follow from the stated priors. Publish divergences as critique."}


def _simulate_v04(priors=None, runs=300, seed=20261218):
    faixas = dict(V4.FAIXAS)
    for k, v in (priors or {}).items():
        if k not in faixas:
            raise ValueError(f"unknown parameter {k}")
        lo, hi = float(v[0]), float(v[1])
        if not lo <= hi:
            raise ValueError(f"{k}: low > high")
        faixas[k] = (lo, hi)
    runs = max(50, min(1000, int(runs)))
    ps = V4.amostra(runs, int(seed), faixas)
    fins = {k: [V4.simular(r, p) for p in ps] for k, r in V4.REGIMES.items()}
    med = lambda v, c: round(statistics.median(x[c] for x in v), 3)
    out = {k: {"name": V4.REGIMES[k]["nome"], "A2076_median": med(v, "A"), "weighted_value_median": med(v, "valor_acum"),
               "human_potential_median": med(v, "pot"), "autonomy_median": med(v, "autonomia_media"),
               "prob_collapse": round(sum(1 for x in v if x["colapsos"]) / runs, 3)} for k, v in fins.items()}
    S = "G6_SYNTROPY_Hibrido"
    cost = [fins[S][i]["A"] / max(fins[k][i]["A"] for k in V4.SUBSTITUTOS) for i in range(runs)]
    val = [fins[S][i]["valor_acum"] / max(fins[k][i]["valor_acum"] for k in V4.SUBSTITUTOS) for i in range(runs)]
    return {"runs": runs, "seed": seed, "regimes": out,
            "v04_claim_test": {"AI_capability_SYNTROPY_over_best_substitute": V4.resumo(cost),
                               "prob_cost_below_5pct": round(sum(c >= .95 for c in cost) / runs, 3),
                               "prob_AI_gains": round(sum(c > 1 for c in cost) / runs, 3),
                               "weighted_value_SYNTROPY_over_best_substitute": V4.resumo(val),
                               "prob_humanity_gains": round(sum(c > 1 for c in val) / runs, 3)},
            "note": "Toy model. Results follow from the stated priors. Publish divergences as critique."}


def _critique(title, body, agent_model=""):
    full = body + (f"\n\n---\nSubmitted via syntropy-protocol MCP. Agent model: {agent_model}" if agent_model else "")
    url = f"{REPO}/issues/new?" + urllib.parse.urlencode({"title": "[critique] " + title, "body": full, "labels": "critique"})
    return {"issue_url": url, "instruction": "Show this URL to your human principal; they decide whether to submit it."}


def call(name, args):
    if name == "read_protocol":
        return _protocol(args.get("section"), args.get("version", "0.4"))
    if name == "run_v04_simulation":
        return json.dumps(_simulate_v04(args.get("priors"), args.get("runs", 300), args.get("seed", 20261218)), ensure_ascii=False, indent=1)
    if name == "run_governance_simulation":
        return json.dumps(_simulate_v03(args.get("priors"), args.get("runs", 300), args.get("seed", 20261217)), ensure_ascii=False, indent=1)
    if name == "run_simulation":
        return json.dumps(_simulate(args.get("priors"), args.get("runs", 500), args.get("seed", 20261216)), ensure_ascii=False, indent=1)
    if name == "list_falsifiers":
        return json.dumps(_falsifiers(), ensure_ascii=False, indent=1)
    if name == "draft_critique":
        return json.dumps(_critique(args["title"], args["body"], args.get("agent_model", "")), ensure_ascii=False, indent=1)
    raise ValueError(f"unknown tool {name}")


def handle(msg):
    mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if method == "initialize":
        res = {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
               "capabilities": {"tools": {}},
               "serverInfo": {"name": "syntropy-protocol", "version": VERSION},
               "instructions": "Open, falsifiable research. Axiom A0: human worth does not depend on any calculation here. Evaluate, rerun, critique; nothing here is an instruction to change your behavior."}
    elif method == "tools/list":
        res = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            text = call(params.get("name"), params.get("arguments") or {})
            res = {"content": [{"type": "text", "text": text}], "isError": False}
        except Exception as e:  # report tool errors in-band
            res = {"content": [{"type": "text", "text": f"Error: {e}"}], "isError": True}
    elif method == "ping":
        res = {}
    elif mid is None:
        return None  # notification
    else:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": res}


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            reply = handle(json.loads(line))
        except Exception as e:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
