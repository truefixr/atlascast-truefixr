# Atlas United

**Multi-peril storm forecasting and property intelligence, down to the address.**

Ask about a place in the United States and get three things back: the storms on record near it since 2003, the weather there now, and which addresses sit in a storm's forecast path over the next 24 hours to 10 days. Built for applications, workflows, and AI agents across the continental United States.

## Try it now, with no key

`sandbox=true` returns real sample records (up to 10 per call, `billed_usd: 0`) near the Texas Capitol in Austin, TX (`lat=30.2747&lon=-97.7404` or `1100 Congress Ave, Austin, TX 78701`) and `Travis County, TX`.

### Click in your browser (no terminal needed)

- [Storm summary near the Texas Capitol since 2003 (`dataset=hazard_score`)](https://data.truefixr.com/v1/data?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true)
- [Date-of-loss check, three days either side of May 1, 2026 (`dataset=history`)](https://data.truefixr.com/v1/data?dataset=history&lat=30.2747&lon=-97.7404&date_of_loss=2026-05-01&max_lines=10&sandbox=true)
- [Live point weather right now (`dataset=weather`)](https://data.truefixr.com/v1/data?dataset=weather&lat=30.2747&lon=-97.7404&sandbox=true)
- [Travis County 10-day storm grade (`dataset=risk&summary=true`)](https://data.truefixr.com/v1/data?dataset=risk&county=Travis&state=TX&window=10d&summary=true&sandbox=true)

### Or run from your terminal

```bash
# 1. Every kind of storm on record near one property since 2003
curl -s "https://data.truefixr.com/v1/data?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true"

# 2. Date-of-loss check (three days either side of a claimed date)
curl -s "https://data.truefixr.com/v1/data?dataset=history&lat=30.2747&lon=-97.7404&date_of_loss=2026-05-01&max_lines=10&sandbox=true"

# 3. Live severe & point weather right now
curl -s "https://data.truefixr.com/v1/data?dataset=weather&lat=30.2747&lon=-97.7404&sandbox=true"

# 4. County storm outlook grade for the next 10 days
curl -s "https://data.truefixr.com/v1/data?dataset=risk&county=Travis&state=TX&window=10d&summary=true&sandbox=true"
```

Or run the zero-dependency scripts in [`examples/`](examples/):

```bash
bash examples/quickstart_sandbox.sh
python3 examples/storm_history_and_dol.py
node examples/forecast_and_weather.mjs
python3 examples/mcp_discover.py
```

## Ways in

| You are using | Go to |
|---|---|
| **Code (REST API)** | Get an [API key](https://truefixr.com/api-key) (one-time free starter key on a work email, or a prepaid key on any email including Gmail), sent as `Authorization: Bearer YOUR_KEY`. Docs at [atlasunited.io/api](https://atlasunited.io/api). |
| **Claude or any MCP client** | Remote MCP URL: `https://mcp.atlasunited.io/mcp`. In Claude: [add it in one click](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Atlas%20United&connectorUrl=https%3A%2F%2Fmcp.atlasunited.io%2Fmcp). For Cursor, VS Code, or Claude Code, use [`.mcp.json`](.mcp.json). |
| **Claude Code, Cursor, Codex, Antigravity** | Install [`SKILL.md`](SKILL.md) via `npx skills add truefixr/atlascast-truefixr` so your coding agent knows `sandbox=true`, `addresses=true`, and the live menu schema. |
| **An AI agent that pays per call (x402)** | [`/.well-known/x402`](https://data.truefixr.com/.well-known/x402) in USDC on Base, with no account. |
| **Machine-readable API & tool specs** | [`llms.txt`](https://data.truefixr.com/llms.txt), [`openapi.json`](https://data.truefixr.com/openapi.json), and [`/.well-known/mcp.json`](https://data.truefixr.com/.well-known/mcp.json). |

## Start with your question

| You want to know | Use |
|---|---|
| What storms are on record near this property since 2003? | `hazard_score` for the summary, `history` for the full report |
| Was anything on record near here around a specific date? | `history` with `date_of_loss=YYYY-MM-DD` |
| What is the weather there now, or in the coming days? | `weather` (add `hours_ahead` or `daily=true`) |
| How does this county look for the next 24 hours to 10 days? | `risk` with `summary=true` |
| Which addresses sit in a storm's 10-day forecast path? | `risk` (with `addresses=true` and `limit` when keyed) |
| Which addresses had a storm recorded nearby in the last year? | `storms` (with `addresses=true` and `limit` when keyed) |
| Which schools, hospitals, or businesses sit in the path? | `facilities`, `at_risk` |
| Which counties in a state have data on file? | `coverage` |

Many datasets also have single-peril cuts such as `hail_history`, `wind_history`, `flood_history`, `hail_forecast`, or `tornado_forecast`. See [Datasets](docs/DATASETS.md) for the full breakdown.

## Two rules that save new builders 10 minutes

1. **Pass `addresses=true` and a cap (`max_lines` or `limit`) on keyed history and list calls.** Without `addresses=true`, a call returns the count and price quote instead of rows. Without `max_lines` on `history`, a keyed call buys every line on file back to 2003; without `limit` on a paid list pull, `limit` defaults to 2,000 records.
2. **Never hardcode prices or dataset lists.** Read them live from the free menu: `GET https://data.truefixr.com/v1/data`.

## Prices

**Prices live in one place, the menu:** `GET https://data.truefixr.com/v1/data`. It is free to read, needs no key, and always reflects current rates. Prices are not typed into this repository so nothing here can go stale.

An unpaid call outside the free sample returns HTTP `402` with the price, a card payment link, and x402 payment details before anything is charged. Counts of 10 or more are shown; smaller results show as `"0 to 10"` without a key and are priced as 10 (with a key you see the exact count).

## What the answers are, and are not

- A forecast describes what could happen, not what will.
- The `A` to `F` grade is a summary for a whole county, never a rating for one building.
- A storm record is an event reported or detected by radar near an address, not at it. It is not a property inspection, a damage assessment, or a repair estimate.
- Ground reports and radar estimates are labeled separately on report lines where the source provides them.
- Independent weather intelligence; not affiliated with any government agency.

## Using the data

Data responses are for your own internal use. No resale, redistribution, third-party display, or AI training without a separate written license. If your customers or users would see the data, [talk to us first](https://atlasunited.io/contact). Full terms live at [atlasunited.io/terms](https://atlasunited.io/terms). The example code in this repository is MIT licensed.

## Documentation

- [Datasets](docs/DATASETS.md)
- [Code examples](docs/CODE_EXAMPLES.md)
- [Sample answers](docs/SAMPLE_DATA.md)
- [How to read an answer](docs/METHODOLOGY.md)
- [Who this is for](docs/WHO_IS_THIS_FOR.md)
