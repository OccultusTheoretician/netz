**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 021617Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-02_1613.md · forecaster: lmstudio/qwen36-abliterated · 7 accepted / 3 rejected by validation gate · 5 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261202-14 | 25% | 2027-01-25 | economics/markets | The S&P 500 closes below 7,200 at any point between 2027-01-15 and 2027-01-22 | The closing price of the S&P 500 index is strictly less than 7,200 on at least one trading day within the window. Reference: 7,412.95 on the packet date. |
| KKR-20261202-15 | 30% | 2027-02-11 | cyber | A new vulnerability rated 10.0 is added to the CISA KEV catalog between 2027-02-01 and 2027-02-08 | The CISA KEV catalog carries a date-added value between 2027-02-01 and 2027-02-08 for an entry with a CVSS score of 10.0. |
| KKR-20261202-16 | 35% | 2027-03-20 | disaster | The USGS records an earthquake of magnitude 6.0 or greater in Alaska between 2027-03-10 and 2027-03-17 | The USGS Significant Quakes catalog records an event with magnitude >= 6.0 and location in Alaska with a date between 2027-03-10 and 2027-03-17. |
| KKR-20261202-17 | 20% | 2027-04-11 | political | The Supreme Court issues a final opinion in the key assault weapons case between 2027-04-01 and 2027-04-08 | The Supreme Court releases a written opinion resolving the assault weapons case (identified by docket or subject) between 2027-04-01 and 2027-04-08. |
| KKR-20261202-18 | 40% | 2027-01-30 | military/conflict | Russia conducts a kinetic strike on a Ukrainian city between 2027-01-20 and 2027-01-27 | Two or more hostile sides report a kinetic strike (drone, missile, or artillery) targeting a named Ukrainian city between 2027-01-20 and 2027-01-27. |
| KKR-20261202-19 | 30% | 2027-02-25 | economics/markets | The 10Y Treasury Yield closes above 5.25 percent on at least one trading day between 2027-02-15 and 2027-02-22 | The closing value of the US 10-Year Treasury Yield is strictly greater than 5.25 percent on at least one trading day within the window. Reference: 5.06 on the packet date. |
| KKR-20261202-20 | 15% | 2027-04-20 | political | The UK sanctions Russia's Starlink competitor satellite system between 2027-04-10 and 2027-04-17 | The UK government officially sanctions the specific Russian satellite system identified as Starlink's competitor between 2027-04-10 and 2027-04-17. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "A new case of H5N1 bird flu is confirmed in a human in the US between 2027-03-15 and 2027-03-22" → REJECTED: resolution offers alternative VENUES joined by 'or' (…us health authority | or | wire…) — name ONE source of record or define the venue class; an adjudicator must not choose the venue after the fact; resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "A major US bank reports a quarterly profit decline of more than 10 percent compared to the prior quarter between 2027-01-25 and 2027-02-01" → REJECTED: resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "A cyberattack disrupts a major US utility's power grid between 2027-02-20 and 2027-02-27" → REJECTED: resolution names no source of record — a stranger must know exactly where to look on the deadline date

## III. LEDGER STANDING

6091 issued all-time across 23 forecaster arms · 2707 open (854 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-abliterated`:** 315 issued · 199 open · 116 resolved · 59 hits / 57 misses · **Brier 0.272** against its own base rate 50.9% (climatological 0.250) · **skill -0.090**.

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
| lmstudio/qwen36 | 319 | 207 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 315 | 199 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 304 | 166 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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