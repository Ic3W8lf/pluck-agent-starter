# Pluck Agent Starter

A small, runnable starter kit for [Pluck](https://plucklive.com)'s
agent APIs: run Pluck's free preview endpoints against any public
product URL, and connect the official Pluck MCP server to Claude Code,
Cursor, or Claude Desktop.

Built as an open-source example for a Pluck Taskmarket bounty.

## What it does

- **`agent.py`** — a Python agent script (standard library only) that
  calls Pluck's free, no-key `/api/v1/*` preview endpoints for a URL
  and prints one JSON object:
  - URL-to-Markdown (title, headings, price, JSON-LD types)
  - Shopify extract (price, variants, stock, facts)
  - SEO + AI/GEO audit (score 0-100)
  - TikTok hook score (0-3 retention score via Google Jev)
- **`mcp/`** — MCP starter kit for the official Pluck MCP server
  (`com.plucklive/pluck`), verified live with 16 tools.
- **`PAID_ENDPOINTS.md`** — the 16 pay-per-call `/api/x402/*`
  endpoints ($0.002-$0.05, Base USDC via x402 v2 or Tempo MPP),
  documented only. This repo makes **no paid calls**.

Docs: [plucklive.com](https://plucklive.com) ·
[Pluck for AI Agents](https://plucklive.com/agents)

## Install and run

Python 3.8+ is all you need. No third-party packages, no API key, no
wallet, no account.

```bash
git clone <this-repo>
cd pluck-agent-starter
python3 agent.py --url https://plucklive.com/for/skincare --out sample_output.json
```

More examples:

```bash
python3 agent.py --url https://plucklive.com/for/matcha \
  --hook "Stop buying bitter matcha" --product "Uji Matcha"
python3 agent.py --url https://example.com/product --no-hook
```

## Real live output (2026-12-09)

Command:

```bash
python3 agent.py --url https://plucklive.com/for/skincare
```

Three lines from the actual JSON it printed (full output in
`sample_output.json`):

```json
"seoGeoScore": 86,
"score": 2.07,
"verdict": "strong",
```

The SEO/GEO audit scored Pluck's own skincare page 86/100 (grade B),
and the hook "Stop buying bitter matcha, look at this emerald foam"
scored 2.07/3 ("strong", engine `gemini-decision-1`).

## MCP server

```bash
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

Or paste `mcp/claude_mcp.json` into Claude Desktop / Cursor / Codex.
Verified live on 2026-12-09: `initialize` returns `pluck-mcp 1.2.0`
(protocol `2025-06-18`), `tools/list` returns 16 tools. See
`mcp/README.md` for the full list.

## License

MIT — see `LICENSE`.
