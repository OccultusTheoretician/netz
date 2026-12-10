**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 071616Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-07_1612.md · forecaster: lmstudio/qwen36-abliterated · 7 accepted / 3 rejected by validation gate · 4 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261207-16 | 25% | 2026-12-16 | cyber | The CISA KEV catalog records a date-added value for CVE-2026-145693 between 2026-12-07 and 2026-12-14. | The CISA KEV catalog carries a date-added value for CVE-2026-145693 between 2026-12-07 and 2026-12-14. |
| KKR-20261207-17 | 65% | 2026-12-16 | political | Gadi Eisenkot is confirmed as Prime Minister of Israel by 2026-12-14. | Gadi Eisenkot is confirmed as Prime Minister of Israel by 2026-12-14. |
| KKR-20261207-18 | 20% | 2026-12-23 | disaster | A USGS Significant Quake with magnitude 4.0 or higher occurs in California between 2026-12-14 and 2026-12-21. | The USGS Significant Quakes catalog records an event with magnitude 4.0 or higher in California between 2026-12-14 and 2026-12-21. |
| KKR-20261207-19 | 40% | 2026-12-23 | political | The US Supreme Court hears oral arguments on the trans youth protection challenge between 2026-12-14 and 2026-12-21. | The US Supreme Court hears oral arguments on the trans youth protection challenge between 2026-12-14 and 2026-12-21. |
| KKR-20261207-20 | 25% | 2026-12-23 | economics | The S&P 500 closes below 7,100 on at least one trading day between 2026-12-14 and 2026-12-21. | The S&P 500 closes below 7,100 on at least one trading day between 2026-12-14 and 2026-12-21. Reference: 7,225.64 on the packet date. |
| KKR-20261207-21 | 15% | 2026-12-23 | disaster | A USGS Significant Quake with magnitude 5.0 or higher occurs in Alaska between 2026-12-14 and 2026-12-21. | The USGS Significant Quakes catalog records an event with magnitude 5.0 or higher in Alaska between 2026-12-14 and 2026-12-21. |
| KKR-20261207-22 | 70% | 2026-12-16 | military | The UK provides Storm Shadow missiles to Ukraine by 2026-12-14. | The UK provides Storm Shadow missiles to Ukraine by 2026-12-14. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "WTI Crude closes above 85.00 USD per barrel on at least one trading day between 2026-12-14 and 2026-12-21." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "Nvidia files its 10-Q report with the SEC after 2026-12-14." → REJECTED: single-day resolution window for an unscheduled event — the row requires this to occur on 2026-12-14 exactly. Price a day, not a window: widen the window or state why the date is fixed
- "A Russian drone strike hits a populated area in Ukraine between 2026-12-14 and 2026-12-21." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim

## III. LEDGER STANDING

6179 issued all-time across 23 forecaster arms · 2795 open (1220 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-abliterated`:** 341 issued · 225 open · 116 resolved · 59 hits / 57 misses · **Brier 0.272** against its own base rate 50.9% (climatological 0.250) · **skill -0.090**.

*96 projection(s) voided — terminated as unadjudicable, never edited; each is itemised with its reason in [the ledger](ledger.html).*

**STANDING BY ARM** — segregated per RPAS 5.04; no pooled figure exists.

| forecaster arm | issued | open | resolved | hits | misses | Brier | base rate | climatological | skill |
|---|---|---|---|---|---|---|---|---|---|
| control/baserate | 1788 | 698 | 1058 | 541 | 517 | 0.288 | 51.1% | 0.250 | -0.152 |
| control/trailing | 227 | 213 | 14 | 12 | 2 | 0.241 | 85.7% | 0.122 | -0.972 |
| fogsim/scenario | 1 | 1 | 0 | — | — | not computed | — | — | — |
| kfk/halflife | 10 | 1 | 9 | 0 | 9 | 0.250 | 0.0% | 0.000 | — |
| lmstudio/auto[post-verbot] | 20 | 6 | 14 | 1 | 13 | 0.120 | 7.1% | 0.066 | -0.807 |
| lmstudio/auto[post-window] | 470 | 131 | 329 | 88 | 241 | 0.201 | 26.7% | 0.196 | -0.024 |
| lmstudio/auto[pre-verbot] | 60 | 1 | 51 | 13 | 38 | 0.206 | 25.5% | 0.190 | -0.087 |
| lmstudio/qwen36 | 347 | 235 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 341 | 225 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 338 | 200 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
| lmstudio/realist | 249 | 83 | 164 | 75 | 89 | 0.276 | 45.7% | 0.248 | -0.114 |
| manual/fable | 45 | 16 | 29 | 15 | 14 | 0.175 | 51.7% | 0.250 | +0.299 |
| manual/fable-5 | 38 | 11 | 27 | 15 | 12 | 0.152 | 55.6% | 0.247 | +0.383 |
| manual/fable-5.1/unattested | 535 | 247 | 280 | 129 | 151 | 0.202 | 46.1% | 0.248 | +0.188 |
| manual/fable-5.2/unattested | 29 | 26 | 3 | 2 | 1 | 0.158 | 66.7% | 0.222 | +0.291 |
| manual/fable-5/unattested | 258 | 101 | 148 | 97 | 51 | 0.220 | 65.5% | 0.226 | +0.028 |
| manual/opus-5 | 74 | 20 | 54 | 29 | 25 | 0.268 | 53.7% | 0.249 | -0.078 |
| manual/opus-5.5/unattested | 404 | 292 | 112 | 60 | 52 | 0.186 | 53.6% | 0.249 | +0.251 |
| manual/opus-5/unattested | 326 | 135 | 181 | 116 | 65 | 0.211 | 64.1% | 0.230 | +0.082 |
| manual/sonnet-5 | 45 | 2 | 42 | 23 | 19 | 0.257 | 54.8% | 0.248 | -0.036 |
| manual/sonnet-5.5/unattested | 222 | 59 | 163 | 76 | 87 | 0.203 | 46.6% | 0.249 | +0.184 |
| manual/sonnet-5/unattested | 342 | 87 | 250 | 113 | 137 | 0.227 | 45.2% | 0.248 | +0.084 |
| operator/human | 10 | 5 | 2 | 1 | 1 | 0.186 | 50.0% | 0.250 | +0.255 |


Full ledger: ledger.html (paged viewer) · ledger_full.html (complete static table) · ledger.json (the record)

---
**NOTHING CLASSIFIED OR PRIVILEGED** · *the gate is mechanical; the ledger is permanent; the system gets scored, not the operator.*