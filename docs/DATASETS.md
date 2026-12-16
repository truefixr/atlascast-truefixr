# Datasets

One address, `https://data.truefixr.com/v1/data`, and one `dataset=` for each kind of answer. `GET` works for every `dataset=`. The two batch calls further down are `POST` only. `POST` takes the same settings as JSON and keeps addresses out of web addresses and logs.

**For prices, and for the full list as it stands today, read the menu:** `GET https://data.truefixr.com/v1/data?menu=full`. It is free and needs no key.

Every example below is a free sample call. Take off `sandbox=true`, use your own place and send no key, and you get the price first.

**With a key, read this first.** `hazard_score`, `address`, `weather`, `daily`, any `summary=true` call and the two batch calls are answered and charged at once. Lists and storm reports wait for `addresses=true`.

A call you have not paid for returns the price first, with the number of records. Nothing is charged until you pay. Without a key, a list or report under 10 records shows as "0 to 10" and is priced as 10.

## One property

### `hazard_score`: the storm record in short

Every kind of storm on record near one property since 2003: how many records, when the latest was, and the largest where a size was measured. It is a summary of the past, not a forecast.

`GET /v1/data?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true`

### `history`: the full storm report

Each event near the property since 2003, with its date, its distance, its size where one was measured, and whether it was reported or detected by radar. It comes as one report with a `reference_id`.

`GET /v1/data?dataset=history&lat=30.2747&lon=-97.7404&max_lines=10&sandbox=true`

- `date_of_loss=YYYY-MM-DD` looks at that day and three days either side.
- `radius_mi` sets how far to look.
- `start` and `end`, or `years`, set the period.
- `max_lines` sets the most lines you get and pay for. **With a key, always set it:** without it you get, and pay for, every line on file, which can be hundreds. `max_usd` does the same in dollars. A short report shows some of the events and says how many are on file. The strongest one may not be among the lines shown, so ask for more lines or use `hazard_score` when that matters.

For one kind of storm, use its own report: `hail_history`, `wind_history`, `tornado_history`, `flood_history`, `lightning_history`, `hurricane_history`, `winter_storm_history`, `extreme_temp_history`, `drought_history`, `wildfire_history`, `coastal_history`.

### `address`: the last year at one property

Storms recorded very near one property in the last 365 days, with the county's current forecast grade beside them.

`GET /v1/data?dataset=address&lat=30.2747&lon=-97.7404&sandbox=true`

### `weather`: now and the days ahead

Temperature, wind, rain and active alerts at one point in the continental United States.

`GET /v1/data?dataset=weather&lat=30.2747&lon=-97.7404&sandbox=true`

- `hours_ahead` gives one later hour, to about the next two days.
- `daily=true` gives a day-by-day outlook.
- `details=true` gives the full set of weather readings.

## A county

### `risk` with `summary=true`: the county's storm grade

An A to F grade for the whole county, and the kinds of storm behind it. `window` is `24h`, `48h`, `3d`, `5d`, `7d` or `10d`.

`GET /v1/data?dataset=risk&county=Travis&state=TX&window=10d&summary=true&sandbox=true`

### `daily`: the day's digest

The day's forecast, county by county. Add `rank=new_leads` or `rank=unique_addresses` with `limit` for the counties at the top, or name a `state` and `county`. **Without those you get, and pay for, every county in the digest.**

`GET /v1/data?dataset=daily&county=Travis&state=TX&sandbox=true`

### `wildfire`: counties at wildfire risk

One record for each county at risk in a state in the coming days. It needs `state`, and it returns every county at risk there. It is for the county, not an address. No counties is a normal answer in a quiet spell.

`GET /v1/data?dataset=wildfire&state=TX&sandbox=true`

## Lists of addresses

### `risk`: addresses in the path of a storm

Each address in a storm's forecast path, with the kind of storm, the forecast time and a risk label. Nine kinds of storm by address: tornado, hail, wind, flash flood, heavy rain, winter, ice, coastal surge and hurricane. Wildfire is by county: use `wildfire`.

`GET /v1/data?dataset=risk&county=Travis&state=TX&window=10d&limit=10&sandbox=true`

For one kind of storm, use its own list, such as `hail_forecast`, `wind_forecast` or `tornado_forecast`.

### `storms`: addresses near a recent storm

Each address with a storm reported or detected by radar nearby in the last 365 days, with the kind of storm, the time, the size where one was measured, and the distance.

`GET /v1/data?dataset=storms&county=Travis&state=TX&limit=10&sandbox=true`

For one kind of storm, use its own list, such as `hail_leads`, `wind_leads` or `tornado_leads`.

### `facilities` and `at_risk`: places in the path

`facilities` lists schools, hospitals and other facilities in an active forecast. It needs `county` and `state`. `at_risk` lists schools or businesses (`kind=schools` or `kind=businesses`) and how the chance has changed since the last forecast. It needs at least a `state`.

`GET /v1/data?dataset=facilities&county=Travis&state=TX&limit=10&sandbox=true`

`GET /v1/data?dataset=at_risk&county=Travis&state=TX&kind=schools&limit=1&sandbox=true`

**On `risk`, `storms` and `facilities`, set `limit`.** Without it, `limit` defaults to 2,000 records on a paid pull (the free sample returns up to 10 records). On `at_risk`, `limit` counts for each kind of storm and each time band, so add `peril=` and `kind=` and look at the count first. `daily` and `wildfire` are above.

## Many places at once

Two calls take up to 500 points each, sent as JSON.

- `POST /v1/weather/batch`: the weather now at each point.
- `POST /v1/portfolio/risk`: the storm grade of the county each point sits in. It is the county's grade, not the address's.

```json
{"locations": [{"lat": 30.27, "lon": -97.74, "label": "your own name for it"}], "window": "24h"}
```

## Where we have data

`GET /v1/data?dataset=coverage&state=TX` lists the counties with data on file. A county on the list has data. It does not mean a storm happened there.
