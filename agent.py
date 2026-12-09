#!/usr/bin/env python3
"""Pluck agent starter: run Pluck's free preview APIs against any public URL.

What it does
------------
Given a product/store URL, this script calls the free, no-key preview
mirrors of Pluck's APIs (https://plucklive.com/agents) and prints one JSON
object:

  * url-markdown    - clean Markdown, title, headings, price, JSON-LD types
  * shopify-extract - structured product facts (price, variants, stock)
  * seo-meta-audit  - technical SEO + AI/GEO readiness score (0-100)
  * score-hook      - 0-3 TikTok retention score for a 3-second hook
                      (Google Jev, ~200 ms)

Everything here is free: no API key, no wallet, no payment. The paid
/x402/* endpoints ($0.002-$0.05 per call, Base USDC via x402 v2 or Tempo
MPP) are documented in PAID_ENDPOINTS.md and are deliberately NOT called
by this script.

Usage
-----
    python3 agent.py --url https://plucklive.com/for/skincare
    python3 agent.py --url https://example.com/product \
        --hook "Stop buying bitter matcha" --product "Uji Matcha"
    python3 agent.py --url https://plucklive.com/for/matcha --out sample_output.json

Python 3.8+ with only the standard library. No third-party packages.
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://plucklive.com"
API_V1 = BASE_URL + "/api/v1"
USER_AGENT = "pluck-agent-starter/1.0 (+https://plucklive.com/agents)"

DEFAULT_URL = "https://plucklive.com/for/skincare"
DEFAULT_HOOK = "Stop buying bitter matcha, look at this emerald foam"
DEFAULT_PRODUCT = "Uji Matcha"


def call(endpoint, params, timeout=30):
    """GET one free /api/v1 preview endpoint. Returns (data, error)."""
    query = urllib.parse.urlencode(params)
    url = f"{API_V1}/{endpoint}?{query}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.load(resp)
        return {"ok": True, "endpoint": url, "latency_ms": round((time.time() - started) * 1000), "data": data}, None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:500]
        return None, {"endpoint": url, "http_status": e.code, "body": body}
    except Exception as e:  # network error, bad JSON, timeout, ...
        return None, {"endpoint": url, "error": f"{type(e).__name__}: {e}"}


def run(url, hook, product):
    """Call all four free preview endpoints and collect the results."""
    results = {}
    errors = {}

    jobs = [
        ("url_markdown", "url-markdown", {"url": url}),
        ("shopify_extract", "shopify-extract", {"url": url}),
        ("seo_meta_audit", "seo-meta-audit", {"url": url}),
    ]
    if hook:
        jobs.append(("hook_score", "score-hook", {"hook": hook, "product": product}))

    for key, endpoint, params in jobs:
        data, err = call(endpoint, params)
        if err is not None:
            errors[key] = err
        else:
            results[key] = data

    return {
        "tool": "pluck-agent-starter",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source_url": url,
        "hook": hook,
        "product": product,
        "free_preview_api": API_V1,
        "paid_endpoints_called": False,
        "results": results,
        "errors": errors,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Run Pluck's free preview APIs (URL-to-Markdown, "
                    "Shopify extract, SEO/GEO audit, TikTok hook score) "
                    "against a public URL and print JSON."
    )
    parser.add_argument("--url", default=DEFAULT_URL,
                        help=f"public product/store URL (default: {DEFAULT_URL})")
    parser.add_argument("--hook", default=DEFAULT_HOOK,
                        help="3-second TikTok hook to score "
                             "(default: %(default)s; use --no-hook to skip)")
    parser.add_argument("--product", default=DEFAULT_PRODUCT,
                        help="product name for the hook score "
                             "(default: %(default)s)")
    parser.add_argument("--no-hook", action="store_true",
                        help="skip the TikTok hook score")
    parser.add_argument("--out", default=None,
                        help="also write the JSON output to this file")
    args = parser.parse_args(argv)

    hook = None if args.no_hook else args.hook
    output = run(args.url, hook, args.product)

    text = json.dumps(output, indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Wrote {args.out}", file=sys.stderr)

    if output["errors"]:
        print(f"Warning: {len(output['errors'])} endpoint(s) failed, "
              "see the \"errors\" field.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
