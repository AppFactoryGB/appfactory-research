# AppFactory Research: free App Store idea research MCP

A free MCP server that gives **Claude Code, Codex CLI, Gemini CLI, Cursor** or any MCP client real App Store
data for choosing and validating an iOS app idea. No API keys, no account, no license.

MIT licensed. One command to add it to Claude Code:

```bash
claude mcp add appfactory-research -- uvx --from git+https://github.com/AppFactoryGB/appfactory-research appfactory-research
```

## What your agent can answer

| Tool | Question it answers |
|---|---|
| `idea_harvest` | Which ideas are proven and rising? Sweeps top-grossing and top-free charts across every category and 7 storefronts. |
| `aso_search_hints` | Do people actually search for it? Real App Store autocomplete. 0 hints for a real term = no demand. |
| `aso_niche_score` | A 0-100 score and a GO / MAYBE / WEAK / REJECT verdict from demand, competitor weakness, saturation and monetization. |
| `idea_evaluate` | The full evidence bundle for one idea: demand, niche score, newcomer traction, leaders' price ladders, build complexity, review risk, a free name. |
| `aso_fetch_competitors` | Who ranks for a term, with ratings, prices and update dates. |
| `aso_top_grossing` | Top-grossing apps of a storefront and category. |
| `aso_competitor_iap` | A competitor's subscription and in-app purchase price ladder. |
| `aso_unit_economics` | Margin and break-even from your prices, credits and AI cost. |
| `aso_check_name`, `aso_find_available_name` | Is the App Store name free? |

## Install

Needs [uv](https://docs.astral.sh/uv/) (Python 3.12+ is fetched by uv if missing).

```bash
# Claude Code
claude mcp add appfactory-research -- uvx --from git+https://github.com/AppFactoryGB/appfactory-research appfactory-research
# Codex CLI
codex mcp add appfactory-research -- uvx --from git+https://github.com/AppFactoryGB/appfactory-research appfactory-research
```

**Claude Desktop:** download [`appfactory-research-0.1.0.mcpb`](https://github.com/AppFactoryGB/appfactory-research/releases/latest) and open it.

Listed in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=uk.appfactory) as `uk.appfactory/appfactory-research`.

Cursor and other clients:

```json
{
  "mcpServers": {
    "appfactory-research": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/AppFactoryGB/appfactory-research", "appfactory-research"]
    }
  }
}
```

## Try these prompts

- "Sweep the App Store charts and show me rising subscription niches in Health & Fitness."
- "Score 'plant identifier' and 'habit tracker' and tell me which one to build."
- "What do the top three competitors for 'water tracker' charge, and what margin would $4.99 a week give me?"

## Example output

`aso_search_hints("habit tracker")`, a real call:

```json
{"ok": true, "term": "habit tracker", "country": "us", "count": 10,
 "hints": ["habit tracker free", "habit tracker", "habit tracker widget", "habit tracker with friends",
           "habit tracker game", "habit tracker calendar", "..."]}
```

## Data and limits

Read-only calls to public Apple endpoints (iTunes Search, the legacy RSS charts, App Store autocomplete and
product pages), paced politely. An endpoint error comes back as `ok: false`, never as an empty result. Apple can
change these endpoints without notice.

## From idea to the App Store

AppFactory Research is the first stage of [AppFactory](https://appfactory.uk), a paid MCP toolkit that takes the
winning idea the rest of the way with the same agent: design, a SwiftUI app from a tested base, Supabase
backend, StoreKit 2 / RevenueCat subscriptions, the store listing in every language you pick, screenshots and
TestFlight. Demo video: https://appfactory.uk/media/appfactory-demo.mp4

Support: support@appfactory.uk
