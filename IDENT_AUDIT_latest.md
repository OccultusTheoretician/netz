# IDENTIFIER GROUNDEDNESS AUDIT

Generated 2026-12-10T21:20:01Z · 174 report(s)

Identifiers appearing in machine-drafted synthesis prose are tested for format validity and for presence in the numbered record the synthesis summarises. An identifier the synthesis introduces on its own is unsourced by construction, and reads as more precise than the prose around it — which is why it goes unchecked.

## Result

- reports audited: **174**
- findings: **318**
> **Scope limitation.** `--packets` was not supplied, so UNSOURCED findings were tested against the published report only. The packet the forecaster arm actually read is excluded from the repository by `.gitignore` (`forecasts/kkr_packet_*.md`), and it carries article summaries the report's record lines omit. An UNSOURCED finding here means *not present in the published record* — it is not a claim that the identifier is invented. MALFORMED findings stand regardless of provenance.

  - MALFORMED: 5
  - UNSOURCED: 313
- distinct tokens: **218**

## Reached a sealed row

**190** sealed row(s) carry an identifier this audit flags. A sealed row is never edited; these are printed as findings.

| row | token | finding | arm | status | k/kl |
|---|---|---|---|---|---|
| `KKR-20260720-20` | `CVE-2026-6875` | UNSOURCED | lmstudio/auto | miss | keyless |
| `KKR-20260721-04` | `CVE-2026-60137` | UNSOURCED | lmstudio/auto | hit | keyed |
| `KKR-20260721-07` | `CVE-2026-6` | MALFORMED | lmstudio/auto | miss | keyless |
| `KKR-20260806-32` | `CVE-2026-63077` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260730-05` | `CVE-2026-20316` | UNSOURCED | manual/fable-5 | miss | keyless |
| `KKR-20260730-15` | `CVE-2026-20316` | UNSOURCED | manual/opus-5 | hit | keyed |
| `KKR-20260730-25` | `CVE-2026-20316` | UNSOURCED | manual/sonnet-5 | miss | keyed |
| `KKR-20260804-02` | `CVE-2026-18577` | UNSOURCED | lmstudio/auto | miss | keyless |
| `KKR-20260804-10` | `CVE-2026-18577` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260804-49` | `CVE-2026-18577` | UNSOURCED | lmstudio/auto | void | — |
| `KKR-20260804-59` | `CVE-2026-18577` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260804-64` | `CVE-2026-18577` | UNSOURCED | manual/sonnet-5/unattested | hit | keyed |
| `KKR-20260804-59` | `CVE-2026-18556` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260805-01` | `CVE-2026-9198` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260808-22` | `CVE-2026-8037` | UNSOURCED | manual/sonnet-5 | miss | keyed |
| `KKR-20260813-32` | `CVE-2026-55040` | UNSOURCED | manual/sonnet-5/unattested | hit | keyed |
| `KKR-20260813-36` | `CVE-2026-55040` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260827-01` | `CVE-2026-55040` | UNSOURCED | manual/fable-5/unattested | miss | keyed |
| `KKR-20260827-23` | `CVE-2026-55040` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260812-02` | `CVE-2026-20349` | UNSOURCED | lmstudio/auto | hit | keyed |
| `KKR-20260817-69` | `CVE-2026-59310` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260817-72` | `CVE-2026-59310` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260817-29` | `CVE-2025-62593` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260817-31` | `CVE-2025-62593` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260818-04` | `CVE-2025-62593` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260820-18` | `CVE-2026-73570` | UNSOURCED | manual/sonnet-5/unattested | hit | keyed |
| `KKR-20260825-11` | `CVE-2026-73570` | UNSOURCED | manual/fable-5/unattested | miss | keyed |
| `KKR-20260827-47` | `CVE-2026-73570` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260822-10` | `CVE-2026-69836` | UNSOURCED | manual/fable-5/unattested | miss | keyed |
| `KKR-20260827-63` | `CVE-2021-23758` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260827-78` | `CVE-2026-8452` | UNSOURCED | manual/sonnet-5/unattested | miss | keyed |
| `KKR-20260827-101` | `CVE-2026-8452` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260829-43` | `CVE-2026-81578` | UNSOURCED | manual/sonnet-5/unattested | miss | keyed |
| `KKR-20260829-49` | `CVE-2026-81578` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260829-62` | `CVE-2026-81578` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260829-68` | `CVE-2026-81578` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260901-13` | `CVE-2026-81578` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260911-61` | `CVE-2026-81578` | UNSOURCED | manual/opus-5/unattested | open | keyless |
| `KKR-20260911-68` | `CVE-2026-81578` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20260829-43` | `CVE-2026-82078` | UNSOURCED | manual/sonnet-5/unattested | miss | keyed |
| `KKR-20260829-49` | `CVE-2026-82078` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260829-62` | `CVE-2026-82078` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260829-68` | `CVE-2026-82078` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260911-61` | `CVE-2026-82078` | UNSOURCED | manual/opus-5/unattested | open | keyless |
| `KKR-20260911-68` | `CVE-2026-82078` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20260903-22` | `CVE-2026-9586` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260903-20` | `CVE-2026-48710` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260903-15` | `CVE-2026-83548` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260904-19` | `CVE-2026-85046` | UNSOURCED | manual/sonnet-5/unattested | miss | keyed |
| `KKR-20260904-22` | `CVE-2026-85046` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260904-49` | `CVE-2026-85046` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260904-52` | `CVE-2026-85046` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260905-10` | `CVE-2026-85046` | UNSOURCED | lmstudio/realist | hit | keyed |
| `KKR-20260906-11` | `CVE-2026-19490` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260906-25` | `CVE-2026-19490` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260906-38` | `CVE-2026-19490` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260906-52` | `CVE-2026-19490` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260927-29` | `CVE-2026-19490` | UNSOURCED | manual/opus-5.5/unattested | hit | keyless |
| `KKR-20260927-36` | `CVE-2026-19490` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260908-16` | `CVE-2026-75650` | UNSOURCED | manual/sonnet-5/unattested | hit | keyed |
| `KKR-20260908-21` | `CVE-2026-75650` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260908-26` | `CVE-2026-75650` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260908-31` | `CVE-2026-75650` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260907-22` | `CVE-2026-86218` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260907-50` | `CVE-2026-86218` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260909-20` | `CVE-2026-87491` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260909-28` | `CVE-2026-87491` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260911-12` | `CVE-2026-67277` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20260910-03` | `CVE-2026-20079` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260911-33` | `CVE-2026-85706` | UNSOURCED | manual/fable-5.1/unattested | miss | keyless |
| `KKR-20260911-40` | `CVE-2026-85706` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260911-60` | `CVE-2026-85706` | UNSOURCED | manual/opus-5/unattested | hit | keyless |
| `KKR-20260911-67` | `CVE-2026-85706` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260910-62` | `CVE-2026-85102` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260910-68` | `CVE-2026-85102` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260912-28` | `CVE-2026-85102` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260912-35` | `CVE-2026-85102` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260910-62` | `CVE-2026-85103` | UNSOURCED | manual/opus-5/unattested | hit | keyed |
| `KKR-20260910-68` | `CVE-2026-85103` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260912-28` | `CVE-2026-85103` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20260912-35` | `CVE-2026-85103` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260913-29` | `CVE-2026-51990` | UNSOURCED | manual/fable-5.1/unattested | miss | keyed |
| `KKR-20260913-37` | `CVE-2026-51990` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260915-03` | `CVE-2026-76461` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260915-09` | `CVE-2026-76461` | UNSOURCED | lmstudio/realist | hit | keyed |
| `KKR-20260915-21` | `CVE-2026-76461` | UNSOURCED | manual/fable-5/unattested | open | — |
| `KKR-20260915-30` | `CVE-2026-76461` | UNSOURCED | control/baserate | open | — |
| `KKR-20260916-01` | `CVE-2026-58704` | UNSOURCED | lmstudio/auto | hit | keyed |
| `KKR-20260916-08` | `CVE-2026-58704` | UNSOURCED | lmstudio/realist | miss | keyed |
| `KKR-20260918-03` | `CVE-2025-39964` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260918-10` | `CVE-2025-39964` | UNSOURCED | lmstudio/realist | hit | keyed |
| `KKR-20260919-07` | `CVE-2025-39964` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20260919-04` | `CVE-2026-53266` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20260919-09` | `CVE-2026-53266` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20260923-03` | `CVE-2026-94127` | UNSOURCED | lmstudio/auto | hit | keyed |
| `KKR-20260923-09` | `CVE-2026-94127` | UNSOURCED | lmstudio/realist | hit | keyed |
| `KKR-20260924-27` | `CVE-2026-48842` | UNSOURCED | manual/opus-5.5/unattested | miss | keyed |
| `KKR-20260924-37` | `CVE-2026-48842` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260925-12` | `CVE-2026-48842` | UNSOURCED | manual/fable-5.1/unattested | miss | keyed |
| `KKR-20260925-21` | `CVE-2026-48842` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260925-25` | `CVE-2026-48842` | UNSOURCED | manual/opus-5.5/unattested | miss | keyed |
| `KKR-20260925-33` | `CVE-2026-48842` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260924-03` | `CVE-2026-87902` | UNSOURCED | lmstudio/realist | miss | keyed |
| `KKR-20260924-26` | `CVE-2026-87902` | UNSOURCED | manual/opus-5.5/unattested | hit | keyed |
| `KKR-20260924-36` | `CVE-2026-87902` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20260923-13` | `CVE-2026-35273` | UNSOURCED | manual/fable-5.1/unattested | miss | keyless |
| `KKR-20260923-22` | `CVE-2026-35273` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20260928-08` | `CVE-2026-88772` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20260930-17` | `CVE-2026-88772` | UNSOURCED | manual/fable-5.1/unattested | open | keyless |
| `KKR-20260930-25` | `CVE-2026-88772` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20260928-08` | `CVE-2026-88771` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20260930-17` | `CVE-2026-88771` | UNSOURCED | manual/fable-5.1/unattested | open | keyless |
| `KKR-20260930-25` | `CVE-2026-88771` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20260929-01` | `CVE-2026-86950` | UNSOURCED | lmstudio/auto | hit | keyed |
| `KKR-20260929-08` | `CVE-2026-86950` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20261001-11` | `CVE-2026-76504` | UNSOURCED | lmstudio/realist | hit | keyed |
| `KKR-20261001-34` | `CVE-2026-102490` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261001-41` | `CVE-2026-102490` | UNSOURCED | control/baserate | open | — |
| `KKR-20261001-34` | `CVE-2026-102489` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261001-41` | `CVE-2026-102489` | UNSOURCED | control/baserate | open | — |
| `KKR-20261003-04` | `CVE-2026-102489` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20261002-18` | `CVE-2026-63688` | UNSOURCED | manual/fable-5.1/unattested | open | — |
| `KKR-20261002-22` | `CVE-2026-63688` | UNSOURCED | control/baserate | open | — |
| `KKR-20261002-23` | `CVE-2026-63688` | UNSOURCED | manual/opus-5.5/unattested | open | keyless |
| `KKR-20261002-30` | `CVE-2026-63688` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20261002-41` | `CVE-2026-63688` | UNSOURCED | manual/sonnet-5.5/unattested | miss | keyless |
| `KKR-20261002-49` | `CVE-2026-63688` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261003-33` | `CVE-2026-63688` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261003-40` | `CVE-2026-63688` | UNSOURCED | control/baserate | open | — |
| `KKR-20261005-59` | `CVE-2026-61500` | UNSOURCED | manual/opus-5.5/unattested | open | keyed |
| `KKR-20261005-67` | `CVE-2026-61500` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20261006-28` | `CVE-2026-61500` | UNSOURCED | manual/fable-5.1/unattested | miss | keyless |
| `KKR-20261006-36` | `CVE-2026-61500` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261006-62` | `CVE-2026-61500` | UNSOURCED | manual/opus-5.5/unattested | open | keyless |
| `KKR-20261006-70` | `CVE-2026-61500` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20261006-29` | `CVE-2026-21589` | UNSOURCED | manual/fable-5.1/unattested | hit | keyless |
| `KKR-20261006-37` | `CVE-2026-21589` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261009-04` | `CVE-2016-3081` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20261009-06` | `CVE-2016-3081` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20261008-39` | `CVE-2026-102255` | UNSOURCED | manual/fable-5.1/unattested | miss | keyless |
| `KKR-20261008-49` | `CVE-2026-102255` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261009-27` | `CVE-2026-102255` | UNSOURCED | manual/fable-5.1/unattested | miss | keyed |
| `KKR-20261009-36` | `CVE-2026-102255` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261009-44` | `CVE-2026-102255` | UNSOURCED | manual/sonnet-5.5/unattested | miss | keyed |
| `KKR-20261009-52` | `CVE-2026-102255` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261012-32` | `CVE-2026-102255` | UNSOURCED | manual/fable-5.1/unattested | miss | keyed |
| `KKR-20261012-40` | `CVE-2026-102255` | UNSOURCED | control/baserate | miss | keyed |
| `KKR-20261013-06` | `CVE-2026-104935` | UNSOURCED | lmstudio/auto | open | keyed |
| `KKR-20261014-03` | `CVE-2026-104935` | UNSOURCED | lmstudio/auto | miss | keyed |
| `KKR-20261021-28` | `CVE-2026-109618` | UNSOURCED | manual/opus-5.5/unattested | hit | keyless |
| `KKR-20261021-36` | `CVE-2026-109618` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261023-96` | `CVE-2026-109618` | UNSOURCED | manual/opus-5.5/unattested | hit | keyed |
| `KKR-20261023-102` | `CVE-2026-109618` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261023-112` | `CVE-2026-109618` | UNSOURCED | manual/sonnet-5.5/unattested | hit | keyed |
| `KKR-20261023-121` | `CVE-2026-109618` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261026-27` | `CVE-2026-109618` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20261026-37` | `CVE-2026-109618` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261026-48` | `CVE-2026-109618` | UNSOURCED | manual/opus-5.5/unattested | hit | keyed |
| `KKR-20261026-57` | `CVE-2026-109618` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261027-21` | `CVE-2026-109618` | UNSOURCED | manual/fable-5.1/unattested | open | keyed |
| `KKR-20261027-29` | `CVE-2026-109618` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20261021-28` | `CVE-2026-109619` | UNSOURCED | manual/opus-5.5/unattested | hit | keyless |
| `KKR-20261021-36` | `CVE-2026-109619` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261023-96` | `CVE-2026-109619` | UNSOURCED | manual/opus-5.5/unattested | hit | keyed |
| `KKR-20261023-102` | `CVE-2026-109619` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261023-112` | `CVE-2026-109619` | UNSOURCED | manual/sonnet-5.5/unattested | hit | keyed |
| `KKR-20261023-121` | `CVE-2026-109619` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261026-27` | `CVE-2026-109619` | UNSOURCED | manual/fable-5.1/unattested | hit | keyed |
| `KKR-20261026-37` | `CVE-2026-109619` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261026-48` | `CVE-2026-109619` | UNSOURCED | manual/opus-5.5/unattested | hit | keyed |
| `KKR-20261026-57` | `CVE-2026-109619` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261027-21` | `CVE-2026-109619` | UNSOURCED | manual/fable-5.1/unattested | open | keyed |
| `KKR-20261027-29` | `CVE-2026-109619` | UNSOURCED | control/baserate | open | keyed |
| `KKR-20261023-111` | `CVE-2026-114625` | UNSOURCED | manual/sonnet-5.5/unattested | hit | keyed |
| `KKR-20261023-120` | `CVE-2026-114625` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261024-06` | `CVE-2026-110447` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20261024-08` | `CVE-2026-110447` | UNSOURCED | lmstudio/realist | open | keyed |
| `KKR-20261012-33` | `CVE-2026-97229` | UNSOURCED | manual/fable-5.1/unattested | hit | keyless |
| `KKR-20261012-41` | `CVE-2026-97229` | UNSOURCED | control/baserate | hit | keyed |
| `KKR-20261031-07` | `CVE-2026-118527` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261031-15` | `CVE-2026-118527` | UNSOURCED | control/trailing | open | — |
| `KKR-20261031-07` | `CVE-2026-111357` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261031-15` | `CVE-2026-111357` | UNSOURCED | control/trailing | open | — |
| `KKR-20261108-13` | `CVE-2026-19868` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261108-26` | `CVE-2026-19868` | UNSOURCED | control/trailing | open | — |
| `KKR-20261106-35` | `CVE-2026-123158` | UNSOURCED | manual/opus-5.5/unattested | open | — |
| `KKR-20261106-41` | `CVE-2026-123158` | UNSOURCED | control/trailing | open | — |
| `KKR-20261207-01` | `CVE-2026-145693` | UNSOURCED | lmstudio/qwen36 | open | — |
| `KKR-20261207-08` | `CVE-2026-145693` | UNSOURCED | lmstudio/qwen36-realist | open | keyed |
| `KKR-20261207-16` | `CVE-2026-145693` | UNSOURCED | lmstudio/qwen36-abliterated | open | keyed |

## Every finding

| report | token | finding |
|---|---|---|
| battle_report_2026-07-20_1923.md | `CVE-2026-6875` | UNSOURCED |
| battle_report_2026-07-20_1923.md | `CVE-2026-42533` | UNSOURCED |
| battle_report_2026-07-20_2058.md | `CVE-2026-6875` | UNSOURCED |
| battle_report_2026-07-20_2058.md | `CVE-2026-14266` | UNSOURCED |
| battle_report_2026-07-20_2106.md | `CVE-2026-6875` | UNSOURCED |
| battle_report_2026-07-20_2106.md | `CVE-2026-14266` | UNSOURCED |
| battle_report_2026-07-20_2131.md | `CVE-2026-6875` | UNSOURCED |
| battle_report_2026-07-20_2131.md | `CVE-2026-14266` | UNSOURCED |
| battle_report_2026-07-20_2137.md | `CVE-2026-6875` | UNSOURCED |
| battle_report_2026-07-20_2137.md | `CVE-2026-14266` | UNSOURCED |
| battle_report_2026-07-21_1532.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-21_1532.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-21_1532.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-21_1532.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-21_1532.md | `CVE-2026-6` | MALFORMED |
| battle_report_2026-07-21_1548.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-21_1548.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-21_1548.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-21_1548.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-21_1548.md | `CVE-2026-50523` | UNSOURCED |
| battle_report_2026-07-21_1548.md | `CVE-2026-63` | MALFORMED |
| battle_report_2026-07-21_1548.md | `CVE-2026-6` | MALFORMED |
| battle_report_2026-07-22_0409.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-22_0409.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-22_0409.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-22_0409.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-22_0416.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-22_0416.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-22_0416.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-22_0416.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-22_1500.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-22_1500.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-22_1500.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-22_1500.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2026-60137` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2026-63030` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2026-0770` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2021-27137` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2026-29059` | UNSOURCED |
| battle_report_2026-07-22_1545.md | `CVE-2026-50522` | UNSOURCED |
| battle_report_2026-07-23_1500.md | `CVE-2026-16232` | UNSOURCED |
| battle_report_2026-07-23_1500.md | `CVE-2026-50522` | UNSOURCED |
| battle_report_2026-07-23_1503.md | `CVE-2026-16232` | UNSOURCED |
| battle_report_2026-07-23_1503.md | `CVE-2026-50522` | UNSOURCED |
| battle_report_2026-07-23_1503.md | `CVE-2026-64600` | UNSOURCED |
| battle_report_2026-07-28_0100.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0100.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0108.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0108.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0122.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0122.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0215.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0215.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0416.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0416.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0432.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0432.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_0458.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_0458.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_1502.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_1502.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_1502.md | `CVE-2026-53264` | UNSOURCED |
| battle_report_2026-07-28_1502.md | `CVE-2026-53921` | UNSOURCED |
| battle_report_2026-07-28_1529.md | `CVE-2025-68686` | UNSOURCED |
| battle_report_2026-07-28_1529.md | `CVE-2026-16812` | UNSOURCED |
| battle_report_2026-07-28_1529.md | `CVE-2026-53921` | UNSOURCED |
| battle_report_2026-07-28_1529.md | `CVE-2026-63077` | UNSOURCED |
| battle_report_2026-07-29_1502.md | `CVE-2026-10702` | UNSOURCED |
| battle_report_2026-07-30_1503.md | `CVE-2026-20316` | UNSOURCED |
| battle_report_2026-07-30_1503.md | `CVE-2026-66066` | UNSOURCED |
| battle_report_2026-07-30_1503.md | `CVE-2026-66067` | UNSOURCED |
| battle_report_2026-08-03_1424.md | `CVE-2026-18577` | UNSOURCED |
| battle_report_2026-08-03_1501.md | `CVE-2026-18577` | UNSOURCED |
| battle_report_2026-08-03_2320.md | `CVE-2026-18577` | UNSOURCED |
| battle_report_2026-08-03_2351.md | `CVE-2026-18577` | UNSOURCED |
| battle_report_2026-08-04_1502.md | `CVE-2026-18577` | UNSOURCED |
| battle_report_2026-08-05_1501.md | `CVE-2026-18556` | UNSOURCED |
| battle_report_2026-08-05_1501.md | `CVE-2026-34486` | UNSOURCED |
| battle_report_2026-08-05_1501.md | `CVE-2026-9198` | UNSOURCED |
| battle_report_2026-08-06_0426.md | `CVE-2026-63077` | UNSOURCED |
| battle_report_2026-08-07_1747.md | `CVE-2026-8037` | UNSOURCED |
| battle_report_2026-08-08_1517.md | `CVE-2026-8037` | UNSOURCED |
| battle_report_2026-08-11_1750.md | `CVE-2026-55040` | UNSOURCED |
| battle_report_2026-08-12_1518.md | `CVE-2026-20349` | UNSOURCED |
| battle_report_2026-08-12_1518.md | `CVE-2026-68820` | UNSOURCED |
| battle_report_2026-08-12_1518.md | `CVE-2026-72898` | UNSOURCED |
| battle_report_2026-08-13_1519.md | `CVE-2026-55040` | UNSOURCED |
| battle_report_2026-08-13_1519.md | `CVE-2026-68820` | UNSOURCED |
| battle_report_2026-08-14_1517.md | `CVE-2026-59310` | UNSOURCED |
| battle_report_2026-08-17_1537.md | `CVE-2025-62593` | UNSOURCED |
| battle_report_2026-08-17_1537.md | `CVE-2026-69414` | UNSOURCED |
| battle_report_2026-08-17_1537.md | `CVE-2026-59310` | UNSOURCED |
| battle_report_2026-08-17_1537.md | `CVE-2026-54121` | UNSOURCED |
| battle_report_2026-08-18_1516.md | `CVE-2025-62593` | UNSOURCED |
| battle_report_2026-08-19_1519.md | `CVE-2026-33824` | UNSOURCED |
| battle_report_2026-08-19_1519.md | `CVE-2026-59310` | UNSOURCED |
| battle_report_2026-08-19_1519.md | `CVE-2026-55040` | UNSOURCED |
| battle_report_2026-08-19_1519.md | `CVE-2026-65400` | UNSOURCED |
| battle_report_2026-08-20_1537.md | `CVE-2026-64849` | UNSOURCED |
| battle_report_2026-08-20_1537.md | `CVE-2026-32475` | UNSOURCED |
| battle_report_2026-08-20_1537.md | `CVE-2026-73570` | UNSOURCED |
| battle_report_2026-08-21_1524.md | `CVE-2026-72530` | UNSOURCED |
| battle_report_2026-08-21_1524.md | `CVE-2026-72529` | UNSOURCED |
| battle_report_2026-08-21_1524.md | `CVE-2026-69836` | UNSOURCED |
| battle_report_2026-08-22_1516.md | `CVE-2026-73570` | UNSOURCED |
| battle_report_2026-08-25_1517.md | `CVE-2026-21962` | UNSOURCED |
| battle_report_2026-08-26_1538.md | `CVE-2026-60004` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2021-23758` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2015-3246` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2015-5287` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2022-0995` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2026-8452` | UNSOURCED |
| battle_report_2026-08-27_1517.md | `CVE-2019-1068` | UNSOURCED |
| battle_report_2026-08-28_1518.md | `CVE-2023-49105` | UNSOURCED |
| battle_report_2026-08-28_1518.md | `CVE-2026-53362` | UNSOURCED |
| battle_report_2026-08-28_1518.md | `CVE-2026-66384` | UNSOURCED |
| battle_report_2026-08-29_1537.md | `GHSA-7g4w-cg88-2cq2` | UNSOURCED |
| battle_report_2026-08-31_1519.md | `CVE-2026-81578` | UNSOURCED |
| battle_report_2026-09-01_1518.md | `CVE-2026-82078` | UNSOURCED |
| battle_report_2026-09-01_1518.md | `CVE-2026-81578` | UNSOURCED |
| battle_report_2026-09-02_1520.md | `CVE-2026-9586` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-59822` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-48710` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-49869` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-82329` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-9586` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-83548` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-83549` | UNSOURCED |
| battle_report_2026-09-03_1518.md | `CVE-2026-32475` | UNSOURCED |
| battle_report_2026-09-04_1518.md | `CVE-2026-85046` | UNSOURCED |
| battle_report_2026-09-04_1518.md | `CVE-2026-14894` | UNSOURCED |
| battle_report_2026-09-05_1517.md | `CVE-2026-85046` | UNSOURCED |
| battle_report_2026-09-05_1517.md | `CVE-2026-19490` | UNSOURCED |
| battle_report_2026-09-05_1517.md | `CVE-2026-6471` | UNSOURCED |
| battle_report_2026-09-06_1517.md | `CVE-2026-59346` | UNSOURCED |
| battle_report_2026-09-09_1530.md | `CVE-2026-75650` | UNSOURCED |
| battle_report_2026-09-09_1530.md | `CVE-2026-81963` | UNSOURCED |
| battle_report_2026-09-09_1530.md | `CVE-2026-86218` | UNSOURCED |
| battle_report_2026-09-09_1530.md | `CVE-2026-85880` | UNSOURCED |
| battle_report_2026-09-09_1530.md | `CVE-2026-69414` | UNSOURCED |
| battle_report_2026-09-10_1519.md | `CVE-2026-19490` | UNSOURCED |
| battle_report_2026-09-10_1519.md | `CVE-2025-25249` | UNSOURCED |
| battle_report_2026-09-10_1519.md | `CVE-2026-87491` | UNSOURCED |
| battle_report_2026-09-11_1518.md | `CVE-2026-86060` | UNSOURCED |
| battle_report_2026-09-11_1518.md | `CVE-2026-67277` | UNSOURCED |
| battle_report_2026-09-11_1518.md | `CVE-2026-20079` | UNSOURCED |
| battle_report_2026-09-11_1518.md | `CVE-2026-85706` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-84869` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-42016` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-42018` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-85706` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-85102` | UNSOURCED |
| battle_report_2026-09-12_1654.md | `CVE-2026-85103` | UNSOURCED |
| battle_report_2026-09-13_1712.md | `CVE-2026-51990` | UNSOURCED |
| battle_report_2026-09-15_1544.md | `CVE-2026-76461` | UNSOURCED |
| battle_report_2026-09-16_1517.md | `CVE-2026-58704` | UNSOURCED |
| battle_report_2026-09-16_1517.md | `CVE-2026-5430` | UNSOURCED |
| battle_report_2026-09-17_1518.md | `CVE-2026-58704` | UNSOURCED |
| battle_report_2026-09-17_1518.md | `CVE-2026-76460` | UNSOURCED |
| battle_report_2026-09-17_1518.md | `CVE-2026-87886` | UNSOURCED |
| battle_report_2026-09-18_1518.md | `CVE-2025-39964` | UNSOURCED |
| battle_report_2026-09-18_1518.md | `CVE-2026-53266` | UNSOURCED |
| battle_report_2026-09-19_1516.md | `CVE-2025-39964` | UNSOURCED |
| battle_report_2026-09-19_1516.md | `CVE-2026-53266` | UNSOURCED |
| battle_report_2026-09-19_1516.md | `CVE-2025-39682` | UNSOURCED |
| battle_report_2026-09-19_1516.md | `CVE-2026-283` | MALFORMED |
| battle_report_2026-09-22_1518.md | `CVE-2026-7273` | UNSOURCED |
| battle_report_2026-09-22_1518.md | `CVE-2026-86296` | UNSOURCED |
| battle_report_2026-09-22_1518.md | `CVE-2026-93952` | UNSOURCED |
| battle_report_2026-09-22_1518.md | `CVE-2026-89775` | UNSOURCED |
| battle_report_2026-09-23_1518.md | `CVE-2026-93952` | UNSOURCED |
| battle_report_2026-09-23_1518.md | `CVE-2026-94127` | UNSOURCED |
| battle_report_2026-09-23_1518.md | `CVE-2026-85102` | UNSOURCED |
| battle_report_2026-09-23_1518.md | `CVE-2026-80521` | UNSOURCED |
| battle_report_2026-09-25_1520.md | `CVE-2026-5430` | UNSOURCED |
| battle_report_2026-09-25_1520.md | `CVE-2026-71362` | UNSOURCED |
| battle_report_2026-09-25_1520.md | `CVE-2026-48842` | UNSOURCED |
| battle_report_2026-09-26_1518.md | `CVE-2026-67279` | UNSOURCED |
| battle_report_2026-09-26_1518.md | `CVE-2026-65660` | UNSOURCED |
| battle_report_2026-09-26_1518.md | `CVE-2026-87902` | UNSOURCED |
| battle_report_2026-09-26_1518.md | `CVE-2026-35273` | UNSOURCED |
| battle_report_2026-09-27_1517.md | `CVE-2026-35273` | UNSOURCED |
| battle_report_2026-09-28_1516.md | `CVE-2026-88772` | UNSOURCED |
| battle_report_2026-09-28_1516.md | `CVE-2026-88771` | UNSOURCED |
| battle_report_2026-09-29_1517.md | `CVE-2026-86950` | UNSOURCED |
| battle_report_2026-09-30_1517.md | `CVE-2026-86950` | UNSOURCED |
| battle_report_2026-09-30_1517.md | `CVE-2026-76504` | UNSOURCED |
| battle_report_2026-10-01_1613.md | `CVE-2026-76504` | UNSOURCED |
| battle_report_2026-10-02_1519.md | `CVE-2026-104286` | UNSOURCED |
| battle_report_2026-10-03_1517.md | `CVE-2026-102490` | UNSOURCED |
| battle_report_2026-10-03_1517.md | `CVE-2026-102489` | UNSOURCED |
| battle_report_2026-10-03_1517.md | `CVE-2026-63688` | UNSOURCED |
| battle_report_2026-10-05_1516.md | `CVE-2026-61500` | UNSOURCED |
| battle_report_2026-10-06_1516.md | `CVE-2026-61500` | UNSOURCED |
| battle_report_2026-10-07_1518.md | `CVE-2026-21589` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2015-5477` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2016-3081` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2023-22894` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2021-3199` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2015-3306` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2026-102255` | UNSOURCED |
| battle_report_2026-10-09_1516.md | `CVE-2026-105133` | UNSOURCED |
| battle_report_2026-10-12_1513.md | `CVE-2026-102255` | UNSOURCED |
| battle_report_2026-10-12_1513.md | `CVE-2026-85097` | UNSOURCED |
| battle_report_2026-10-13_1512.md | `CVE-2026-104935` | UNSOURCED |
| battle_report_2026-10-14_1513.md | `CVE-2026-104935` | UNSOURCED |
| battle_report_2026-10-14_1513.md | `CVE-2026-96951` | UNSOURCED |
| battle_report_2026-10-14_1513.md | `CVE-2026-39919` | UNSOURCED |
| battle_report_2026-10-15_1512.md | `CVE-2026-105134` | UNSOURCED |
| battle_report_2026-10-15_1512.md | `CVE-2026-76519` | UNSOURCED |
| battle_report_2026-10-15_1512.md | `CVE-2026-105133` | UNSOURCED |
| battle_report_2026-10-15_1512.md | `CVE-2026-0322` | UNSOURCED |
| battle_report_2026-10-16_1513.md | `CVE-2026-21589` | UNSOURCED |
| battle_report_2026-10-17_1513.md | `CVE-2026-102764` | UNSOURCED |
| battle_report_2026-10-17_1513.md | `CVE-2025-61624` | UNSOURCED |
| battle_report_2026-10-17_1513.md | `CVE-2026-103849` | UNSOURCED |
| battle_report_2026-10-20_1513.md | `CVE-2026-110936` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-106931` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-96656` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-96655` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-96654` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-96652` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-110936` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-109618` | UNSOURCED |
| battle_report_2026-10-21_1512.md | `CVE-2026-109619` | UNSOURCED |
| battle_report_2026-10-24_1512.md | `CVE-2026-114625` | UNSOURCED |
| battle_report_2026-10-24_1512.md | `CVE-2026-110447` | UNSOURCED |
| battle_report_2026-10-24_1512.md | `CVE-2026-111497` | UNSOURCED |
| battle_report_2026-10-26_1513.md | `CVE-2026-109618` | UNSOURCED |
| battle_report_2026-10-26_1513.md | `CVE-2026-109619` | UNSOURCED |
| battle_report_2026-10-27_1516.md | `CVE-2026-109618` | UNSOURCED |
| battle_report_2026-10-27_1516.md | `CVE-2026-109619` | UNSOURCED |
| battle_report_2026-10-27_1516.md | `CVE-2026-111497` | UNSOURCED |
| battle_report_2026-10-28_1515.md | `CVE-2026-48356` | UNSOURCED |
| battle_report_2026-10-28_1515.md | `CVE-2026-111497` | UNSOURCED |
| battle_report_2026-10-28_1515.md | `CVE-2026-101767` | UNSOURCED |
| battle_report_2026-10-28_1515.md | `CVE-2026-35273` | UNSOURCED |
| battle_report_2026-10-29_1513.md | `CVE-2026-41709` | UNSOURCED |
| battle_report_2026-10-29_1513.md | `CVE-2026-46300` | UNSOURCED |
| battle_report_2026-10-30_1513.md | `CVE-2026-97229` | UNSOURCED |
| battle_report_2026-10-30_1513.md | `CVE-2026-76418` | UNSOURCED |
| battle_report_2026-10-31_1513.md | `CVE-2026-118527` | UNSOURCED |
| battle_report_2026-10-31_1513.md | `CVE-2026-111357` | UNSOURCED |
| battle_report_2026-11-03_1614.md | `CVE-2026-58115` | UNSOURCED |
| battle_report_2026-11-04_1615.md | `CVE-2026-119977` | UNSOURCED |
| battle_report_2026-11-05_1613.md | `CVE-2024-27834` | UNSOURCED |
| battle_report_2026-11-07_1612.md | `CVE-2026-19868` | UNSOURCED |
| battle_report_2026-11-10_1613.md | `CVE-2026-102895` | UNSOURCED |
| battle_report_2026-11-10_1613.md | `CVE-2026-123158` | UNSOURCED |
| battle_report_2026-11-10_1613.md | `CVE-2026-116779` | UNSOURCED |
| battle_report_2026-11-10_1613.md | `CVE-2026-123218` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-124194` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-111793` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-20320` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-111560` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-116606` | UNSOURCED |
| battle_report_2026-11-11_1613.md | `CVE-2026-125350` | UNSOURCED |
| battle_report_2026-11-12_1613.md | `CVE-2026-119618` | UNSOURCED |
| battle_report_2026-11-14_1613.md | `CVE-2026-114713` | UNSOURCED |
| battle_report_2026-11-14_1613.md | `CVE-2026-123039` | UNSOURCED |
| battle_report_2026-11-18_1613.md | `CVE-2026-115731` | UNSOURCED |
| battle_report_2026-11-19_1615.md | `CVE-2024-10441` | UNSOURCED |
| battle_report_2026-11-19_1615.md | `CVE-2026-40217` | UNSOURCED |
| battle_report_2026-11-19_1615.md | `CVE-2026-90817` | UNSOURCED |
| battle_report_2026-11-19_1615.md | `CVE-2026-90436` | UNSOURCED |
| battle_report_2026-11-21_1612.md | `CVE-2026-129448` | UNSOURCED |
| battle_report_2026-11-21_1612.md | `CVE-2026-123890` | UNSOURCED |
| battle_report_2026-11-21_1612.md | `CVE-2025-42884` | UNSOURCED |
| battle_report_2026-11-21_1612.md | `CVE-2026-76466` | UNSOURCED |
| battle_report_2026-11-21_1612.md | `CVE-2026-23871` | UNSOURCED |
| battle_report_2026-11-23_1613.md | `CVE-2026-134814` | UNSOURCED |
| battle_report_2026-11-23_1613.md | `CVE-2026-84869` | UNSOURCED |
| battle_report_2026-11-23_1613.md | `CVE-2026-134624` | UNSOURCED |
| battle_report_2026-11-24_1611.md | `CVE-2026-133968` | UNSOURCED |
| battle_report_2026-11-24_1611.md | `CVE-2026-134624` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-103406` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-132224` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-131914` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-132165` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-120705` | UNSOURCED |
| battle_report_2026-11-25_1613.md | `CVE-2026-129243` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-103406` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133469` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2025-41450` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2023-25914` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2023-25915` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133324` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133275` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133311` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133303` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-133323` | UNSOURCED |
| battle_report_2026-11-26_1612.md | `CVE-2026-136716` | UNSOURCED |
| battle_report_2026-11-27_1612.md | `CVE-2026-99362` | UNSOURCED |
| battle_report_2026-11-28_1612.md | `CVE-2026-120705` | UNSOURCED |
| battle_report_2026-11-28_1612.md | `CVE-2026-129243` | UNSOURCED |
| battle_report_2026-11-28_1612.md | `CVE-2026-136716` | UNSOURCED |
| battle_report_2026-12-01_1613.md | `CVE-2026-125160` | UNSOURCED |
| battle_report_2026-12-01_1613.md | `CVE-2026-61500` | UNSOURCED |
| battle_report_2026-12-02_1613.md | `CVE-2026-1248` | UNSOURCED |
| battle_report_2026-12-03_1634.md | `CVE-2026-137330` | UNSOURCED |
| battle_report_2026-12-04_1613.md | `CVE-2026-87887` | UNSOURCED |
| battle_report_2026-12-05_1613.md | `CVE-2026-139934` | UNSOURCED |
| battle_report_2026-12-05_1613.md | `CVE-2026-80325` | UNSOURCED |
| battle_report_2026-12-05_1613.md | `CVE-2026-80326` | UNSOURCED |
| battle_report_2026-12-07_1612.md | `CVE-2026-139934` | UNSOURCED |
| battle_report_2026-12-07_1612.md | `CVE-2026-129817` | UNSOURCED |
| battle_report_2026-12-08_1614.md | `CVE-2026-145693` | UNSOURCED |
| battle_report_2026-12-08_1614.md | `CVE-2026-143` | MALFORMED |
| battle_report_2026-12-09_1613.md | `CVE-2026-142748` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-136858` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-147577` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-0342` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-23871` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-52910` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-142748` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-145717` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-144435` | UNSOURCED |
| battle_report_2026-12-10_1615.md | `CVE-2026-131530` | UNSOURCED |

