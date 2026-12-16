#!/usr/bin/env bash
# Keyless quickstart against the live Atlas United Austin / Travis free sample.
# Requires only curl and python3 (stdlib json). Runs with sandbox=true at no cost.
set -euo pipefail

BASE="https://data.truefixr.com/v1/data"

echo "1) 2003-present property storm summary (dataset=hazard_score, sandbox=true)"
curl -fsS "${BASE}?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true" \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); h=d["by_peril"]["hail"]; w=d["by_peril"]["wind"]; print("   Ref:", d.get("reference_id"), "| Hail records:", h["event_count"], "latest:", h.get("most_recent_event_date"), "| Wind records:", w["event_count"])'

echo "2) Date-of-Loss +/-3d check around 2026-05-01 (dataset=history, sandbox=true)"
curl -fsS "${BASE}?dataset=history&lat=30.2747&lon=-97.7404&date_of_loss=2026-05-01&max_lines=10&sandbox=true" \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print("   Ref:", d.get("reference_id"), "| Billed USD:", d.get("billed_usd", 0), "| Report chars:", len(d.get("report_markdown", "")))'

echo "3) Live point weather right now (dataset=weather, sandbox=true)"
curl -fsS "${BASE}?dataset=weather&lat=30.2747&lon=-97.7404&sandbox=true" \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print("   Valid:", d.get("valid_time"), "| Temp F:", d.get("temperature_f"), "| Wind gust mph:", d.get("wind_gust_mph"))'

echo "4) County 10-day storm grade (dataset=risk&summary=true, sandbox=true)"
curl -fsS "${BASE}?dataset=risk&county=Travis&state=TX&window=10d&summary=true&sandbox=true" \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print("  ", d.get("county"), d.get("state"), d.get("window"), "-> Grade", d.get("grade"), d.get("grade_label"))'

echo 'All 4 sandbox checks completed at $0.00.'
