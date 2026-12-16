# Code examples

The first examples use the free sample, so they run as they are with no key. For your own places, take off `sandbox=true` and add an [API key](https://truefixr.com/api-key) (one-time free starter key on a work email, or a prepaid key on any email including Gmail). Runnable zero-dependency scripts also sit in [`../examples/`](../examples/).

## One property's storm record

### curl

```bash
curl "https://data.truefixr.com/v1/data?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true"
```

### Python

```python
import requests

r = requests.get(
    "https://data.truefixr.com/v1/data",
    params={"dataset": "hazard_score", "lat": 30.2747, "lon": -97.7404, "sandbox": "true"},
    timeout=30,
)
r.raise_for_status()
for kind, record in r.json()["by_peril"].items():
    print(kind, record["event_count"], record.get("most_recent_event_date"))
```

### JavaScript

```javascript
const url = new URL("https://data.truefixr.com/v1/data");
url.search = new URLSearchParams({
  dataset: "hazard_score", lat: 30.2747, lon: -97.7404, sandbox: "true",
});
const answer = await (await fetch(url)).json();
console.log(answer.by_peril.hail);
```

## One day

```bash
curl "https://data.truefixr.com/v1/data?dataset=hail_history&lat=30.2747&lon=-97.7404&date_of_loss=2025-05-28&max_lines=10&sandbox=true"
```

The report is in `report_markdown`. It covers the day and three days either side, so check the date on each line.

## With a key

```python
import os
import requests

r = requests.post(
    "https://data.truefixr.com/v1/data",
    json={
        "dataset": "history",
        "address": "1100 Congress Ave, Austin, TX 78701",
        "date_of_loss": "2025-05-28",
        "max_lines": 10,
        "addresses": True,
    },
    headers={"Authorization": f"Bearer {os.environ['ATLAS_UNITED_KEY']}"},
    timeout=30,
)
print(r.json())
```

On a list or a storm report, always add `addresses=true` (or `"addresses": True` in JSON). Without it you get the count and the price, not the records. On a storm report, set `max_lines` too, or you buy every line on file. `POST` keeps customer street addresses out of URL logs. `daily`, `weather`, `hazard_score`, `address`, and `summary=true` calls are answered and charged without `addresses=true`: see [Datasets](DATASETS.md).

Keep the key on your server. Anyone who can see it can spend its balance.

## The price before you pay

A call with no key and no payment comes back with status `402` and the price, with the number of records. Nothing is charged. A list or report under 10 records shows as "0 to 10" and is priced as 10.

```python
if r.status_code == 402:
    print(r.json())  # the count, the price and the ways to pay
```

## An agent that pays for itself (x402)

1. Make the call with no key.
2. Read the `402` answer: the exact amount, the network and where it is paid.
3. Sign the payment, in USDC on Base, and send the same call again with it attached.

The payment details a program needs are at [`/.well-known/x402`](https://data.truefixr.com/.well-known/x402).

## Claude and other AI apps

Add `https://mcp.atlasunited.io/mcp` as a connector ([add to Claude in one click](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Atlas%20United&connectorUrl=https%3A%2F%2Fmcp.atlasunited.io%2Fmcp)), then ask in plain words. To try it at no cost, ask about the sample place: "What storms are on record near 1100 Congress Ave, Austin, TX 78701? Use the free sample." The street address lands about three quarters of a mile from the sample point, so its counts differ a little from [the sample answers](SAMPLE_DATA.md).
