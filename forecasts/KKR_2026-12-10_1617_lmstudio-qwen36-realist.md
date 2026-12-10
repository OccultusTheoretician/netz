**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 101617Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-10_1615.md · forecaster: lmstudio/qwen36-realist · 8 accepted / 0 rejected by validation gate · 6 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261210-09 | 85% | 2026-12-26 | cyber | The CISA KEV catalog carries a date-added value for a new critical zero-day vulnerability between 2026-12-17 and 2026-12-24. | A new CVE with CVSS base score of 9.0 or higher is added to the CISA Known Exploited Vulnerabilities catalog with a date-added value falling within the window. |
| KKR-20261210-10 | 25% | 2027-01-13 | economics | The S&P 500 index closes below 6,800.00 on any weekday between 2027-01-05 and 2027-01-12. | The official closing value of the S&P 500 index on a US trading day within the window is strictly less than 6,800.00. |
| KKR-20261210-11 | 30% | 2027-01-25 | political | The Knesset votes to approve a new Israeli government led by Gadi Eisenkot between 2027-01-15 and 2027-01-22. | Official Knesset records show a vote of confidence passing for a new government headed by Gadi Eisenkot within the window. |
| KKR-20261210-12 | 65% | 2027-02-10 | military_conflict | A Russian missile or drone strike hits a populated area in Kyiv or Chernihiv between 2027-02-01 and 2027-02-08. | At least one missile or drone strike is confirmed by two hostile sides to have impacted a populated area in Kyiv or Chernihiv within the window. |
| KKR-20261210-13 | 20% | 2027-03-10 | economics | Gold prices exceed 4,000.00 USD per ounce on any weekday between 2027-03-01 and 2027-03-08. | The spot price of gold exceeds 4,000.00 USD per ounce on a trading day within the window. |
| KKR-20261210-14 | 15% | 2027-04-10 | disaster_infrastructure | A major earthquake with magnitude 5.0 or greater strikes within 50 km of Tokyo, Japan between 2027-04-01 and 2027-04-08. | The USGS reports an earthquake with magnitude 5.0 or greater within 50 km of Tokyo, Japan with an origin time within the window. |
| KKR-20261210-15 | 10% | 2027-05-15 | political | The European Union formally suspends Ukraine funding talks for more than 30 days starting between 2027-05-01 and 2027-05-08. | Official EU records show Ukraine funding talks are suspended for a continuous period exceeding 30 days starting within the window. |
| KKR-20261210-16 | 10% | 2027-06-10 | economics | Nvidia stock closes below 100.00 USD on any weekday between 2027-06-01 and 2027-06-08. | The closing price of Nvidia stock is strictly less than 100.00 USD on a US trading day within the window. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

Nothing rejected — every projection cleared the gate.

## III. LEDGER STANDING

6225 issued all-time across 23 forecaster arms · 2841 open (1397 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-realist`:** 359 issued · 221 open · 136 resolved · 49 hits / 87 misses · **Brier 0.252** against its own base rate 36.0% (climatological 0.230) · **skill -0.094**.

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
| lmstudio/qwen36 | 365 | 253 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 348 | 232 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 359 | 221 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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