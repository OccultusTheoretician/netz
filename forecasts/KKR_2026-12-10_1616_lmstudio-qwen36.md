**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 101616Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-10_1615.md · forecaster: lmstudio/qwen36 · 8 accepted / 2 rejected by validation gate · 5 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261210-01 | 90% | 2026-12-26 | cyber | The CISA KEV catalog carries a date-added value for a new CVE between 2026-12-17 and 2026-12-24. | A new CVE appears in the CISA KEV catalog with a date-added value falling within the event window. |
| KKR-20261210-02 | 85% | 2026-12-26 | military_conflict | A Russian missile or drone strike hits a populated area in Ukraine between 2026-12-17 and 2026-12-24. | At least one missile or drone strike hits a populated area in Ukraine, confirmed by two independent wire services. |
| KKR-20261210-03 | 25% | 2026-12-26 | political | Israel's parliament passes a vote of no confidence in Prime Minister Netanyahu between 2026-12-17 and 2026-12-24. | The Knesset passes a motion of no confidence against Prime Minister Netanyahu, confirmed by two independent wire services. |
| KKR-20261210-04 | 30% | 2026-12-26 | disaster | An earthquake with magnitude 5.0 or greater occurs in California between 2026-12-17 and 2026-12-24. | The USGS catalog records an earthquake of magnitude 5.0 or greater in California with an event time within the event window. |
| KKR-20261210-05 | 20% | 2026-12-26 | cyber | A major cyberattack causes an outage of AWS or Azure services for over 4 hours between 2026-12-17 and 2026-12-24. | Two independent wire services report a major cyberattack causing an outage of AWS or Azure services for over 4 hours during the event window. |
| KKR-20261210-06 | 20% | 2026-12-28 | economics | The 10-year US Treasury yield closes above 5.20 percent on any weekday between 2026-12-17 and 2026-12-24. | The closing yield of the 10-year US Treasury note is strictly greater than 5.20 percent on any weekday within the event window. |
| KKR-20261210-07 | 15% | 2026-12-26 | military_conflict | A ceasefire or major offensive operation begins in Ukraine between 2026-12-17 and 2026-12-24. | Two independent wire services report a ceasefire or major offensive operation begins in Ukraine during the event window. |
| KKR-20261210-08 | 40% | 2026-12-26 | cyber | A new CVE is added to the CISA KEV catalog for an actively exploited vulnerability affecting Microsoft Windows between 2026-12-17 and 2026-12-24. | A new CVE appears in the CISA KEV catalog with a date-added value falling within the event window, affecting Microsoft Windows. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "The S&P 500 index closes below 6,800.00 on any weekday between 2026-12-17 and 2026-12-24." → REJECTED: resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "The FBI Director Kash Patel makes an unannounced visit to Iran between 2026-12-17 and 2026-12-24." → REJECTED: cited items name Russian Federation, United States; the claim is about Iran, Islamic Republic of — not one cited item concerns the geography of this claim, so the declared prior is a prior about somewhere else

## III. LEDGER STANDING

6217 issued all-time across 23 forecaster arms · 2833 open (1397 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36`:** 365 issued · 253 open · 106 resolved · 34 hits / 72 misses · **Brier 0.186** against its own base rate 32.1% (climatological 0.218) · **skill +0.147**.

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
| lmstudio/qwen36-realist | 351 | 213 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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