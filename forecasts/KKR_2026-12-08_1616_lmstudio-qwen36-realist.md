**NOTHING CLASSIFIED OR PRIVILEGED**

# KAOS KONTROL REPORT — 081616Z DEC 26

**KKR is the Kaos Kontrol Report** — the daily forecasting stage of the Prescient Desk. It reads the open-source collation, elicits falsifiable projections from a named forecaster arm, runs them through a mechanical gate that publishes its rejections with reasons, and seals what survives into the ledger before any outcome exists.

Window: this run · source: battle_report_2026-12-08_1614.md · forecaster: lmstudio/qwen36-realist · 6 accepted / 4 rejected by validation gate · 3 rated below 35% (base-rate discipline)

## I. VALIDATED PROJECTIONS

| id | p | deadline | domain | statement | resolves on |
|---|---|---|---|---|---|
| KKR-20261208-06 | 30% | 2026-12-28 | economics | WTI Crude closes below 78.00 USD on the NYMEX settlement between 2026-12-21 and 2026-12-25. | The NYMEX WTI Crude settlement price on any weekday between 2026-12-21 and 2026-12-25 is below 78.00 USD. |
| KKR-20261208-07 | 20% | 2026-12-24 | disaster | A forest fire notification is issued by GDACS for an event in Nigeria between 2026-12-15 and 2026-12-22. | A GDACS alert with eventtype WF and location Nigeria is published with a date between 2026-12-15 and 2026-12-22. |
| KKR-20261208-08 | 35% | 2027-02-08 | economics | The 10-year US Treasury yield closes above 5.10 percent on the Federal Reserve data release between 2027-02-01 and 2027-02-05. | The 10-year US Treasury yield closes above 5.10 percent on any weekday between 2027-02-01 and 2027-02-05. |
| KKR-20261208-09 | 15% | 2026-12-24 | cyber | A data breach affecting more than 1 million users is disclosed by an Australian entity between 2026-12-15 and 2026-12-22. | A public disclosure by an Australian entity of a data breach affecting more than 1 million users is published between 2026-12-15 and 2026-12-22. |
| KKR-20261208-10 | 40% | 2026-12-24 | cyber | A new CVE is added to the CISA KEV catalog for an exploited vulnerability in Microsoft Exchange Server between 2026-12-15 and 2026-12-22. | A new CVE for an exploited vulnerability in Microsoft Exchange Server is added to the CISA KEV catalog with a date between 2026-12-15 and 2026-12-22. |
| KKR-20261208-11 | 45% | 2027-04-08 | economics | The FTSE 100 index closes above 8,500 on the London Stock Exchange settlement between 2027-04-01 and 2027-04-05. | The FTSE 100 closing value on any weekday between 2027-04-01 and 2027-04-05 is above 8,500. |

## II. REJECTED BY THE GATE — AUDIT TRAIL

- "The CISA KEV catalog carries a date-added value for CVE-2026-145693 between 2026-12-08 and 2026-12-15." → REJECTED: the packet already decides this claim; a forecast must be open at seal -- the packet states CVE-2026-145693 dateAdded 2026-12-07, before the claimed window 2026-12-08..2026-12-15; dateAdded is single-valued and a fresh in-window value would require removal-and-relisting, which has no documented precedent (removals exist: CVE-2022-28958, removed 2023-12-01)
- "The S&P 500 index closes above 7,400 on the NYSE settlement between 2027-01-05 and 2027-01-09." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim; resolution names no source of record — a stranger must know exactly where to look on the deadline date
- "A kinetic strike involving drones or missiles is reported in the Kyiv region between 2026-12-20 and 2026-12-27." → REJECTED: cited items name South Sudan, Sudan; the claim is about zone:russia_ukraine — not one cited item concerns the geography of this claim, so the declared prior is a prior about somewhere else
- "A kinetic strike involving drones or missiles is reported in the Tehran region between 2027-03-01 and 2027-03-08." → REJECTED: cited items share no substantive vocabulary with the claim — a citation that does not support its entry makes the 4.02f priors unreadable and forces the keyed/keyless call to default; cite an item that grounds THIS claim

## III. LEDGER STANDING

6190 issued all-time across 23 forecaster arms · 2806 open (1316 past deadline — run `python kkr.py --resolve`). **No pooled score is published** — a Brier score belongs to one forecaster; an average across arms is nobody's record.

**This arm — `lmstudio/qwen36-realist`:** 344 issued · 206 open · 136 resolved · 49 hits / 87 misses · **Brier 0.252** against its own base rate 36.0% (climatological 0.230) · **skill -0.094**.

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
| lmstudio/qwen36 | 352 | 240 | 106 | 34 | 72 | 0.186 | 32.1% | 0.218 | +0.147 |
| lmstudio/qwen36-abliterated | 341 | 225 | 116 | 59 | 57 | 0.272 | 50.9% | 0.250 | -0.090 |
| lmstudio/qwen36-realist | 344 | 206 | 136 | 49 | 87 | 0.252 | 36.0% | 0.230 | -0.094 |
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