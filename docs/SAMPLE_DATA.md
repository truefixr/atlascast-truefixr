# Sample answers

Real answers from the free sample, read on December 11, 2026 and shortened. Run any of them yourself to see today's.

These use the sample point, lat 30.2747, lon -97.7404. The sample street address lands about three quarters of a mile away, so its counts differ a little.

**Read before the numbers:** the largest hail below is a radar estimate, not a size someone measured on the ground. Radar sizes run high. The report for that day labels each line, and the summary does not, so check `hail_history` for the date before quoting a size.

## A property's storm record in short

`GET https://data.truefixr.com/v1/data?dataset=hazard_score&lat=30.2747&lon=-97.7404&sandbox=true`

```json
{
  "radius_mi": 5.0,
  "report_period": "2003-01-01 to present",
  "by_peril": {
    "hail": {
      "event_count": 317,
      "significant_event_count": 270,
      "significant_threshold": 0.75,
      "significant_threshold_unit": "in",
      "most_recent_event_date": "2026-08-28",
      "years_since_last_event": 0.29,
      "most_severe": {
        "date": "2025-05-29",
        "size": 5.11,
        "unit": "in",
        "distance_mi": 1.67
      }
    },
    "wind": {
      "event_count": 107,
      "significant_event_count": 61,
      "significant_threshold": 50.0,
      "significant_threshold_unit": "mph",
      "most_recent_event_date": "2026-05-20",
      "years_since_last_event": 0.56,
      "most_severe": {
        "date": "2025-05-28",
        "size": 74.0,
        "unit": "mph",
        "distance_mi": 2.44
      }
    },
    "tornado": {
      "event_count": 0
    }
  },
  "reference_id": "TFX-202612-463D321C"
}
```

## One week of hail at the same property

`GET https://data.truefixr.com/v1/data?dataset=hail_history&lat=30.2747&lon=-97.7404&date_of_loss=2025-05-28&max_lines=10&sandbox=true`

The report comes back in `report_markdown`. This is its hail section:

**Hail Events (4 on file, within radius)**

| Date | Est. Hail Size | Method | Distance | County | Record type |
|---|---|---|---|---|---|
| 2025-05-29 | 5.11 in | Radar Estimated | 1.67 mi | Not Reported | Radar-detected |
| 2025-05-28 | 1.00 in | Method Not Reported | 4.35 mi | Travis | Reported |
| 2025-05-28 | 1.00 in | Method Not Reported | 4.35 mi | TRAVIS | Reported |
| 2025-05-28 | 1.76 in | Radar Estimated | 4.87 mi | Not Reported | Radar-detected |

## The weather there now

`GET https://data.truefixr.com/v1/data?dataset=weather&lat=30.2747&lon=-97.7404&sandbox=true`

```json
{
  "valid_time": "2026-12-11T18:00:00+00:00",
  "temperature_f": 64.5406,
  "humidity_pct": 28.7,
  "wind_speed_mph": 10.23,
  "wind_gust_mph": 18.5383,
  "alerts": [],
  "nowcast": {
    "raining_now": false,
    "observed_at": "2026-12-11T18:24:03+00:00"
  }
}
```

## The county's storm grade

`GET https://data.truefixr.com/v1/data?dataset=risk&county=Travis&state=TX&window=10d&summary=true&sandbox=true`

```json
{
  "county": "Travis",
  "state": "TX",
  "window": "10d",
  "grade": "A",
  "grade_label": "Low risk",
  "grade_scope": "county",
  "grade_note": "County-level grade for the whole county. It is not a rating or forecast for any one address.",
  "generated": "2026-12-11T15:30:46.862263Z"
}
```

## Lists of addresses

Lists hold street addresses, so none is printed here. Each record in `risk` has the address and its county, the kind of storm, the forecast time and a risk label. Each record in `storms` has the address and its county, the kind of storm, the time, the size where one was measured, and the distance.
