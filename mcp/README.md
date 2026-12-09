# Pluck MCP starter kit

Connect the official Pluck MCP server (`com.plucklive/pluck`) to your AI
coding assistant. No API key and no payment needed for the server itself.

## One-line install (Claude Code)

```bash
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

## Or paste this into Claude Desktop / Cursor / Codex

See `claude_mcp.json` in this folder:

```json
{
  "mcpServers": {
    "pluck": {
      "url": "https://plucklive.com/api/mcp"
    }
  }
}
```

## Verified live (2026-12-09)

MCP `initialize` against `https://plucklive.com/api/mcp` returns:

```json
{"protocolVersion": "2025-06-18", "serverInfo": {"name": "pluck-mcp", "version": "1.2.0"}}
```

`tools/list` returns 16 tools, including:

| Tool | What it does |
| --- | --- |
| `extract_url_markdown` | Clean Markdown, title, headings, price, JSON-LD from any public URL |
| `detect_store_tech_stack` | Shopify/WooCommerce/Webflow detector, pixels, apps |
| `classify_buyer_intent` | Shopper comment/DM intent via Google Jev |
| `audit_seo_geo_meta` | Technical SEO + AI/GEO readiness score (0-100) |
| `verify_email` | RFC syntax, live DNS MX, disposable/role checks |
| `inspect_domain_intel` | DNS, SPF/DMARC, HTTPS security headers |
| `inspect_github_repo` | Public repo stars, forks, license, topics, release |
| `extract_reddit_thread` | Public Reddit post + top 15 comments |
| `extract_shopify_product` | Price, currency, variants, stock, images, facts |
| `check_tiktok_compliance` | TikTok Shop / UGC policy violation screener |
| `score_tiktok_hook` | 0-3 TikTok retention score via Google Jev |
| `generate_tiktok_script` | 3 hooks + timed 30s shot-by-shot script |
| `generate_objection_replies` | 5 buyer objection replies (EN + FR) |
| `audit_product_url` | CRO score, trust signals, checkout blockers |
| `ask_product_host` | Grounded AI shopping host answers |
| `list_live_drops` | Live product drops ranked by Google Jev |

Note: the MCP tools themselves are free to call through the server. The
underlying `/api/x402/*` endpoints are pay-per-call ($0.002-$0.05 in Base
USDC via x402 v2 or Tempo MPP) when called directly — see
`../PAID_ENDPOINTS.md`. This starter kit makes no paid calls.

Docs: https://plucklive.com/agents
