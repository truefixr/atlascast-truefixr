# Reinsurance

- **Ahead of an event:** `risk` with `summary=true` grades each county and shows the kinds of storm behind the grade.
- **Across the country:** `daily` with `rank=unique_addresses` lists the counties with the most addresses in the day's forecast.
- **Your own places:** `POST /v1/portfolio/risk` gives the county grade for up to 500 points at a time.

Storm records are near an address, not proof of damage to it. Forecasts say what could happen, not what will. See [how to read an answer](../METHODOLOGY.md).
