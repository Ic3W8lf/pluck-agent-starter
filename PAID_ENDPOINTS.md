# Pluck x402 & MCP API — paid endpoints (optional extension)

The agent script in this repo calls **only** the free `/api/v1/*` preview
mirrors. The endpoints below are the paid versions on
`https://plucklive.com/api/x402/*`, documented here so you can extend the
script — they are **not** called by anything in this repo.

Source: https://plucklive.com/agents (read 2026-12-09) and
https://plucklive.com/llms.txt.

## How payment works

- **x402 v2**: pay per call in USDC on Base (`eip155:8453`), via the
  `PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE` / `PAYMENT-RESPONSE` headers.
- **Tempo MPP**: pay in OUSD / USDC.e on Tempo (`eip155:4217`), via the
  `WWW-Authenticate: Payment` challenge.
- **Pluck Pro key**: a `$5 one-time` `x-pluck-key` also unlocks all 16
  endpoints (plus the MCP server and clean 9:16 video export).
- No subscription, no API key signup for the pay-per-call rails.

You can inspect any challenge without paying:

```bash
curl -i "https://plucklive.com/api/x402/domain-intel?domain=plucklive.com"
```

## The 16 endpoints (prices per call, in USD)

| Endpoint | Price | What it returns |
| --- | --- | --- |
| `GET /api/x402/url-markdown?url=...` | $0.002 | Clean Markdown, title, headings, price, links, JSON-LD |
| `GET /api/x402/email-verify?email=...` | $0.002 | Live DNS MX, RFC syntax, disposable/role check, provider |
| `GET /api/x402/domain-intel?domain=...` | $0.002 | DNS A/MX/NS, SPF/DMARC, DNS provider, HTTPS headers |
| `GET /api/x402/github-repo?repo=owner/name` | $0.003 | Stars, forks, license, topics, latest release, README excerpt |
| `GET /api/x402/store-tech-stack?url=...` | $0.003 | Shopify/Woo/Webflow detector, payment rails, pixels, apps |
| `POST /api/x402/classify-intent` | $0.003 | Shopper intent (ready_to_buy, price_objection, shipping, doubt, spam) |
| `GET /api/x402/reddit-thread?url=...` | $0.004 | Public Reddit post + top 15 comments as clean JSON |
| `GET /api/x402/seo-meta-audit?url=...` | $0.005 | SEO + AI/GEO readiness score (0-100), JSON-LD, robots/llms.txt audit |
| `GET /api/x402/shopify-extract?url=...` | $0.005 | Price, currency, variants, stock, images, facts |
| `GET /api/x402/tiktok-compliance?script=...` | $0.005 | TikTok Shop / UGC policy violation screener |
| `GET /api/x402/score-hook?hook=...` | $0.01 | 0-3 TikTok retention score and verdict via Google Jev |
| `GET /api/x402/tiktok-script?product=...` | $0.02 | 3 viral hooks + timed 30s shot-by-shot script |
| `GET /api/x402/objection-replies?product=...&objection=...` | $0.02 | 5 buyer objection replies (EN + FR) + camera cue |
| `POST /api/x402/score-hooks-batch` | $0.02 | Score and rank up to 10 hooks, returns the winner |
| `GET /api/x402/competitor-audit?url=...` | $0.03 | CRO score, missing trust signals, 5 checkout blockers, rewritten hooks |
| `GET /api/x402/product-pack?url=...` | $0.05 | Full grounded AI shopping host spec sheet, spoken intro, 4 cue chips |

## Extending the agent script

To use a paid endpoint from `agent.py`, add the endpoint to the `jobs`
list with a payment step first: request the URL, read the `402` challenge,
sign it with an x402 client (e.g. `@x402/fetch` + a funded Base USDC
wallet, or `npx @agentcash/cli fetch "<url>"`), then retry with the
`PAYMENT-SIGNATURE` header. The free preview endpoints in `agent.py` need
none of this — they work with a plain `GET`.
