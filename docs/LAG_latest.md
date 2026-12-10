# The forgetting curve - resolution lag (LAG-1016)

As of 2026-12-10. Ledger rows: 6230. Scored with a deadline and a resolved date: 3288. Open past deadline: 1397.

Lag = resolved_date minus deadline, in days. A row the desk forgets sits in the right-hand buckets. No pooled score is printed (RPAS 5.04: a Brier belongs to one forecaster); the lag table carries counts and hit share only, and Brier appears per arm below.

## Lag of scored rows

| bucket | rows | hit share |
|---|---|---|
| on-or-before deadline | 13 | 0.15 |
| 1-3 d | 386 | 0.53 |
| 4-7 d | 986 | 0.49 |
| 8-14 d | 495 | 0.51 |
| 15-30 d | 1089 | 0.45 |
| over 30 d | 319 | 0.37 |

Median lag 11 d; 90th percentile 30 d; max 87 d; share resolved on or before deadline 0.00.

## Lag by arm (scored rows)

| arm | rows | median lag d | over 14 d | Brier |
|---|---|---|---|---|
| control/baserate | 1058 | 11 | 467 | 0.288 |
| lmstudio/auto | 394 | 6 | 109 | 0.198 |
| manual/fable-5.1/unattested | 280 | 11 | 121 | 0.202 |
| manual/sonnet-5/unattested | 250 | 7 | 74 | 0.227 |
| manual/opus-5/unattested | 181 | 11 | 73 | 0.211 |
| lmstudio/realist | 164 | 12 | 77 | 0.276 |
| manual/sonnet-5.5/unattested | 163 | 18 | 110 | 0.203 |
| manual/fable-5/unattested | 148 | 10 | 55 | 0.220 |
| lmstudio/qwen36-realist | 136 | 13 | 65 | 0.252 |
| lmstudio/qwen36-abliterated | 116 | 16 | 71 | 0.272 |
| manual/opus-5.5/unattested | 112 | 15 | 60 | 0.186 |
| lmstudio/qwen36 | 106 | 18 | 75 | 0.186 |
| manual/opus-5 | 54 | 14 | 26 | 0.268 |
| manual/sonnet-5 | 42 | 7 | 6 | 0.257 |
| manual/fable | 29 | 4 | 3 | 0.175 |
| manual/fable-5 | 27 | 6 | 6 | 0.152 |
| control/trailing | 14 | 5 | 2 | 0.241 |

## Open rows past deadline (the queue the desk is forgetting)

| overdue age | rows | arms |
|---|---|---|
| 1-3 d | 177 | lmstudio/qwen36 45, lmstudio/qwen36-abliterated 29, control/baserate 22 |
| 4-7 d | 221 | control/baserate 91, manual/opus-5.5/unattested 26, manual/opus-5/unattested 25 |
| 8-14 d | 307 | control/baserate 74, lmstudio/qwen36-realist 48, manual/fable-5.1/unattested 39 |
| 15-30 d | 224 | control/baserate 64, lmstudio/qwen36-abliterated 31, lmstudio/qwen36-realist 26 |
| over 30 d | 468 | control/baserate 119, lmstudio/auto 87, lmstudio/realist 60 |

Ten oldest open rows:

- KKR-20260817-36 deadline 2026-08-26 (106 d) lmstudio/auto - Between 2026-08-21 and 2026-08-24, a drone strike will be reported in Dnipro with at least
- KKR-20260827-65 deadline 2026-09-07 (94 d) lmstudio/auto - Between 2026-08-27 and 2026-09-03, a confirmed political statement by Trump regarding Iran
- KKR-20260822-05 deadline 2026-09-08 (93 d) manual/sonnet-5/unattested - At the sentencing hearing scheduled for 2026-09-04 at Preston Crown Court, at least one of
- KKR-20260811-27 deadline 2026-09-10 (91 d) manual/sonnet-5/unattested - A US water or energy utility beyond those in items 33, 34, and 37 will publicly disclose a
- KKR-20260811-53 deadline 2026-09-10 (91 d) control/baserate - A US water or energy utility beyond those in items 33, 34, and 37 will publicly disclose a
- KKR-20260831-03 deadline 2026-09-14 (87 d) lmstudio/auto - Airstrikes on Gaza City, Gaza Strip, result in at least five confirmed civilian casualties
- KKR-20260727-03 deadline 2026-09-15 (86 d) kfk/halflife - Major General John W. Lubas will no longer be named as commanding officer of the 3rd Infan
- KKR-20260829-07 deadline 2026-09-17 (84 d) lmstudio/auto - A drone strike on Gaza City will be confirmed by Al Jazeera and BBC World between 2026-09-
- KKR-20260902-50 deadline 2026-09-18 (83 d) manual/fable-5/unattested - A major US grid operator among PJM, MISO, ERCOT, SPP, NYISO, ISO-NE, CAISO declares an Ene
- KKR-20260902-69 deadline 2026-09-18 (83 d) control/baserate - A major US grid operator among PJM, MISO, ERCOT, SPP, NYISO, ISO-NE, CAISO declares an Ene

Reading rule: compare each arm's over-14-day count with its row count; an arm whose late rows cluster is an arm whose claims the desk cannot look up, and that is a property of the claims, not of the lateness. Either way the queue table is the to-do list; the keys pass runs before each sitting and the overdue rows are the sitting.
