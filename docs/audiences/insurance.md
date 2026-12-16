# Insurance

- **One property's past:** `hazard_score` gives the storm record in short. `history` gives every event on file as one report with a `reference_id`.
- **One day:** `date_of_loss` shows what was on record near the address around a date. It does not say a claim is supported or denied.
- **Historical analysis:** events near an address go back to 2003, and reported and radar-detected sizes are labelled, so you can choose which one to use.
- **What could come:** `risk` lists the addresses in a storm's forecast path. `POST /v1/portfolio/risk` gives the county grade for up to 500 places at once.

Using the data to decide whether a person can get insurance, to settle policies, or to show policyholders takes a separate agreement. [Ask us first](https://atlasunited.io/contact).

Storm records are near an address, not proof of damage to it. Forecasts say what could happen, not what will. See [how to read an answer](../METHODOLOGY.md).
