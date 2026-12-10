**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 041616Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-04_1613.md · forecaster: lmstudio/qwen36-abliterated · 6 accepted / 4 rejected by validation gate · 3 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261204-10 | 25% | 2026-12-21 | economics | Brent crude closes below 80.00 USD per barrel on at least one trading day between 2026-12-11 and 2026-12-18 | Reference: 87.89 USD on the packet date. A script fetches the Brent crude settlement price and confirms it falls below 80.00 USD on at least one trading day between 2026-12-11 and 2026-12-18 |
| KKR-20261204-11 | 45% | 2026-12-21 | disaster | The USGS Significant Quakes catalog records an earthquake with magnitude 6.0 or higher between 2026-12-11 and 2026-12-18 | A script fetches the USGS Significant Quakes catalog and confirms at least one event with magnitude 6.0 or higher has a date between 2026-12-11 and 2026-12-18 |
| KKR-20261204-12 | 15% | 2026-12-21 | cyber | The Federal Register publishes a final rule banning hospitals from paying ransoms between 2026-12-11 and 2026-12-18 | A script fetches the Federal Register and confirms a final rule banning hospitals from paying ransoms has a publication date between 2026-12-11 and 2026-12-18 |
| KKR-20261204-13 | 30% | 2026-12-21 | military | A drone strike hits a civilian target in the Strait of Hormuz between 2026-12-11 and 2026-12-18 | Two wire services report a drone strike hitting a civilian target in the Strait of Hormuz between 2026-12-11 and 2026-12-18 |
| KKR-20261204-14 | 65% | 2026-12-21 | disaster | A forest fire notification is recorded in the GDACS Alerts catalog for Australia between 2026-12-11 and 2026-12-18 | A script fetches the GDACS Alerts catalog and confirms a forest fire notification for Australia has a date between 2026-12-11 and 2026-12-18 |
| KKR-20261204-15 | 75% | 2026-12-21 | disaster | The USGS Significant Quakes catalog records an earthquake with magnitude 5.0 or higher in California between 2026-12-11 and 2026-12-18 | A script fetches the USGS Significant Quakes catalog and confirms at least one event with magnitude 5.0 or higher in California has a date between 2026-12-11 and 2026-12-18 |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "The CISA KEV catalog carries a date-added value for CVE-2026-87887 between 2026-12-04 and 2026-12-11" → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim; the packet already decides this claim; a forecast must be open at seal -- the packet states CVE-2026-87887 dateAdded 2026-12-03, before the claimed window 2026-12-04..2026-12-11; dateAdded is single-valued and a fresh in-window value would require removal-and-relisting, which has no documented precedent (removals exist: CVE-2022-28958, removed 2023-12-01)
- "The S&P 500 closes above 7,500 on at least one trading day between 2026-12-11 and 2026-12-18" → REJECTED: resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "The S&P 500 closes above 7,500 on at least one trading day between 2026-12-11 and 2026-12-18" → REJECTED: resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "A drone strike hits a civilian target in the Strait of Hormuz between 2026-12-11 and 2026-12-18" → REJECTED: DUPBATCH-1026 duplicate of an earlier row of this batch; not sealed twice

## III. LEDGER STANDING

6120 issued all-time across 23 forecaster arms · 2736 open (1111 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-abliterated`:** 325 issued · 209 open · 116 resolved · 59 hits / 57 misses · **Brier 0.272** against its own base rate 50.9% (climatological 0.250) · **skill -0.090**.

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
| lmstudio/qwen36 | 328 | 216 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 325 | 209 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 314 | 176 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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