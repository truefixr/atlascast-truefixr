#!/usr/bin/env python3
"""Zero-dependency Python 3 example for Atlas United storm history & Date-of-Loss checks.

Runs two keyless GET queries against the free Austin sample point (lat=30.2747,
lon=-97.7404, sandbox=true) using only the Python standard library:
  1. dataset=hazard_score (2003-to-present property storm summary across 11 categories)
  2. dataset=history with date_of_loss=2026-05-01 (three days either side, max_lines=10)
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Any

API_URL = "https://data.truefixr.com/v1/data"
SAMPLE_LAT = 30.2747
SAMPLE_LON = -97.7404


def fetch_sandbox_get(params: dict[str, Any]) -> dict[str, Any]:
    """Run a free keyless GET against the Austin / Travis County sample place."""
    query = urllib.parse.urlencode({**params, "sandbox": "true"})
    req = urllib.request.Request(
        f"{API_URL}?{query}",
        headers={"Accept": "application/json", "User-Agent": "AtlasUnited-Example/1.0"},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    summary = fetch_sandbox_get({"dataset": "hazard_score", "lat": SAMPLE_LAT, "lon": SAMPLE_LON})
    print(f"Property Summary Ref : {summary.get('reference_id')} ({summary.get('report_period')})")
    for peril in ("hail", "wind", "flood", "tornado"):
        row = summary.get("by_peril", {}).get(peril)
        if row is not None:
            print(f"  - {peril:8s}: {row.get('event_count', 0)} record(s), latest={row.get('most_recent_event_date')}")

    dol = fetch_sandbox_get(
        {
            "dataset": "history",
            "lat": SAMPLE_LAT,
            "lon": SAMPLE_LON,
            "date_of_loss": "2026-05-01",
            "max_lines": 10,
        }
    )
    lines = [ln for ln in dol.get("report_markdown", "").splitlines() if ln.strip()]
    print(f"\nDate-of-Loss Check Ref: {dol.get('reference_id')} (billed_usd={dol.get('billed_usd', 0)})")
    for preview_line in lines[:12]:
        print(f"  {preview_line}")


if __name__ == "__main__":
    main()
