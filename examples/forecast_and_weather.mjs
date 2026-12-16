#!/usr/bin/env node
/**
 * Zero-dependency Node.js (>= 18) example for Atlas United live menu, weather, and 10-day outlook.
 * Reads dataset catalog dynamically from GET /v1/data (zero hardcoded prices) and runs two
 * keyless sandbox=true queries at no cost.
 */

const BASE_URL = "https://data.truefixr.com/v1/data";

async function getJson(params = {}) {
  const url = new URL(BASE_URL);
  for (const [k, v] of Object.entries(params)) {
    url.searchParams.set(k, String(v));
  }
  const res = await fetch(url, {
    method: "GET",
    headers: { Accept: "application/json", "User-Agent": "AtlasUnited-NodeExample/1.0" },
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} for ${url}`);
  }
  return res.json();
}

async function main() {
  const menu = await getJson();
  const datasets = Array.isArray(menu.datasets)
    ? menu.datasets.length
    : Object.keys(menu.datasets || {}).length;
  console.log(`Live menu reachable (HTTP 200) · datasets advertised: ${datasets || "menu loaded"}`);

  const weather = await getJson({
    dataset: "weather",
    lat: 30.2747,
    lon: -97.7404,
    sandbox: "true",
  });
  console.log(
    `Austin point weather · valid=${weather.valid_time} · temp=${weather.temperature_f} F · wind=${weather.wind_speed_mph} mph`
  );

  const countyGrade = await getJson({
    dataset: "risk",
    county: "Travis",
    state: "TX",
    window: "10d",
    summary: "true",
    sandbox: "true",
  });
  console.log(
    `Travis County 10-day grade · grade=${countyGrade.grade} (${countyGrade.grade_label}) · scope=${countyGrade.grade_scope}`
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
