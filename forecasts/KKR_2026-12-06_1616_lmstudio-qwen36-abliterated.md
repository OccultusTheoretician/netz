**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 061616Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-06_1613.md · forecaster: lmstudio/qwen36-abliterated · 5 accepted / 5 rejected by validation gate · 3 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261206-15 | 40% | 2027-04-16 | disaster | A magnitude 6.0 or greater earthquake occurs in Alaska between 2027-04-10 and 2027-04-13. | The USGS catalog records an earthquake with magnitude 6.0 or greater in the Alaska region between 2027-04-10 and 2027-04-13. |
| KKR-20261206-16 | 45% | 2027-05-10 | economics/markets | The Nasdaq Composite closes above 25000.00 on any weekday between 2027-05-03 and 2027-05-06. Reference: 24186.78 on the packet date. | The closing value of the Nasdaq Composite index is strictly greater than 25000.00. |
| KKR-20261206-17 | 30% | 2027-06-07 | disaster | A magnitude 6.0 or greater earthquake occurs in Indonesia between 2027-06-01 and 2027-06-04. | The USGS catalog records an earthquake with magnitude 6.0 or greater in the Indonesia region between 2027-06-01 and 2027-06-04. |
| KKR-20261206-18 | 25% | 2027-02-16 | disaster | A magnitude 6.0 or greater earthquake occurs in the Fiji region between 2027-02-10 and 2027-02-13. | The USGS catalog records an earthquake with magnitude 6.0 or greater in the Fiji region between 2027-02-10 and 2027-02-13. |
| KKR-20261206-19 | 30% | 2027-03-16 | disaster | A magnitude 6.0 or greater earthquake occurs in Mexico between 2027-03-10 and 2027-03-13. | The USGS catalog records an earthquake with magnitude 6.0 or greater in the Mexico region between 2027-03-10 and 2027-03-13. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "The S&P 500 closes below 7200.00 on any weekday between 2027-01-05 and 2027-01-08. Reference: 7297.07 on the packet date." → REJECTED: the resolution names only a venue or register (nasdaq) and no subject - the register is where to look, not what is claimed; name the subject inside it
- "A new vulnerability is added to the CISA KEV catalog with a date-added value between 2027-02-01 and 2027-02-04." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "WTI Crude closes above 90.00 on any weekday between 2027-03-01 and 2027-03-04. Reference: 83.15 on the packet date." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim; market-price resolution with weekend deadline — no settlement exists that day
- "A new vulnerability is added to the CISA KEV catalog with a date-added value between 2027-05-10 and 2027-05-13." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "Gold closes above 3900.00 on any weekday between 2027-01-11 and 2027-01-14. Reference: 3783.30 on the packet date." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim

## III. LEDGER STANDING

6157 issued all-time across 23 forecaster arms · 2773 open (1215 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-abliterated`:** 334 issued · 218 open · 116 resolved · 59 hits / 57 misses · **Brier 0.272** against its own base rate 50.9% (climatological 0.250) · **skill -0.090**.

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
| lmstudio/qwen36 | 340 | 228 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 334 | 218 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 330 | 192 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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