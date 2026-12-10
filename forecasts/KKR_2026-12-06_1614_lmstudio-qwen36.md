**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 061614Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-06_1613.md · forecaster: lmstudio/qwen36 · 6 accepted / 4 rejected by validation gate · 6 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261206-01 | 25% | 2026-12-22 | cyber | The CISA KEV catalog carries a date-added value between 2026-12-13 and 2026-12-20 for a vulnerability confirmed by OpenAI and Anthropic in item 17. | The CISA KEV catalog carries a date-added value between 2026-12-13 and 2026-12-20 for a vulnerability confirmed by OpenAI and Anthropic in item 17. |
| KKR-20261206-02 | 20% | 2027-02-09 | disaster | The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake in the Papua New Guinea region between 2027-02-01 and 2027-02-07. | The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake in the Papua New Guinea region between 2027-02-01 and 2027-02-07. |
| KKR-20261206-03 | 15% | 2027-04-09 | crime | A US federal court docket records an indictment of a senior Hamas official in Gaza between 2027-04-01 and 2027-04-07. | A US federal court docket records an indictment of a senior Hamas official in Gaza between 2027-04-01 and 2027-04-07. |
| KKR-20261206-04 | 10% | 2027-05-09 | disaster | The USGS Significant Quakes catalog records a magnitude 7.0 or greater earthquake in the Fiji region between 2027-05-01 and 2027-05-07. | The USGS Significant Quakes catalog records a magnitude 7.0 or greater earthquake in the Fiji region between 2027-05-01 and 2027-05-07. |
| KKR-20261206-05 | 25% | 2027-02-23 | disaster | The USGS Significant Quakes catalog records a magnitude 5.0 or greater earthquake in the Alaska region between 2027-02-15 and 2027-02-21. | The USGS Significant Quakes catalog records a magnitude 5.0 or greater earthquake in the Alaska region between 2027-02-15 and 2027-02-21. |
| KKR-20261206-06 | 15% | 2027-04-23 | disaster | The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake in the Mexico region between 2027-04-15 and 2027-04-21. | The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake in the Mexico region between 2027-04-15 and 2027-04-21. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "WTI Crude closes below 80.00 USD per barrel on a weekday between 2027-01-05 and 2027-01-09." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "The S&P 500 closes above 7,500.00 on a weekday between 2027-03-01 and 2027-03-05." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "Gold closes above 4,000.00 USD per ounce on a weekday between 2027-01-15 and 2027-01-19." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim
- "The Nasdaq closes above 25,000.00 on a weekday between 2027-03-15 and 2027-03-19." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim

## III. LEDGER STANDING

6144 issued all-time across 23 forecaster arms · 2760 open (1215 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36`:** 340 issued · 228 open · 106 resolved · 34 hits / 72 misses · **Brier 0.186** against its own base rate 32.1% (climatological 0.218) · **skill +0.147**.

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
| lmstudio/qwen36-abliterated | 329 | 213 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 322 | 184 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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