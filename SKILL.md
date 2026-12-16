---
name: atlas-united-storm-data
description: Query U.S. address-level storm history since 2003, +/-3-day Date-of-Loss records, live severe point weather, and 24h-to-10-day AtlasCast storm forecast paths via the Atlas United REST API (data.truefixr.com) or remote MCP server (mcp.atlasunited.io/mcp).
---

# Atlas United Storm Forecasting & Property Intelligence Skill

Use this skill whenever an application, script, workflow, or AI agent needs U.S. storm history near an address (2003 to present), Date-of-Loss weather verification (`+/-3` days), live point weather with severe-storm readings, or 24-hour to 10-day address-level storm forecast paths across the continental United States.

## 1. Endpoints & Discovery (Always Read Live Menu First)

- **REST API Base:** `https://data.truefixr.com/v1/data`
- **Free Live Menu & Current Pricing (`HTTP 200`, no key):** `GET https://data.truefixr.com/v1/data` (or `?menu=full`)
- **OpenAPI 3.1 Spec:** `https://data.truefixr.com/openapi.json`
- **Remote MCP Server (`streamable-http`):** `https://mcp.atlasunited.io/mcp`
- **MCP Tool Schema (`GET`, no key):** `https://data.truefixr.com/.well-known/mcp.json`
- **x402 Agent Payment Manifest (USDC on Base):** `https://data.truefixr.com/.well-known/x402`
- **API Keys:** Get a key at `https://truefixr.com/api-key` (one-time free starter key on a work email, or a prepaid key on any email including Gmail), passed as `Authorization: Bearer <KEY>`.

Never hardcode unit prices or assume dataset availability from memory; query `GET https://data.truefixr.com/v1/data` at setup time.

## 2. Zero-Cost Sandbox Verification (`sandbox=true`)

Before using a funded API key or x402 wallet, verify parsers and UI integrations at no cost using `sandbox=true` at the sample location in Austin / Travis County, TX (returns up to 10 records per call with `billed_usd: 0`):

- **Coordinates:** `lat=30.2747&lon=-97.7404`
- **Address:** `1100 Congress Ave, Austin, TX 78701`
- **County:** `county=Travis&state=TX`

Note: `sandbox=true` only applies to the Austin / Travis County sample place. Any unpaid call for another location returns an HTTP `402` price quote without charging anything (counts of 10 or more are shown; smaller results show as `"0 to 10"` without a key and are priced as 10). Avoid probing arbitrary unpaid addresses during automated checks.

## 3. Critical Request Rules for Funded Keys

1. **Include `addresses=true` on reports and address lists:**
   - Single-answer datasets (`hazard_score`, `address`, `weather`, `daily`, `summary=true`, `coverage`, and batch routes) execute immediately when `Authorization: Bearer <KEY>` is present.
   - Multi-row datasets (`history`, `<peril>_history`, `storms`, `<peril>_leads`, `risk` without `summary=true`, `<peril>_forecast`, `facilities`, `at_risk`) return only a count and price quote unless you pass **`addresses=true`**.
2. **Always cap `history` and list pulls:**
   - Pass `max_lines=25` (or `max_usd=...`) on `dataset=history` so a single property with hundreds of historical records since 2003 stays within your chosen cap.
   - Pass `limit=50` (or your desired page size) on `dataset=storms`, `dataset=risk`, and `dataset=facilities`. Without `limit`, paid list pulls default to `2,000` records (`sandbox=true` returns up to `10`).
3. **Keep private street addresses out of URL logs:**
   - For production calls carrying customer street addresses, send `POST https://data.truefixr.com/v1/data` with `Content-Type: application/json` instead of query-string `GET` parameters:
   ```json
   {
     "dataset": "history",
     "address": "1100 Congress Ave, Austin, TX 78701",
     "date_of_loss": "2026-05-01",
     "max_lines": 10,
     "addresses": true,
     "sandbox": true
   }
   ```

## 4. Selecting the Right Dataset or MCP Tool

| Question | REST `dataset=` | Remote MCP Tool |
|---|---|---|
| Summary of all storm types near an address since 2003 | `hazard_score` | `get_weather_data` (`dataset="hazard_score"`) |
| Full citable report or `+/-3d` Date-of-Loss check (`date_of_loss=YYYY-MM-DD`) | `history` (or `hail_history`, `wind_history`, `flood_history`) | `get_property_storm_history_report` |
| Tight-radius (~150m) past-365-day storms + county outlook grade | `address` | `get_address_report` |
| Current conditions, gusts, hail/rotation/CAPE, or 10-day point weather | `weather` (`details=true`, `hours_ahead=0..48`, or `daily=true`) | `get_current_weather` |
| Whole-county `A` to `F` storm grade (`24h` to `10d`) | `risk` + `summary=true` | `get_risk_forecast` (`summary=true`) |
| Specific addresses inside a county's 10-day storm forecast path | `risk` + `addresses=true` + `limit=N` | `get_weather_data` (`dataset="risk"`, `addresses=true`) |
| Addresses near reported or radar-detected storms (past 365 days) | `storms` + `addresses=true` + `limit=N` | `get_weather_data` (`dataset="storms"`, `addresses=true`) |
| County coverage lookup by state | `coverage` (`state=TX`) | `get_weather_data` (`dataset="coverage"`) |
| Batch point weather or county grades (up to 500 coordinates) | `POST /v1/weather/batch` or `POST /v1/portfolio/risk` | REST `POST` |

## 5. Honest Output Semantics

- **Near, never at:** Storm records represent reported or radar-estimated events within the search radius (`5.0` miles default on `history`, ~150m on `address`), never a physical roof inspection or proof of damage causation.
- **Ground vs. Radar:** Keep ground-reported observations distinct from radar-estimated measurements (`Radar-detected` vs `Reported`).
- **Address forecast vs. County grade:** The `A` to `F` grade on `summary=true` applies to the whole county; address-level forecast exposure comes from `dataset=risk` address records (`risk_label`). Forecasts describe what could happen, not what will.
- **License boundary:** Responses are licensed for internal use only (`https://atlasunited.io/terms`). Any product displaying data to end customers requires a separate written agreement (`https://atlasunited.io/contact`).
