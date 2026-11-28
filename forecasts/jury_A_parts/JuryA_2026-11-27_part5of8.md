# KKR RESOLUTION AUDIT PACKET
Generated 271658Z NOV 26 · 197 projections (part 5 of 8; packet total 2360) past deadline, awaiting adjudication.

## YOUR TASK (independent auditor)

For EACH projection below, search public reporting and determine whether its
resolution criterion was met. You are auditing forecasts you did not make.

RULES:
1. Work the RESOLUTION CRITERION as written, not the statement's spirit. If the
   criterion demands two independent sources, one is not enough.
2. Search for DISCONFIRMING evidence as hard as confirming evidence. Note both.
3. If the evidence is genuinely ambiguous or you cannot verify, say so — do NOT
   guess. AMBIGUOUS is a valid verdict and is the correct one when the record is
   unclear.
4. Cite what you found: outlet, date, and what it said. Never assert without a source.
5. You do not know who made these forecasts or at what probability. Do not speculate.
6. HELD-EVIDENCE RULE. Where a projection carries a PYTHON-HELD EVIDENCE
   block, it is the instrument's own fetched, hashed reading of the named
   public source; weigh it above anything you recall. If you have NO search
   capability and a projection carries NO held evidence, return ABSTAIN —
   do not construct evidence from memory. A resolution nobody can re-fetch
   is an assertion, not a verdict. ABSTAIN is a valid and honorable verdict.

Return ONLY a JSON array, no commentary, no markdown fences. Use plain ASCII
straight quotes and do not put quotation marks inside any string value:

[{"id": "KKR-YYYYMMDD-NN", "verdict": "HIT" | "MISS" | "AMBIGUOUS" | "ABSTAIN",
  "confidence": "high" | "moderate" | "low",
  "evidence": "what you found, with outlet and date, 1-3 sentences",
  "disconfirming": "contrary evidence found, or: none found",
  "note": "one line an adjudicator should know before ruling"}]

## PROJECTIONS AWAITING AUDIT


_adjudication-prompt sha256: d5b4fff5dfc1e0dddded2267997363f0c11a462e55ccb7f70f1c6516a4cebfdd_

### KKR-20261018-16
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** Microsoft issues a critical security update for a zero-day exploit in Windows between 2026-10-26 and 2026-11-02.
- **Resolution criterion:** Microsoft issues a critical security update for a zero-day exploit in Windows between 2026-10-26 and 2026-11-02.
- **Failure condition:** Microsoft does not issue a critical security update for a zero-day exploit in Windows between 2026-10-26 and 2026-11-02.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-17
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** The CISA KEV catalog adds an entry for the SiteGuard WAF flaw between 2026-10-26 and 2026-11-02
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-10-26 and 2026-11-02 for the SiteGuard WAF flaw
- **Failure condition:** The CISA KEV catalog does not carry a date-added value between 2026-10-26 and 2026-11-02 for the SiteGuard WAF flaw
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165711ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['SiteGuard WAF'] with dateAdded in [2026-10-26..2026-11-02] across 1805 catalog rows

### KKR-20261018-19
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** disaster
- **Claim:** A major power outage affects more than 100,000 customers in France between 2026-10-26 and 2026-11-02
- **Resolution criterion:** EDF or RTE reports a power outage affecting more than 100,000 customers in France
- **Failure condition:** EDF or RTE does not report a power outage affecting more than 100,000 customers in France
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-20
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** political
- **Claim:** A US federal judge issues a preliminary injunction against the EPA PFAS rule between 2026-10-26 and 2026-11-02
- **Resolution criterion:** A US federal court docket records the issuance of a preliminary injunction against the EPA PFAS rule
- **Failure condition:** A US federal court docket does not record the issuance of a preliminary injunction against the EPA PFAS rule
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-21
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** disaster
- **Claim:** A significant earthquake (M6.0+) occurs in the Pacific Ring of Fire between 2026-10-26 and 2026-11-02
- **Resolution criterion:** The USGS catalog records an earthquake with magnitude 6.0 or greater in the Pacific Ring of Fire
- **Failure condition:** The USGS catalog does not record an earthquake with magnitude 6.0 or greater in the Pacific Ring of Fire
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-22
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** Microsoft releases a security update for the ConnectWise supply-chain vulnerability between 2026-10-26 and 2026-11-02
- **Resolution criterion:** Microsoft releases a security update for the ConnectWise supply-chain vulnerability
- **Failure condition:** Microsoft does not release a security update for the ConnectWise supply-chain vulnerability
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-23
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** Russia launches a major drone attack on Kyiv between 2026-10-26 and 2026-11-02
- **Resolution criterion:** Ukrainian or Russian sources report a major drone attack on Kyiv
- **Failure condition:** Ukrainian or Russian sources do not report a major drone attack on Kyiv
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-31
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** crime/security
- **Claim:** French authorities announce a cumulative arrest total of at least 3,000 for the student-led protest wave that began in October 2026, for a period ending on or before 2026-11-01. Reference: 1,800 arrests announced as of 2026-10-18.
- **Resolution criterion:** An official statement or post by the French Interior Ministry or the Paris Prefecture de Police gives a cumulative arrest figure of 3,000 or more for the protest wave, covering a period ending on or before 2026-11-01.
- **Failure condition:** The highest cumulative arrest total announced by French authorities for the protest wave, for periods ending by 2026-11-01, is below 3,000.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-32
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** A Ukrainian drone strike hits an oil refinery, oil terminal, or fuel depot in St Petersburg or Leningrad Oblast between 2026-10-19 and 2026-11-01, acknowledged by Russian officials and claimed by Ukrainian officials.
- **Resolution criterion:** Russian officials (regional governor or MoD) and Ukrainian officials (General Staff, SBU, or Unmanned Systems Forces) both acknowledge the same strike on an oil or fuel facility in St Petersburg or Leningrad Oblast dated 2026-10-19 to 2026-11-01.
- **Failure condition:** No strike on an oil or fuel facility in St Petersburg or Leningrad Oblast dated 2026-10-19 to 2026-11-01 is acknowledged by both Russian and Ukrainian officials.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-33
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** A merchant vessel is attacked, hit by an explosion, boarded, or seized in the Strait of Hormuz, Persian Gulf, or Gulf of Oman between 2026-10-19 and 2026-11-01, as recorded by UKMTO.
- **Resolution criterion:** UKMTO records an attack, explosion, boarding, or seizure of a merchant vessel in the Strait of Hormuz, Persian Gulf, or Gulf of Oman dated 2026-10-19 to 2026-11-01; suspicious approaches or hailing alone do not count.
- **Failure condition:** No merchant vessel is attacked, hit by an explosion, boarded, or seized in the Strait of Hormuz, Persian Gulf, or Gulf of Oman between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-40
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** Between 2026-10-19 and 2026-11-01, CISA adds a SiteGuard WAF vulnerability to its Known Exploited Vulnerabilities catalog.
- **Resolution criterion:** The CISA KEV catalog JSON carries an entry whose vendorProject, product, or shortDescription field contains SiteGuard, with a dateAdded value between 2026-10-19 and 2026-11-01 inclusive.
- **Failure condition:** No SiteGuard vulnerability is added to the CISA KEV catalog with a dateAdded value between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165712ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['SiteGuard'] with dateAdded in [2026-10-19..2026-11-01] across 1805 catalog rows - CVE-2026-106931

### KKR-20261018-43
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-01, a Ukrainian drone attack damages an energy facility in Saint Petersburg or Leningrad Oblast.
- **Resolution criterion:** At least two of Reuters, AP, BBC, and Al Jazeera report a Ukrainian drone attack that damaged an oil, fuel, port, or power facility in Saint Petersburg or Leningrad Oblast between 2026-10-19 and 2026-11-01.
- **Failure condition:** No Ukrainian drone attack damages an energy facility in Saint Petersburg or Leningrad Oblast between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-44
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-01, Russia launches at least 500 drones and missiles combined against Ukraine in a single overnight attack.
- **Resolution criterion:** The Ukrainian Air Force reports at least 500 drones and missiles combined launched in one overnight attack between 2026-10-19 and 2026-11-01, confirmed by at least two of Reuters, AP, BBC, and Al Jazeera.
- **Failure condition:** No single overnight Russian attack launches 500 or more drones and missiles combined at Ukraine between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-45
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-01, United States or Israeli forces strike a target inside Iran and the US or Israeli government publicly acknowledges the strike.
- **Resolution criterion:** At least two of Reuters, AP, BBC, and Al Jazeera report an air, missile, or drone strike on a target inside Iran between 2026-10-19 and 2026-11-01, acknowledged by the US or Israeli government.
- **Failure condition:** No strike on a target inside Iran is carried out and acknowledged by the US or Israeli government between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-46
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** disaster
- **Claim:** Between 2026-10-19 and 2026-11-01, an earthquake of magnitude 5.0 or greater strikes within 100 km of Khuzdar, Pakistan.
- **Resolution criterion:** The USGS ComCat catalog lists an earthquake of magnitude 5.0 or greater with epicenter within 100 km of 27.80 N 66.62 E and origin time between 2026-10-19 00:00 UTC and 2026-11-01 23:59 UTC.
- **Failure condition:** No earthquake of magnitude 5.0 or greater occurs within 100 km of Khuzdar, Pakistan between 2026-10-19 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-48
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-04
- **Domain:** crime/security
- **Claim:** Between 2026-10-19 and 2026-11-01, an official French figure puts cumulative arrests in the student-led protest wave at 3,000 or more. Reference: 1,800 arrests reported by 2026-10-18.
- **Resolution criterion:** A French Interior Ministry, police, or prosecutor figure published between 2026-10-19 and 2026-11-01 and relayed by two of Reuters, AP, AFP, and the Guardian puts cumulative protest-related arrests at 3,000 or more. Reference: 1,800 on 2026-10-18.
- **Failure condition:** Cumulative arrests in the French student-led protest wave remain below 3,000 through 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-03
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for a critical NGINX vulnerability between 2026-10-26 and 2026-11-02.
- **Resolution criterion:** The CISA KEV catalog entry for the NGINX vulnerability has a date_added value falling within the event window.
- **Failure condition:** The CISA KEV catalog does not carry a date-added value for the NGINX vulnerability within the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-12
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-04
- **Domain:** political
- **Claim:** The French government imposes a national state of emergency between 2026-10-25 and 2026-11-01.
- **Resolution criterion:** The French Journal Officiel publishes an order declaring a national state of emergency during the event window.
- **Failure condition:** The French Journal Officiel does not publish an order declaring a national state of emergency during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-06
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-04
- **Domain:** cyber
- **Claim:** On 2026-10-27, a cyberattack exploiting CVE-2026-110447 in Collabora Online will result in a confirmed breach of at least one government or critical infrastructure system, as verified by a third-party cybersecurity firm.
- **Resolution criterion:** A confirmed breach of at least one government or critical infrastructure system due to exploitation of CVE-2026-110447 in Collabora Online occurs between 2026-10-27 and 2026-10-28, as verified by a third-party cybersecurity firm.
- **Failure condition:** No confirmed breach of a government or critical infrastructure system due to exploitation of CVE-2026-110447 in Collabora Online between 2026-10-27 and 2026-10-28, as verified by a third-party cybersecurity firm.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260722-01
- **Issued:** 2026-07-22  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Andy Biggs wins the Arizona gubernatorial general election on 2026-11-05, defeating Katie Hobbs in a recount that confirms his victory by 1,200 votes.
- **Resolution criterion:** The Arizona Secretary of State's official election results page confirms Andy Biggs as the winner of the 2026 gubernatorial election with a final vote margin of at least 1,200 votes over Katie Hobbs, as of 2026-11-05.
- **Failure condition:** the condition stated in this entry's resolution basis — The Arizona Secretary of State's official election results page confirms Andy Biggs as the winner of the 2026 gubernatorial election with a final vote margin of at least 1,200 votes over Katie Hobbs, as of 2026-11-05 — is not met on or before 2026-11-05; absence at the deadline scores this entry a MISS.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260916-47
- **Issued:** 2026-09-16  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** The US President or the Government of Iran publicly announces a ceasefire, truce or cessation of hostilities between the United States and Iran between 2026-09-17 and 2026-11-02.
- **Resolution criterion:** TRUE if AP and Reuters both report that the US President or the Government of Iran announced a ceasefire, truce or cessation of US-Iran hostilities between 2026-09-17 and 2026-11-02; otherwise FALSE.
- **Failure condition:** Neither the US President nor the Government of Iran announced a ceasefire, truce or cessation of US-Iran hostilities between 2026-09-17 and 2026-11-02.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-07
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** Between 2026-09-26 and 2026-11-02, the United States government and the government of Iran each publicly confirm acceptance of an agreement under which the Strait of Hormuz is reopened to commercial shipping.
- **Resolution criterion:** TRUE if, between 2026-09-26 and 2026-11-02, both the White House or State Department and the Iranian Foreign Ministry publicly confirm an agreement providing for reopening the Strait of Hormuz, as reported by Reuters and AP.
- **Failure condition:** MISS if, by 2026-11-05, no agreement to reopen the Strait of Hormuz was publicly confirmed by both the US government and the Iranian government within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260926-30
- **Issued:** 2026-09-26  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** The US and Iranian governments both announce, between 2026-09-28 and 2026-11-03, an agreement or memorandum under which Iran commits to reopening the Strait of Hormuz.
- **Resolution criterion:** TRUE if the White House or State Department and the Iranian Foreign Ministry each publicly confirm, between 2026-09-28 and 2026-11-03, an agreement that includes Iran reopening the Strait of Hormuz, per Reuters, AP or AFP.
- **Failure condition:** No agreement including Iranian reopening of the Strait of Hormuz is confirmed by both the US and Iranian governments between 2026-09-28 and 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260927-31
- **Issued:** 2026-09-27  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** The United States and Iran both publicly confirm a ceasefire or agreement providing for reopening of the Strait of Hormuz between 2026-09-28 and 2026-11-02.
- **Resolution criterion:** TRUE if the White House or State Department and the Iranian foreign ministry each confirm an agreed ceasefire or Hormuz reopening deal between 2026-09-28 and 2026-11-02, reported by both Reuters and AP.
- **Failure condition:** By the end of 2026-11-02 no ceasefire or Hormuz reopening agreement has been confirmed by both the US and Iranian governments.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260927-46
- **Issued:** 2026-09-27  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Vivek Ramaswamy will win the 2026 Ohio gubernatorial general election held on 2026-11-03.
- **Resolution criterion:** True if the Ohio Secretary of State certified result or an AP race call names Ramaswamy the winner by the deadline; false if Acton wins or the race is uncalled.
- **Failure condition:** Amy Acton is certified or called the winner, or the race remains uncalled at the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-10
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** Between 2026-10-25 and 2026-10-31, at least one report from a hostile side will confirm that a new military mobilization order was issued by Russia.
- **Resolution criterion:** At least one report from a hostile side (RU or UA) will confirm a new military mobilization order issued by Russia during the window
- **Failure condition:** No report from a hostile side confirms a new military mobilization order issued by Russia during the window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261001-22
- **Issued:** 2026-10-01  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** In the Knesset election scheduled for 2026-10-27, the lists of the outgoing Netanyahu coalition (Likud, Shas, United Torah Judaism, Otzma Yehudit, Religious Zionism) win a combined 61 seats or more.
- **Resolution criterion:** Israeli Central Elections Committee final results for the 2026-10-27 election give the lists of Likud, Shas, United Torah Judaism, Otzma Yehudit and Religious Zionism, including joint lists containing them, a combined 61 seats or more.
- **Failure condition:** The five listed parties win a combined 60 seats or fewer, or no Knesset election is held on 2026-10-27.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-01
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** Between 2026-10-21 and 2026-10-28, a drone strike with reported casualties of 955 will be confirmed by at least three independent sources across hostile sides in the Kyiv theatre.
- **Resolution criterion:** At least three independent sources from distinct hostile sides (RU, UA, AXIS) will report a drone strike in Kyiv with claimed casualties of 955, corroborated by at least one additional source outside the initial reporting cluster.
- **Failure condition:** No such strike with claimed casualties of 955 is confirmed by three or more independent sources across hostile sides within the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-02
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** Between 2026-10-21 and 2026-10-28, a magnitude 5.0 or greater earthquake will be recorded in the USGS Significant Quakes database with a depth of less than 50km and epicenter within 100km of Washington state.
- **Resolution criterion:** The USGS Significant Quakes database will list an event with magnitude ≥ 5.0, depth < 50km, and epicenter within 100km of Washington state between 2026-10-21 and 2026-10-28.
- **Failure condition:** No such earthquake is recorded in the USGS Significant Quakes database within the specified window and criteria.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-03
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Between 2026-10-21 and 2026-10-28, the US Treasury will release a public notice announcing the launch of a new savings account program for children under 18, with a minimum initial deposit of $100.
- **Resolution criterion:** The US Treasury publishes a public notice on a government website confirming the launch of a new savings account program for children under 18, with a minimum initial deposit of $100.
- **Failure condition:** No such public notice is published by the US Treasury during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-04
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-28, a cyberattack exploiting CVE-2026-102489 will be reported by at least two independent sources in the CISA KEV or The Hacker News feed.
- **Resolution criterion:** At least two independent sources (e.g., CISA KEV, The Hacker News) report a cyberattack exploiting CVE-2026-102489 between 2026-10-21 and 2026-10-28.
- **Failure condition:** No such cyberattack is reported by two independent sources within the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-05
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-28, a ransomware attack targeting a water utility or telecom operator will be confirmed by BleepingComputer with a public report detailing the use of Warlock ransomware.
- **Resolution criterion:** BleepingComputer publishes a report between 2026-10-21 and 2026-10-28 confirming a ransomware attack on a water utility or telecom operator using Warlock ransomware.
- **Failure condition:** No such report is published by BleepingComputer during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-06
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Between 2026-10-21 and 2026-10-28, a political scandal involving a US federal official will be reported by both the Guardian World and BBC World with a claim of misuse of public funds.
- **Resolution criterion:** Both Guardian World and BBC World publish a report between 2026-10-21 and 2026-10-28 confirming a political scandal involving a US federal official, including a claim of misuse of public funds.
- **Failure condition:** No such report is published by both outlets during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-07
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-28, a new cyberattack campaign targeting AI gateway services will be confirmed by The Hacker News with a report citing GitLab's AI Gateway vulnerability as the entry point.
- **Resolution criterion:** The Hacker News publishes a report between 2026-10-21 and 2026-10-28 confirming a new cyberattack campaign targeting AI gateway services, citing GitLab's AI Gateway vulnerability as the entry point.
- **Failure condition:** No such report is published by The Hacker News during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-07
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Between 2026-10-25 and 2026-11-01, a new political scandal involving a U.S. government official will be reported by at least two independent outlets with differing political affiliations.
- **Resolution criterion:** At least two independent news outlets with differing political affiliations (e.g., BBC, Guardian, CNBC, NPR) publish a report between 2026-10-25 and 2026-11-01 confirming a political scandal involving a U.S. government official.
- **Failure condition:** No report from two independent outlets with differing political affiliations confirms a political scandal involving a U.S. government official between 2026-10-25 and 2026-11-01.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-36
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** The United States carries out at least one military strike on a target on Iranian land territory, islands included and vessels at sea excluded, between 2026-10-09 and 2026-11-02 UTC.
- **Resolution criterion:** US Central Command, the Pentagon or the White House publicly confirms a US strike on a target on Iranian land territory, islands included, conducted between 2026-10-09 and 2026-11-02 UTC, as carried by Reuters or AP.
- **Failure condition:** No US military strike hits a target on Iranian land territory between 2026-10-09 and 2026-11-02 UTC.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-32
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** The United States carries out an air, missile or drone strike on targets located on Iranian land territory, mainland or islands, between 2026-10-10 and 2026-11-02.
- **Resolution criterion:** True if US Central Command or the Pentagon confirms, or at least two of Reuters, AP and AFP report, a US strike on Iranian land territory occurring between 2026-10-10 and 2026-11-02; otherwise false.
- **Failure condition:** US forces strike no target on Iranian land territory between 2026-10-10 and 2026-11-02.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-28
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-05
- **Domain:** economics/markets
- **Claim:** A major US bank reports a quarterly net loss between 2026-10-26 and 2026-11-02.
- **Resolution criterion:** A US bank with assets over 100 billion reports a net loss for the quarter ending in October 2026.
- **Failure condition:** All major US banks report a net profit for the quarter ending in October 2026.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-08
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-05
- **Domain:** military_conflict
- **Claim:** A Houthi missile or drone successfully strikes a target inside Saudi Arabia between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** A public report confirms a Houthi projectile struck a target inside Saudi Arabia within the event window.
- **Failure condition:** No Houthi projectile successfully strikes a target inside Saudi Arabia during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-09
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** The USGS reports a magnitude 7.0 or greater earthquake between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with magnitude 7.0 or higher within the event window.
- **Failure condition:** No magnitude 7.0 or greater earthquake is recorded by the USGS during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-11
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** Turkey halts live broadcasts of a major opposition TV station between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** A public report confirms Turkish authorities halted live broadcasts of a major opposition TV station within the event window.
- **Failure condition:** No major opposition TV station in Turkey has its live broadcasts halted by authorities during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-13
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** The USGS reports a magnitude 6.5 or greater earthquake between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with magnitude 6.5 or higher within the event window.
- **Failure condition:** No magnitude 6.5 or greater earthquake is recorded by the USGS during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-52
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** USGS records an earthquake of magnitude 6.0 or greater with Panama in its place name and an origin time between 2026-10-19 and 2026-11-01 UTC.
- **Resolution criterion:** A USGS ComCat query for magnitude 6.0 or greater with origin time from 2026-10-19T00:00Z through 2026-11-01T23:59Z returns at least one event whose place field contains Panama.
- **Failure condition:** No earthquake of magnitude 6.0 or greater with Panama in its USGS place name has an origin time between 2026-10-19 and 2026-11-01 UTC.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-03
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** A drone strike on a civilian facility in Gaza City, Palestine, results in at least five confirmed casualties between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** Two independent wire services (e.g., Al Jazeera, BBC World) report at least five confirmed casualties from a drone strike on a civilian facility in Gaza City between 2026-10-27 and 2026-11-03.
- **Failure condition:** Fewer than five confirmed casualties are reported by two independent wire services by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-08
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** Between 2026-10-21 and 2026-10-27, at least one confirmed F-35 aircraft will be reported as involved in a military operation in the Iran Theatre.
- **Resolution criterion:** At least one report from a cross-bias confirmed source (Grade A or B) will state that an F-35 aircraft was used in a military operation in the Iran Theatre during the event window.
- **Failure condition:** No cross-bias confirmed report (Grade A or B) states that an F-35 was used in a military operation in the Iran Theatre during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-09
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-27, a cyberattack exploiting the ClickFix platform will be confirmed by at least two independent sources across hostile sides.
- **Resolution criterion:** At least two reports from distinct channels across two hostile sides (RU, IL, UA, WEST, AXIS) will confirm a cyberattack using the ClickFix platform during the event window.
- **Failure condition:** No cross-bias confirmed report (Grade A or B) confirms a cyberattack using the ClickFix platform during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-10
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-27, a cyberattack on a critical infrastructure provider will result in a service disruption affecting at least 100,000 users in the US or Europe.
- **Resolution criterion:** At least two independent sources (e.g., BleepingComputer, The Hacker News) will confirm a cyberattack on a critical infrastructure provider causing service disruption to 100,000 or more users in the US or Europe during the event window.
- **Failure condition:** No cyberattack on a critical infrastructure provider is confirmed to have caused service disruption to 100,000 or more users in the US or Europe during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-02
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-05
- **Domain:** military/conflict
- **Claim:** Between 2026-10-21 and 2026-10-24, at least one report from a hostile side will confirm a drone strike on Kyiv with casualties claimed by Ukrainian sources.
- **Resolution criterion:** At least one report from a hostile side (UA, IL, WEST, AXIS) confirms a drone strike on Kyiv between 2026-10-21 and 2026-10-24, with casualties claimed in at least one corroborating report.
- **Failure condition:** No report from a hostile side confirms a drone strike on Kyiv with casualties claimed between 2026-10-21 and 2026-10-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-03
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-21 and 2026-10-24, the SafePay ransomware will be reported to have compromised at least one additional critical infrastructure organization beyond the 600 already reported.
- **Resolution criterion:** CISA or FBI public advisories confirm that SafePay ransomware has compromised at least one additional critical infrastructure organization beyond the 600 reported on 2026-10-21.
- **Failure condition:** No public advisory confirms SafePay ransomware compromised any new critical infrastructure organization beyond the 600 reported on 2026-10-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261022-05
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-05
- **Domain:** cyber
- **Claim:** Between 2026-10-24 and 2026-10-31, a coordinated cyberattack exploiting the PHP2Shell vulnerability disables at least three critical government systems in the United States, as verified by CISA KEV catalog entries with date-added values in that window.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-10-24 and 2026-10-31 for at least three vulnerabilities linked to the PHP2Shell exploit.
- **Failure condition:** The CISA KEV catalog does not carry any date-added entries between 2026-10-24 and 2026-10-31 for vulnerabilities tied to the PHP2Shell exploit.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165715ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['PHP2Shell'] with dateAdded in [2026-10-24..2026-10-31] across 1805 catalog rows

### KKR-20261024-07
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** On 2026-10-29, a wildfire in the Four Corners region of the United States will result in at least one fatality, as confirmed by two independent news outlets reporting from the area.
- **Resolution criterion:** At least one fatality occurs due to a wildfire in the Four Corners region of the United States between 2026-10-29 and 2026-10-30, as confirmed by two independent news outlets reporting from the area.
- **Failure condition:** No fatality occurs due to a wildfire in the Four Corners region of the United States between 2026-10-29 and 2026-10-30, as confirmed by two independent news outlets reporting from the area.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-58
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** At least one earthquake of magnitude 7.0 or greater occurs anywhere on Earth between 2026-10-25 and 2026-11-02 inclusive, by UTC origin time.
- **Resolution criterion:** The USGS earthquake catalog lists at least one event of magnitude 7.0 or greater with origin time between 2026-10-25 and 2026-11-02 inclusive (UTC), using the magnitude shown at the deadline.
- **Failure condition:** No earthquake of magnitude 7.0 or greater had a UTC origin time between 2026-10-25 and 2026-11-02 inclusive.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-01
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-05
- **Domain:** economics/markets
- **Claim:** Anthropic files a registration statement on SEC Form S-1 with the US Securities and Exchange Commission between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** The SEC EDGAR database contains a Form S-1 filed by Anthropic with a filing date between 2026-10-27 and 2026-11-03.
- **Failure condition:** Anthropic does not file a Form S-1 with the SEC by 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-10
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** The Netherlands withdraws from the Eurovision 2027 contest.
- **Resolution criterion:** The European Broadcasting Union confirms the Netherlands has withdrawn from the Eurovision 2027 contest.
- **Failure condition:** The European Broadcasting Union does not confirm the Netherlands has withdrawn from the Eurovision 2027 contest.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-11
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-05
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in Papua New Guinea between 2026-10-27 and 2026-11-03.
- **Resolution criterion:** The GDACS Alerts database carries a forest fire notification for a location in Papua New Guinea with a date between 2026-10-27 and 2026-11-03.
- **Failure condition:** The GDACS Alerts database does not carry a forest fire notification for a location in Papua New Guinea with a date between 2026-10-27 and 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-12
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-05
- **Domain:** political
- **Claim:** The CDC deputy director appointed by Trump resigns from office.
- **Resolution criterion:** The CDC confirms the resignation of the Trump-appointed deputy director.
- **Failure condition:** The CDC does not confirm the resignation of the Trump-appointed deputy director.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-13
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-05
- **Domain:** crime
- **Claim:** A man is arrested for sending suspicious powder to the US Congress.
- **Resolution criterion:** The FBI or US Capitol Police confirms an arrest for sending suspicious powder to the US Congress.
- **Failure condition:** The FBI or US Capitol Police does not confirm an arrest for sending suspicious powder to the US Congress.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260804-66
- **Issued:** 2026-08-04  ·  **Deadline:** 2026-11-06
- **Domain:** crime/security
- **Claim:** Between 2026-08-04 and 2026-11-04, the person charged with arson over the Old Trails wildfire in item 9 will be indicted or have an information filed advancing the case to Washington Superior Court.
- **Resolution criterion:** TRUE if the county Superior Court docket shows the case advanced via indictment or filed information in the window; FALSE if it remains at initial charge, or is dismissed, by 2026-11-06.
- **Failure condition:** No Washington Superior Court docket entry between 2026-08-04 and 2026-11-04 shows the case advancing beyond the original arson charge.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260804-67
- **Issued:** 2026-08-04  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** Between 2026-08-04 and 2026-11-04, the Second Circuit Court of Appeals will enter an order or ruling, on the merits or on a stay motion, in New York's case over the ICE-officer mask ban blocked in item 113.
- **Resolution criterion:** TRUE if the Second Circuit public docket shows an order or ruling on this matter within the window; FALSE if none appears by 2026-11-06.
- **Failure condition:** No Second Circuit order or ruling on this matter appears on the public docket between 2026-08-04 and 2026-11-04.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260822-44
- **Issued:** 2026-08-22  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** A single npm registry supply-chain compromise affecting 100 or more distinct packages occurs between 2026-08-24 and 2026-10-31.
- **Resolution criterion:** Two of BleepingComputer, The Hacker News, and Socket describe one npm campaign in which 100 or more distinct packages were published carrying malicious code.
- **Failure condition:** No single npm campaign inside the window reaches 100 or more compromised packages; several smaller campaigns summing past 100 do not satisfy it.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260827-13
- **Issued:** 2026-08-27  ·  **Deadline:** 2026-11-06
- **Domain:** military_conflict
- **Claim:** A temporary joint Iran-Oman maritime corridor through the Strait of Hormuz becomes operational, carrying at least one vessel transit between 2026-09-01 and 2026-10-31.
- **Resolution criterion:** The Oman News Agency or the Omani foreign ministry, and the Iranian foreign ministry, both state the corridor is in operation with at least one transit completed before 2026-11-01.
- **Failure condition:** No vessel transits a jointly administered Iran-Oman corridor under an operative agreement on or before 2026-10-31.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260827-15
- **Issued:** 2026-08-27  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** OFAC designates at least one foreign-registered company or non-Iranian-flagged vessel for facilitating Iranian oil sales, in an action dated between 2026-09-01 and 2026-10-31.
- **Resolution criterion:** The OFAC Recent Actions page or an SDN list update dated inside the window adds at least one foreign-registered entity or non-Iranian-flagged vessel under an Iran-related program tag.
- **Failure condition:** Every Iran-related OFAC designation dated inside the window names only Iran-based persons, entities, or Iranian-flagged vessels.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260901-10
- **Issued:** 2026-09-01  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** Between 2026-08-31 and 2026-10-30, the reported confirmed combined death toll for the August 2026 Nepal and Tibet floods reaches or exceeds 1000.
- **Resolution criterion:** TRUE if at least two of Reuters, AFP, Al Jazeera, or Guardian report an official combined confirmed death toll of 1000 or more for the flood event, dated within the window.
- **Failure condition:** Official confirmed combined tolls reported within the window remain below 1000.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260903-50
- **Issued:** 2026-09-03  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** The CISA KEV catalog gains at least 50 new entries with date-added values between 2026-09-08 and 2026-11-02 inclusive.
- **Resolution criterion:** MET if a count of CISA KEV catalog records whose dateAdded value falls between 2026-09-08 and 2026-11-02 inclusive reaches 50 or more.
- **Failure condition:** Fewer than 50 KEV records carry a date-added value inside that range.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260909-11
- **Issued:** 2026-09-09  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** Chris Pappas, the Democratic nominee, will win the New Hampshire US Senate general election held 2026-11-03 against Republican nominee John E. Sununu for the seat being vacated by retiring Senator Jeanne Shaheen.
- **Resolution criterion:** The Associated Press or the New Hampshire Secretary of State declares Chris Pappas the winner of the 2026-11-03 US Senate general election in New Hampshire; checked 2026-11-06.
- **Failure condition:** MISS if Sununu is declared the winner, or if the race remains uncalled by the check date.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260910-51
- **Issued:** 2026-09-10  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** The governments of the United States and Iran both announce a ceasefire or mutual suspension of military operations between 2026-09-11 and 2026-11-03.
- **Resolution criterion:** Official statements from both governments announcing a ceasefire or suspension, each dated inside the window, are carried by at least two of Reuters, AP, AFP.
- **Failure condition:** No ceasefire or suspension of hostilities is announced by both the US and Iranian governments inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260912-41
- **Issued:** 2026-09-12  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** Iran and the United States or Israel announce a ceasefire or cessation of hostilities between 2026-09-13 and 2026-11-03.
- **Resolution criterion:** Official statements from the Iranian government and from the US or Israeli government, each carried by two of Reuters, AP, BBC, Al Jazeera, announce a ceasefire taking effect on or before 2026-11-03.
- **Failure condition:** No ceasefire or cessation of hostilities is announced by the governments involved on or before 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260917-19
- **Issued:** 2026-09-17  ·  **Deadline:** 2026-11-06
- **Domain:** economics/markets
- **Claim:** Between 2026-09-18 and 2026-10-31, the US President signs an executive order or proclamation imposing new or increased tariffs applying specifically to goods originating in the European Union.
- **Resolution criterion:** TRUE if the Federal Register publishes an executive order or presidential proclamation, signed between 2026-09-18 and 2026-10-31, imposing new or increased tariff rates that apply specifically to goods originating in the European Union or its member states.
- **Failure condition:** No executive order or proclamation signed between 2026-09-18 and 2026-10-31 imposes new or increased tariffs applying specifically to EU-origin goods.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-42
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** Between 2026-09-29 and 2026-10-30, the US President or a federal agency signs or issues an order, proclamation, or rule that prohibits, restricts, or caps exports of diesel fuel from the United States. Voluntary industry export restraint does not count.
- **Resolution criterion:** whitehouse.gov, the Federal Register, or a BIS or Commerce notice shows a mandatory diesel export ban, licensing requirement, or quota signed or issued between 2026-09-29 and 2026-10-30; voluntary export restraint does not count.
- **Failure condition:** No mandatory federal restriction on diesel exports is signed or issued between 2026-09-29 and 2026-10-30.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-16
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** Between 2026-10-01 and 2026-10-31, the UK Maritime Trade Operations (UKMTO) centre publishes at least one incident or warning advisory reporting a merchant vessel attacked or struck by a projectile in the Red Sea, Bab el-Mandeb, or Gulf of Aden.
- **Resolution criterion:** TRUE if the UKMTO public advisories list at least one incident dated within the window describing an attack on or projectile strike against a merchant vessel in the Red Sea, Bab el-Mandeb, or Gulf of Aden; FALSE otherwise.
- **Failure condition:** No UKMTO advisory records an attack on or strike against a merchant vessel in those waters dated within October 2026.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-34
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** US forces strike at least one target located on Iranian land territory, including ports and Iranian-held islands, between 2026-09-30 and 2026-11-03, before the US midterm elections.
- **Resolution criterion:** True if CENTCOM or the Pentagon confirms, or AP and Reuters both report, a US strike on a target on Iranian land territory, ports or Iranian-held islands occurring between 2026-09-30 and 2026-11-03.
- **Failure condition:** No US strike hits a target on Iranian land territory, ports or Iranian-held islands between 2026-09-30 and 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-46
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** Ken Paxton wins the most votes in the Texas U.S. Senate general election held on 2026-11-03.
- **Resolution criterion:** The Texas Secretary of State results page, viewed on 2026-11-06, shows Ken Paxton with the highest vote total in the U.S. Senate race held on 2026-11-03, counting unofficial returns.
- **Failure condition:** Another candidate holds a higher vote total than Ken Paxton in the Texas Secretary of State results for the 2026-11-03 U.S. Senate race as of 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-48
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-06
- **Domain:** economics/markets
- **Claim:** The US goods and services trade deficit for September 2026, first published in the BEA and Census release scheduled for 2026-11-04, is larger than 105.6 billion dollars. Reference: August 2026 deficit of 105.6 billion dollars, released 2026-10-06.
- **Resolution criterion:** The BEA and Census release of 2026-11-04 reports a September 2026 goods and services deficit above 105.6 billion dollars, as first published. Reference: 105.6 billion dollars for August 2026, released 2026-10-06.
- **Failure condition:** The September 2026 US goods and services trade deficit, as first published on 2026-11-04, is 105.6 billion dollars or less.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-08
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** Between 2026-10-26 and 2026-11-02, a new ransomware attack will be linked to a known cybercrime group via public attribution by a cybersecurity firm.
- **Resolution criterion:** A cybersecurity firm (e.g., BleepingComputer, The Hacker News) publishes a report between 2026-10-26 and 2026-11-02 attributing a ransomware attack to a known cybercrime group (e.g., LockBit, Conti, DarkSide).
- **Failure condition:** No cybersecurity firm publishes a report attributing a ransomware attack to a known cybercrime group during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-07
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-10-27 and 2026-11-03 for a vulnerability exploited in the P7 DarkSword iOS exploit kit.
- **Resolution criterion:** The CISA KEV catalog entry for the P7 DarkSword exploit kit vulnerability has a date-added value falling within the event window.
- **Failure condition:** The CISA KEV catalog does not contain an entry for the P7 DarkSword exploit kit vulnerability with a date-added value within the event window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165716ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['P7 DarkSword'] with dateAdded in [2026-10-27..2026-11-03] across 1805 catalog rows

### KKR-20261018-24
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-06
- **Domain:** economics
- **Claim:** The S&P 500 closes below 7,500 on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Reference: 7,659.44 on 2026-10-18. The S&P 500 index settles below 7,500 on any trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** The S&P 500 closes at or above 7,500 on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-25
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire is reported in South Africa between 2026-11-02 and 2026-11-06
- **Resolution criterion:** GDACS Alerts records a forest fire event in South Africa with a date between 2026-11-02 and 2026-11-06.
- **Failure condition:** GDACS Alerts records no forest fire event in South Africa between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-26
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-06
- **Domain:** economics
- **Claim:** The 10Y US Treasury Yield closes above 5.20 on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Reference: 5.10 on 2026-10-18. The 10Y US Treasury Yield settles above 5.20 on any trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** The 10Y US Treasury Yield closes at or below 5.20 on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-27
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A significant earthquake (M5.0+) occurs in Pakistan between 2026-11-02 and 2026-11-06
- **Resolution criterion:** USGS Significant Quakes records an earthquake of magnitude 5.0 or higher in Pakistan between 2026-11-02 and 2026-11-06.
- **Failure condition:** USGS Significant Quakes records no earthquake of magnitude 5.0 or higher in Pakistan between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165716ZZ - sha256 0e0219bb491b4ddd...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-02&endtime=2026-11-07&minlatitude=23.5&maxlatitude=37.0&minlongitude=60.5&maxlongitude=77.5&minmagnitude=5.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261020-67
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** The UK government will confirm that RAF Typhoon fighter jets have arrived in Saudi Arabia between 2026-10-21 and 2026-11-03.
- **Resolution criterion:** GOV.UK or a UK Ministry of Defence statement, corroborated by Reuters or BBC, states that RAF Typhoon aircraft have arrived or are operating from Saudi territory, with the statement dated between 2026-10-21 and 2026-11-03.
- **Failure condition:** No UK government statement dated between 2026-10-21 and 2026-11-03 confirms RAF Typhoons have arrived in Saudi Arabia.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-68
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** The United States military will carry out a publicly acknowledged strike on targets inside Iranian territory between 2026-10-21 and 2026-11-03.
- **Resolution criterion:** The US Department of Defense or White House acknowledges a US strike on Iranian territory occurring between 2026-10-21 and 2026-11-03, and both Reuters and AP report it.
- **Failure condition:** No US-acknowledged strike on Iranian territory occurred between 2026-10-21 and 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-69
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** military/conflict
- **Claim:** The Houthis will carry out a missile or drone attack on Saudi territory between 2026-10-21 and 2026-11-03 that Saudi authorities or two major wire services confirm.
- **Resolution criterion:** The Saudi Ministry of Defense, or both Reuters and AP, report a Houthi missile or drone attack on Saudi territory occurring between 2026-10-21 and 2026-11-03.
- **Failure condition:** Neither Saudi authorities nor both Reuters and AP report a Houthi attack on Saudi territory occurring between 2026-10-21 and 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-70
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** France will declare a nationwide or metropolitan state of emergency by official decree between 2026-10-21 and 2026-11-03.
- **Resolution criterion:** The Journal Officiel, searchable on Legifrance, publishes a decree declaring a state of emergency covering metropolitan France or its major cities, dated between 2026-10-21 and 2026-11-03.
- **Failure condition:** No state-of-emergency decree dated between 2026-10-21 and 2026-11-03 appears in the Journal Officiel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-71
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** The CISA KEV catalog will add a Siemens product vulnerability between 2026-10-21 and 2026-11-03.
- **Resolution criterion:** The CISA KEV catalog carries at least one entry with vendorProject Siemens and a dateAdded value between 2026-10-21 and 2026-11-03 inclusive.
- **Failure condition:** No KEV entry with vendorProject Siemens has a dateAdded value between 2026-10-21 and 2026-11-03.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165717ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Siemens'] with dateAdded in [2026-10-21..2026-11-03] across 1805 catalog rows

### KKR-20261020-73
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A magnitude 7.0 or greater earthquake will strike anywhere in the world between 2026-10-21 and 2026-11-03.
- **Resolution criterion:** The USGS earthquake catalog lists at least one event of magnitude 7.0 or greater with an origin time between 2026-10-21 and 2026-11-03 UTC.
- **Failure condition:** The USGS catalog lists no event of magnitude 7.0 or greater with an origin time between 2026-10-21 and 2026-11-03 UTC.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-04
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A confirmed Ebola case is reported in Kenya between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A confirmed Ebola case is reported in Kenya by a wire service or health authority between 2026-10-28 and 2026-11-04.
- **Failure condition:** No confirmed Ebola cases are reported in Kenya during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-05
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** The UK government approves a new North Sea gas drilling license between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** The UK government approves a new North Sea gas drilling license between 2026-10-28 and 2026-11-04.
- **Failure condition:** No new North Sea gas drilling licenses are approved by the UK government during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-46
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** CISA adds a vulnerability in PHP itself to its Known Exploited Vulnerabilities catalog with a date added between 2026-10-22 and 2026-11-04.
- **Resolution criterion:** The CISA KEV catalog JSON contains an entry whose vendorProject is PHP Group or whose product is PHP, with a dateAdded value from 2026-10-22 through 2026-11-04.
- **Failure condition:** No KEV catalog entry for PHP Group or the product PHP has a dateAdded value between 2026-10-22 and 2026-11-04.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165719ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['PHP Group'] with dateAdded in [2026-10-22..2026-11-04] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261022-11
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-06
- **Domain:** economics
- **Claim:** WTI Crude closes below 95.00 USD per barrel on 2026-11-05.
- **Resolution criterion:** WTI Crude settlement price on 2026-11-05 is less than 95.00 USD.
- **Failure condition:** WTI Crude settlement price on 2026-11-05 is 95.00 USD or higher.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-01
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for a newly exploited vulnerability between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A new CVE entry appears in the CISA KEV catalog with a date-added value within the window.
- **Failure condition:** No new CVE entries are added to the CISA KEV catalog during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-02
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in Australia between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A GDACS alert with eventtype WF is published for a location in Australia within the window.
- **Failure condition:** No GDACS forest fire alerts are published for any location in Australia during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-03
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** political
- **Claim:** The Netherlands withdraws its participation from the Eurovision Song Contest 2027 between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** The European Broadcasting Union or the Dutch broadcaster confirms the withdrawal of the Netherlands from Eurovision 2027.
- **Failure condition:** The Netherlands remains registered as a participant for Eurovision 2027.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-06
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in Papua New Guinea between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A GDACS alert with eventtype WF is published for a location in Papua New Guinea within the window.
- **Failure condition:** No GDACS forest fire alerts are published for any location in Papua New Guinea during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-07
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in Malawi between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A GDACS alert with eventtype WF is published for a location in Malawi within the window.
- **Failure condition:** No GDACS forest fire alerts are published for any location in Malawi during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-08
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in China between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A GDACS alert with eventtype WF is published for a location in China within the window.
- **Failure condition:** No GDACS forest fire alerts are published for any location in China during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-09
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a location in Sudan between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** A GDACS alert with eventtype WF is published for a location in Sudan within the window.
- **Failure condition:** No GDACS forest fire alerts are published for any location in Sudan during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-14
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** CISA KEV catalog adds an exploited vulnerability with date-added between 2026-11-01 and 2026-11-04
- **Resolution criterion:** CISA KEV catalog carries a date-added value between 2026-11-01 and 2026-11-04
- **Failure condition:** CISA KEV catalog contains zero entries with date-added between 2026-11-01 and 2026-11-04
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-01
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-06
- **Domain:** economics
- **Claim:** Alphabet stock closes below $100 on a US exchange between 2026-11-02 and 2026-11-05
- **Resolution criterion:** Alphabet (GOOG) closing price is strictly less than 100 USD on a US exchange during the event window
- **Failure condition:** Alphabet stock closes at or above 100 USD on all US trading days during the event window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-02
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs between 2026-11-01 and 2026-11-04
- **Resolution criterion:** The USGS catalog records an event with magnitude 6.0 or greater occurring within the event window
- **Failure condition:** No event with magnitude 6.0 or greater is recorded by the USGS during the event window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261030-01
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-06
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for a critical vulnerability in the Linux kernel TCP stack between 2026-11-01 and 2026-11-04
- **Resolution criterion:** The CISA KEV catalog carries a date-added value for a critical vulnerability in the Linux kernel TCP stack between 2026-11-01 and 2026-11-04
- **Failure condition:** The CISA KEV catalog does not carry a date-added value for a critical vulnerability in the Linux kernel TCP stack between 2026-11-01 and 2026-11-04
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165722ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Linux'] with dateAdded in [2026-11-01..2026-11-04] across 1805 catalog rows

### KKR-20261030-08
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-06
- **Domain:** disaster
- **Claim:** The USGS reports a magnitude 6.0 or greater earthquake in the Pacific Ocean between 2026-11-01 and 2026-11-05.
- **Resolution criterion:** The USGS Significant Quakes catalog lists an event with magnitude 6.0 or greater in the Pacific Ocean with a date between 2026-11-01 and 2026-11-05.
- **Failure condition:** The USGS catalog contains no magnitude 6.0+ Pacific earthquake during the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-02
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** Between 2026-10-24 and 2026-10-31, a wildfire will be reported in the Democratic Republic of Congo with a confirmed area burned exceeding 100 km².
- **Resolution criterion:** The GDACS Alerts system will report a wildfire in the Democratic Republic of Congo with a confirmed area burned exceeding 100 km², as documented in a machine-readable alert.
- **Failure condition:** No wildfire in the Democratic Republic of Congo with a confirmed area burned exceeding 100 km² is reported in GDACS Alerts during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-15
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-07
- **Domain:** economics
- **Claim:** The US Federal Reserve announces a rate cut of at least 25 basis points at its meeting between 2026-10-29 and 2026-11-05.
- **Resolution criterion:** The Federal Reserve announces a rate cut of at least 25 basis points at its meeting between 2026-10-29 and 2026-11-05.
- **Failure condition:** The Federal Reserve does not announce a rate cut of at least 25 basis points at its meeting between 2026-10-29 and 2026-11-05.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-14
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** cyber
- **Claim:** CISA KEV catalog carries a date-added value for a CVE between 2026-10-23 and 2026-11-06
- **Resolution criterion:** The CISA KEV catalog carries a date-added value for a CVE between 2026-10-23 and 2026-11-06
- **Failure condition:** The CISA KEV catalog carries no date-added value for a CVE between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-15
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** USGS Significant Quakes records an M6.0+ event in Panama between 2026-10-23 and 2026-11-06
- **Resolution criterion:** USGS Significant Quakes records an M6.0+ event in Panama between 2026-10-23 and 2026-11-06
- **Failure condition:** USGS Significant Quakes does not record an M6.0+ event in Panama between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-16
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** USGS Significant Quakes records an M6.0+ event in Russia between 2026-10-23 and 2026-11-06
- **Resolution criterion:** USGS Significant Quakes records an M6.0+ event in Russia between 2026-10-23 and 2026-11-06
- **Failure condition:** USGS Significant Quakes does not record an M6.0+ event in Russia between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-17
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green flood alert in Argentina between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green flood alert in Argentina between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green flood alert in Argentina between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-18
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green forest fire notification in Mozambique between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green forest fire notification in Mozambique between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green forest fire notification in Mozambique between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-19
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green forest fire notification in Papua New Guinea between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green forest fire notification in Papua New Guinea between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green forest fire notification in Papua New Guinea between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-20
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green forest fire notification in Malawi between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green forest fire notification in Malawi between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green forest fire notification in Malawi between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-21
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green forest fire notification in The Democratic Republic of Congo between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green forest fire notification in The Democratic Republic of Congo between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green forest fire notification in The Democratic Republic of Congo between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-22
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** GDACS Alerts issues a Green notification for tropical cyclone ONE-26 between 2026-10-23 and 2026-11-06
- **Resolution criterion:** GDACS Alerts issues a Green notification for tropical cyclone ONE-26 between 2026-10-23 and 2026-11-06
- **Failure condition:** GDACS Alerts does not issue a Green notification for tropical cyclone ONE-26 between 2026-10-23 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-14
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-07
- **Domain:** cyber
- **Claim:** A major cyberattack disrupts power grid operations in France between 2026-10-28 and 2026-11-04.
- **Resolution criterion:** Two independent wire services report a cyberattack disrupting power grid operations in France during the event window.
- **Failure condition:** No major cyberattack disrupting power grid operations in France is reported by two independent wire services during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-08
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-07
- **Domain:** cyber
- **Claim:** Between 2026-10-30 and 2026-11-05, a cyberattack exploiting the Brotli decoder flaw (CVE-2026-110447) will lead to a confirmed remote code execution on a system used by a major financial institution, as verified by a public security advisory.
- **Resolution criterion:** A confirmed remote code execution due to the Brotli decoder flaw (CVE-2026-110447) occurs on a system used by a major financial institution between 2026-10-30 and 2026-11-05, as verified by a public security advisory.
- **Failure condition:** No confirmed remote code execution due to the Brotli decoder flaw (CVE-2026-110447) on a system used by a major financial institution between 2026-10-30 and 2026-11-05, as verified by a public security advisory.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-02
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-07
- **Domain:** disaster
- **Claim:** Between 2026-10-26 and 2026-11-03, a major earthquake of magnitude 6.5 or higher occurs in the Bonin Islands, Japan region, with a depth of less than 100 km, as confirmed by USGS Significant Quakes and GDACS Alerts.
- **Resolution criterion:** Between 2026-10-26 and 2026-11-03, a magnitude 6.5 or higher earthquake occurs in the Bonin Islands, Japan region with a depth of less than 100 km, as confirmed by USGS Significant Quakes and GDACS Alerts.
- **Failure condition:** No magnitude 6.5 or higher earthquake with depth <100 km occurs in the Bonin Islands, Japan region between 2026-10-26 and 2026-11-03, as confirmed by USGS and GDACS.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260831-29
- **Issued:** 2026-08-31  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds at least one entry naming WordPress or a WordPress plugin or theme, with a dateAdded value between 2026-09-07 and 2026-11-06.
- **Resolution criterion:** TRUE if the CISA KEV catalog JSON, fetched on 2026-11-09, contains at least one record whose vendorProject or product field references WordPress or a WordPress plugin or theme, and whose dateAdded falls between 2026-09-07 and 2026-11-06 inclusive.
- **Failure condition:** No KEV record carrying a dateAdded in that range references WordPress or a WordPress plugin or theme.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165723ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['WordPress'] with dateAdded in [2026-09-07..2026-11-06] across 1805 catalog rows - CVE-2026-119977, CVE-2026-87902

### KKR-20260903-51
- **Issued:** 2026-09-03  ·  **Deadline:** 2026-11-09
- **Domain:** crime_security
- **Claim:** Between 2026-09-04 and 2026-11-04, Ukraine issues a notice of suspicion against at least one serving SBU or HUR officer over the Kyiv inter-agency shootout.
- **Resolution criterion:** MET if the Prosecutor General office, the SBU, or the State Bureau of Investigation publicly announces a notice of suspicion naming a serving SBU or HUR officer in connection with the Kyiv shootout.
- **Failure condition:** No Ukrainian prosecuting body announces a notice of suspicion against a serving SBU or HUR officer over that incident inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260916-49
- **Issued:** 2026-09-16  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** WTI crude oil, as the EIA Cushing spot price in FRED series DCOILWTICO, closes below 90.00 dollars per barrel on at least one trading day between 2026-09-17 and 2026-10-30. Reference: 101.87 on the packet date.
- **Resolution criterion:** TRUE if FRED series DCOILWTICO shows a daily value below 90.00 for any date between 2026-09-17 and 2026-10-30; otherwise FALSE. Reference: 101.87 WTI on the packet date, per the packet market snapshot.
- **Failure condition:** The WTI Cushing spot price closed at or above 90.00 dollars per barrel on every trading day from 2026-09-17 through 2026-10-30.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260917-36
- **Issued:** 2026-09-17  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** The Bank of England MPC raises Bank Rate above 3.75 percent at its scheduled announcement on 2026-11-05. Reference: Bank Rate 3.75 percent at seal on 2026-09-17.
- **Resolution criterion:** The Bank of England Monetary Policy Summary dated 2026-11-05 announces Bank Rate above 3.75 percent, and Bank of England database series IUDBEDR for 2026-11-06 exceeds 3.75. Reference: 3.75 percent at seal.
- **Failure condition:** The MPC decision announced 2026-11-05 leaves Bank Rate at or below 3.75 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-46
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-09
- **Domain:** political
- **Claim:** USTR will publish a press release, fact sheet, or Federal Register notice describing specific terms of a US-China trade agreement or framework, following USTR Greer's 2026-09-25 statement that details were coming, between 2026-10-02 and 2026-11-06.
- **Resolution criterion:** USTR (ustr.gov) or the Federal Register carries a press release, fact sheet, or notice describing specific US-China trade terms, dated between 2026-10-02 and 2026-11-06.
- **Failure condition:** No USTR press release, fact sheet, or Federal Register notice describing specific US-China trade terms is published between 2026-10-02 and 2026-11-06; a verbal briefing or unofficial leak alone does not satisfy this.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261001-46
- **Issued:** 2026-10-01  ·  **Deadline:** 2026-11-09
- **Domain:** political
- **Claim:** In the Israeli Knesset election held on 2026-10-27, Likud wins strictly more seats than any other single list.
- **Resolution criterion:** Israeli Central Elections Committee seat results for the 2026-10-27 election show Likud with more seats than every other list; a tie for first place resolves false.
- **Failure condition:** Another list wins as many or more Knesset seats as Likud in the 2026-10-27 election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261002-25
- **Issued:** 2026-10-02  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** The BLS Employment Situation release scheduled for 2026-11-06 reports an October 2026 unemployment rate of 4.3 percent or higher (Reference: 4.2 percent for September 2026, 4.175 unrounded, at packet seal).
- **Resolution criterion:** TRUE if the BLS Employment Situation for October 2026, published 2026-11-06, shows a seasonally adjusted unemployment rate of 4.3 percent or higher (FRED UNRATE first release). Reference: 4.2 percent for September 2026.
- **Failure condition:** The October 2026 seasonally adjusted unemployment rate as first published by BLS is 4.2 percent or lower.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-16
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** CISA adds the GitLab AI Gateway vulnerability CVE-2026-90970 to its Known Exploited Vulnerabilities catalog between 2026-10-04 and 2026-11-06.
- **Resolution criterion:** True if the CISA KEV catalog lists CVE-2026-90970 with a date-added value between 2026-10-04 and 2026-11-06.
- **Failure condition:** CVE-2026-90970 is not in the KEV catalog with a date-added value between 2026-10-04 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165725ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-90970'] with dateAdded in [2026-10-04..2026-11-06] across 1805 catalog rows

### KKR-20261003-17
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** At least one Atlantic basin tropical cyclone reaches hurricane strength between 2026-10-05 and 2026-11-06.
- **Resolution criterion:** True if National Hurricane Center advisories or best-track data show any Atlantic basin system with sustained winds of 64 knots or more on a date between 2026-10-05 and 2026-11-06.
- **Failure condition:** No Atlantic basin system attains sustained winds of 64 knots between 2026-10-05 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-03
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** Between 2026-10-26 and 2026-11-02, a major earthquake with magnitude 6.0 or higher will be recorded by the USGS in the Pacific Northwest.
- **Resolution criterion:** The USGS Significant Quakes database will record an earthquake with magnitude 6.0 or higher in the Pacific Northwest (defined as Washington, Oregon, or adjacent offshore zones) between 2026-10-26 and 2026-11-02.
- **Failure condition:** No earthquake of magnitude 6.0 or higher is recorded in the Pacific Northwest by the USGS during the event window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165726ZZ - sha256 1e6d3d167d137d5b...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-26&endtime=2026-11-03&minlatitude=42.0&maxlatitude=49.5&minlongitude=-125.0&maxlongitude=-116.5&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261007-65
- **Issued:** 2026-10-07  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** CISA adds at least one Atlassian vulnerability to the Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-07 and 2026-11-06.
- **Resolution criterion:** TRUE if the CISA KEV catalog carries an entry with vendorProject Atlassian and a dateAdded value between 2026-10-07 and 2026-11-06 inclusive.
- **Failure condition:** CISA adds no Atlassian vulnerability to the KEV catalog with a date-added value between 2026-10-07 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165727ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Atlassian'] with dateAdded in [2026-10-07..2026-11-06] across 1805 catalog rows - CVE-2026-21589

### KKR-20261007-69
- **Issued:** 2026-10-07  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** Between 2026-10-07 and 2026-11-06, the cumulative count of laboratory-confirmed Ebola disease cases in Kenya reaches at least 2.
- **Resolution criterion:** TRUE if WHO Disease Outbreak News or the Kenya Ministry of Health reports at least 2 cumulative laboratory-confirmed Ebola disease cases in Kenya, with the count reached between 2026-10-07 and 2026-11-06.
- **Failure condition:** Kenya records fewer than 2 cumulative laboratory-confirmed Ebola disease cases through 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-64
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** CISA adds a Citrix NetScaler ADC or Gateway vulnerability to the Known Exploited Vulnerabilities catalog between 2026-10-09 and 2026-11-06, following the new NetScaler RCE flaw reported on 2026-10-09.
- **Resolution criterion:** TRUE if the CISA KEV catalog contains an entry with vendorProject Citrix, a product naming NetScaler ADC or NetScaler Gateway, and a dateAdded value between 2026-10-09 and 2026-11-06; otherwise FALSE.
- **Failure condition:** No Citrix NetScaler ADC or Gateway vulnerability is added to the CISA KEV catalog between 2026-10-09 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165729ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Citrix', 'NetScaler ADC', 'NetScaler Gateway'] with dateAdded in [2026-10-09..2026-11-06] across 1805 catalog rows

### KKR-20261009-68
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** The President approves a major disaster declaration (FEMA type DR) for Florida for Hurricane Isaias between 2026-10-09 and 2026-11-06.
- **Resolution criterion:** TRUE if the OpenFEMA Disaster Declarations Summaries dataset lists a DR declaration for state FL whose title names Hurricane Isaias, with a declarationDate between 2026-10-09 and 2026-11-06; otherwise FALSE.
- **Failure condition:** No major disaster declaration for Florida covering Hurricane Isaias is approved between 2026-10-09 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261010-09
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes above 100.00 on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** The closing price of WTI Crude is above 100.00 on at least one trading day between 2026-11-02 and 2026-11-06. Reference: 91.85 on the packet date
- **Failure condition:** WTI Crude closes at or below 100.00 on every trading day between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261010-24
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** The S&P 500 index closes at or above 10,000 on the Nasdaq exchange between 2026-11-02 and 2026-11-06. Reference: 7,811.54 on the packet date.
- **Resolution criterion:** The S&P 500 index closing value on the Nasdaq exchange is 10,000 or higher on at least one day between 2026-11-02 and 2026-11-06.
- **Failure condition:** The S&P 500 index closing value remains below 10,000 on every day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-08
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-09
- **Domain:** military_conflict
- **Claim:** A Houthi strike hits a target in Saudi Arabia between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** Two or more wire services report a Houthi strike hitting a target in Saudi Arabia between 2026-11-02 and 2026-11-06.
- **Failure condition:** No wire services report a Houthi strike hitting a target in Saudi Arabia between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-09
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** The USGS catalog records a magnitude 7.0 or greater earthquake in Panama between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The USGS catalog records a magnitude 7.0 or greater earthquake in Panama between 2026-11-02 and 2026-11-06.
- **Failure condition:** The USGS catalog does not record a magnitude 7.0 or greater earthquake in Panama between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-10
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-09
- **Domain:** political
- **Claim:** Polish authorities formally indict Prime Minister Donald Tusk for the alleged assassination plot between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** Polish authorities formally indict Prime Minister Donald Tusk for the alleged assassination plot between 2026-11-02 and 2026-11-06.
- **Failure condition:** Polish authorities do not formally indict Prime Minister Donald Tusk for the alleged assassination plot between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-19
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes above 95.00 on at least one trading day between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** WTI Crude closes above 95.00 on at least one trading day between 2026-11-02 and 2026-11-06. Reference: 93.94 on the packet date.
- **Failure condition:** WTI Crude does not close above 95.00 on any trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-40
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-09
- **Domain:** military/conflict
- **Claim:** SpaceX or the Ukrainian government publicly states that the restriction on Ukrainian military Starlink access reported on 2026-10-14 has been lifted or reversed, with the statement dated between 2026-10-15 and 2026-11-04.
- **Resolution criterion:** Two major outlets report a SpaceX or Ukrainian government statement, dated between 2026-10-15 and 2026-11-04, that the Starlink restriction on Ukrainian military access reported on 2026-10-14 was lifted or reversed.
- **Failure condition:** No SpaceX or Ukrainian government announcement dated between 2026-10-15 and 2026-11-04 states that the Starlink restriction on Ukrainian military access has been lifted or reversed.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-51
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds at least one Langflow entry with a dateAdded value between 2026-10-15 and 2026-11-05.
- **Resolution criterion:** The CISA KEV JSON feed carries an entry whose vendorProject or product field is Langflow and whose dateAdded value falls from 2026-10-15 through 2026-11-05 inclusive.
- **Failure condition:** CISA adds no Langflow vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded value from 2026-10-15 through 2026-11-05.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-13
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The Nasdaq closes below 25,000 on a weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The Nasdaq closes below 25,000 on a weekday between 2026-11-02 and 2026-11-06. Reference: 26,140.03 on the packet date.
- **Failure condition:** The Nasdaq does not close below 25,000 on any weekday between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-11
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes below 90.00 on the NYMEX between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** Reference: 95.81 on the packet date. WTI Crude closes below 90.00 on the NYMEX on any trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** WTI Crude closes at or above 90.00 on the NYMEX on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261022-06
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** Between 2026-10-30 and 2026-11-06, a major earthquake of magnitude 7.0 or higher occurs in the Pacific Ring of Fire, as confirmed by the USGS Significant Quakes feed with a magnitude of 7.0 or greater and a location within the Ring of Fire.
- **Resolution criterion:** The USGS Significant Quakes feed reports a magnitude 7.0 or greater earthquake with a location within the Pacific Ring of Fire between 2026-10-30 and 2026-11-06.
- **Failure condition:** The USGS Significant Quakes feed does not report a magnitude 7.0 or greater earthquake with a location within the Pacific Ring of Fire between 2026-10-30 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261022-15
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-09
- **Domain:** military_conflict
- **Claim:** A Houthi attack on a commercial shipping vessel in the Red Sea or Gulf of Aden results in at least one fatality between 2026-10-29 and 2026-11-05.
- **Resolution criterion:** Two independent wire services report a Houthi attack on a commercial vessel in the Red Sea or Gulf of Aden with at least one fatality.
- **Failure condition:** No Houthi attack on a commercial vessel in the Red Sea or Gulf of Aden results in at least one fatality by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261022-16
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** The USGS records a magnitude 6.0 or greater earthquake in China between 2026-10-29 and 2026-11-05.
- **Resolution criterion:** The USGS earthquake catalog lists an event with magnitude 6.0 or greater in China within the window.
- **Failure condition:** The USGS earthquake catalog lists no event with magnitude 6.0 or greater in China within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-04
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** CISA adds at least one PHP vulnerability from the October 2026 PHP2Shell disclosure to its Known Exploited Vulnerabilities catalog with dateAdded between 2026-10-22 and 2026-11-05.
- **Resolution criterion:** The CISA KEV catalog JSON contains at least one entry whose vendorProject or product field names PHP and whose dateAdded is between 2026-10-22 and 2026-11-05 inclusive.
- **Failure condition:** No KEV entry naming PHP carries a dateAdded between 2026-10-22 and 2026-11-05 inclusive.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-31
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** Following reported exploitation of the PHP2Shell flaws, the CISA KEV catalog adds at least one entry whose vendorProject or product field contains PHP, with a dateAdded value between 2026-10-22 and 2026-11-05.
- **Resolution criterion:** Fetch the CISA known exploited vulnerabilities JSON catalog after the deadline; true if any entry has vendorProject or product containing PHP and dateAdded from 2026-10-22 through 2026-11-05 inclusive.
- **Failure condition:** No KEV entry with vendorProject or product containing PHP has a dateAdded value from 2026-10-22 through 2026-11-05.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165731ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Fetch'] with dateAdded in [2026-10-22..2026-11-05] across 1805 catalog rows

### KKR-20261023-33
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** military/conflict
- **Claim:** At least one person is killed inside Saudi Arabia by a Houthi missile or drone attack occurring between 2026-10-23 and 2026-11-05.
- **Resolution criterion:** At least two of Reuters, AP, AFP and BBC report one or more deaths inside Saudi Arabia from a Houthi missile or drone strike dated 2026-10-23 through 2026-11-05 inclusive.
- **Failure condition:** No person is killed inside Saudi Arabia by a Houthi missile or drone attack occurring from 2026-10-23 through 2026-11-05.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-36
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** USGS lists an earthquake of magnitude 6.0 or greater, other than event us6000u43g, within 300 km of that event epicenter with origin time between 2026-10-23 and 2026-11-05 UTC.
- **Resolution criterion:** Query the USGS ComCat catalog after the deadline; true if any event other than us6000u43g with magnitude 6.0 or greater lies within 300 km of its epicenter with origin time 2026-10-23 through 2026-11-05 UTC.
- **Failure condition:** No earthquake of magnitude 6.0 or greater other than us6000u43g occurs within 300 km of its epicenter from 2026-10-23 through 2026-11-05 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165731ZZ - sha256 2d675ed16451e874...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-23&endtime=2026-11-06&latitude=32.3376&longitude=93.7837&maxradiuskm=300&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261023-67
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes below 95.00 on at least one weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The closing price of WTI Crude is below 95.00 on at least one trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** WTI Crude closes at or above 95.00 on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-69
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The 10-year US Treasury yield closes above 5.20 on at least one weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The closing value of the 10-year US Treasury yield is above 5.20 on at least one trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** The 10-year US Treasury yield closes at or below 5.20 on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165733ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 4.95 on 2026-11-03; threshold > 5.20; 0 day(s) satisfying

### KKR-20261023-71
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The 10-year US Treasury yield closes below 4.80 on at least one weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The closing value of the 10-year US Treasury yield is below 4.80 on at least one trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** The 10-year US Treasury yield closes at or above 4.80 on every trading day between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165733ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; min BC_10YEAR 4.84 on 2026-11-05; threshold < 4.80; 0 day(s) satisfying

### KKR-20261023-73
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-09
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for the Arista VeloCloud SQL Injection zero-day between 2026-11-01 and 2026-11-07
- **Resolution criterion:** The CISA KEV catalog carries a date-added value for the Arista VeloCloud SQL Injection zero-day between 2026-11-01 and 2026-11-07
- **Failure condition:** The CISA KEV catalog does not carry the date-added value for the Arista VeloCloud SQL Injection zero-day between 2026-11-01 and 2026-11-07
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165734ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Arista VeloCloud SQL', 'Injection'] with dateAdded in [2026-11-01..2026-11-07] across 1805 catalog rows

### KKR-20261024-10
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** A magnitude 6.5 or greater earthquake occurs in Vanuatu between 2026-11-02 and 2026-11-06
- **Resolution criterion:** The USGS Significant Quakes catalog carries an event with magnitude 6.5 or greater in Vanuatu with an event date between 2026-11-02 and 2026-11-06
- **Failure condition:** The USGS Significant Quakes catalog does not carry an event with magnitude 6.5 or greater in Vanuatu with an event date between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165734ZZ - sha256 04abce185bfe33ce...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-02&endtime=2026-11-07&minlatitude=-20.5&maxlatitude=-13.0&minlongitude=166.0&maxlongitude=170.5&minmagnitude=6.5
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261024-11
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-09
- **Domain:** military
- **Claim:** Israel imposes a full military lockdown on the West Bank between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Two wire services report that Israel imposes a full military lockdown on the West Bank with an effective date between 2026-11-02 and 2026-11-06
- **Failure condition:** Israel does not impose a full military lockdown on the West Bank with an effective date between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-12
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-09
- **Domain:** military
- **Claim:** Iran conducts a kinetic strike on a US warship in the Strait of Hormuz between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Two wire services report that Iran conducts a kinetic strike on a US warship in the Strait of Hormuz with an event date between 2026-11-02 and 2026-11-06
- **Failure condition:** Iran does not conduct a kinetic strike on a US warship in the Strait of Hormuz with an event date between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-13
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** A magnitude 7.0 or greater earthquake occurs in China between 2026-11-02 and 2026-11-06
- **Resolution criterion:** The USGS Significant Quakes catalog carries an event with magnitude 7.0 or greater in China with an event date between 2026-11-02 and 2026-11-06
- **Failure condition:** The USGS Significant Quakes catalog does not carry an event with magnitude 7.0 or greater in China with an event date between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-04
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The US 10-year Treasury yield closes above 5.10 percent on any day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** The closing yield for the US 10-year Treasury note exceeds 5.10 percent
- **Failure condition:** The closing yield for the US 10-year Treasury note remains at or below 5.10 percent through 2026-11-06
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165735ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 4.95 on 2026-11-03; threshold > 5.10; 0 day(s) satisfying

### KKR-20261026-07
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes above 115.00 on a weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** WTI Crude closes above 115.00 on a weekday between 2026-11-02 and 2026-11-06. Reference: 100.93 on the packet date.
- **Failure condition:** WTI Crude does not close above 115.00 on any weekday in the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-10
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The S&P 500 closes below 7,500 on a weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The S&P 500 closes below 7,500 on a weekday between 2026-11-02 and 2026-11-06. Reference: 7695.16 on the packet date.
- **Failure condition:** The S&P 500 does not close below 7,500 on any weekday in the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-16
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 105.00 on the NYMEX on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** The NYMEX settlement data shows WTI Crude closing price above 105.00 on at least one trading day between 2026-11-02 and 2026-11-06. Reference: 100.93 on the packet date
- **Failure condition:** The NYMEX settlement data shows WTI Crude closing price at or below 105.00 on every trading day between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-18
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-09
- **Domain:** political
- **Claim:** The UK Labour Party wins the London Mayor election on 2026-11-06
- **Resolution criterion:** The UK Electoral Commission publishes the official result declaring the Labour Party candidate the winner of the London Mayor election on 2026-11-06
- **Failure condition:** The UK Electoral Commission publishes the official result declaring a candidate from a party other than Labour the winner of the London Mayor election on 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-05
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury yield closes above 5.10 percent on any trading day between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The 10-year US Treasury yield closing value is strictly greater than 5.10 on any trading day in the window.
- **Failure condition:** The 10-year US Treasury yield closing value is 5.10 or lower on every trading day in the window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165735ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 4.95 on 2026-11-03; threshold > 5.10; 0 day(s) satisfying

### KKR-20261027-15
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude closes below 98.00 on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Reference: 100.01 on the packet date. WTI Crude settlement price is below 98.00 on at least one trading day between 2026-11-02 and 2026-11-06
- **Failure condition:** WTI Crude settlement price is 98.00 or higher on every trading day between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-18
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** The 10Y US Treasury Yield closes above 5.10 on at least one trading day between 2026-11-02 and 2026-11-06
- **Resolution criterion:** Reference: 4.98 on the packet date. 10Y US Treasury Yield closing value is above 5.10 on at least one trading day between 2026-11-02 and 2026-11-06
- **Failure condition:** 10Y US Treasury Yield closing value is 5.10 or lower on every trading day between 2026-11-02 and 2026-11-06
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261028-09
- **Issued:** 2026-10-28  ·  **Deadline:** 2026-11-09
- **Domain:** political
- **Claim:** The Federal Election Commission (FEC) website is offline for more than 48 continuous hours between 2026-11-01 and 2026-11-07.
- **Resolution criterion:** Public monitoring confirms the FEC website is inaccessible for more than 48 continuous hours.
- **Failure condition:** Public monitoring confirms the FEC website is accessible for more than 48 continuous hours.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261028-11
- **Issued:** 2026-10-28  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake is recorded by the USGS between 2026-11-01 and 2026-11-07.
- **Resolution criterion:** A magnitude 5.0 or greater earthquake is recorded by the USGS between 2026-11-01 and 2026-11-07.
- **Failure condition:** The USGS records no earthquakes of magnitude 5.0 or greater between 2026-11-01 and 2026-11-07.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261028-12
- **Issued:** 2026-10-28  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** A tropical cyclone with maximum sustained winds of at least 39 mph is recorded by GDACS between 2026-11-01 and 2026-11-07.
- **Resolution criterion:** A tropical cyclone with maximum sustained winds of at least 39 mph is recorded by GDACS between 2026-11-01 and 2026-11-07.
- **Failure condition:** GDACS records no tropical cyclones with maximum sustained winds of at least 39 mph between 2026-11-01 and 2026-11-07.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261028-13
- **Issued:** 2026-10-28  ·  **Deadline:** 2026-11-09
- **Domain:** disaster
- **Claim:** A forest fire is recorded by GDACS between 2026-11-01 and 2026-11-07.
- **Resolution criterion:** A forest fire is recorded by GDACS between 2026-11-01 and 2026-11-07.
- **Failure condition:** GDACS records no forest fires between 2026-11-01 and 2026-11-07.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261030-07
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** Reddit shares close below 100.00 on the NYSE between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The closing price of Reddit (RDDT) on the NYSE falls below 100.00 on any trading day between 2026-11-02 and 2026-11-06.
- **Failure condition:** Reddit shares close at 100.00 or above on all trading days in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261031-01
- **Issued:** 2026-10-31  ·  **Deadline:** 2026-11-09
- **Domain:** economics
- **Claim:** WTI Crude Oil closes above 110.00 USD per barrel on at least one trading day between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** The closing price of WTI Crude Oil is greater than 110.00 USD on any day in the event window.
- **Failure condition:** WTI Crude Oil closes below 110.00 USD on every trading day in the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261031-04
- **Issued:** 2026-10-31  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 110.00 on any weekday between 2026-11-02 and 2026-11-06. Reference: 104.12 on the packet date.
- **Resolution criterion:** The WTI Crude settlement price is strictly greater than 110.00 on at least one day within the event window.
- **Failure condition:** The WTI Crude settlement price is 110.00 or lower on every weekday between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261101-05
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 110.00 on a weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** WTI Crude closes above 110.00 on a weekday between 2026-11-02 and 2026-11-06. Reference: 104.12 on the packet date.
- **Failure condition:** WTI Crude does not close above 110.00 on any weekday between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261102-07
- **Issued:** 2026-11-02  ·  **Deadline:** 2026-11-09
- **Domain:** economics/markets
- **Claim:** WTI Crude settles below 90.00 USD per barrel on the New York Mercantile Exchange on any weekday between 2026-11-02 and 2026-11-06.
- **Resolution criterion:** WTI Crude settles below 90.00 USD per barrel on the New York Mercantile Exchange on any weekday between 2026-11-02 and 2026-11-06. Reference: 97.31 USD on the packet date.
- **Failure condition:** WTI Crude does not settle below 90.00 USD per barrel on any weekday between 2026-11-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260806-08
- **Issued:** 2026-08-06  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Abdul El-Sayed will win the 2026 Michigan US Senate general election held on 2026-11-03.
- **Resolution criterion:** True if official Michigan certified results or an AP race call name Abdul El-Sayed the winner of the Michigan US Senate general election, checked 2026-11-10; false otherwise.
- **Failure condition:** El-Sayed is not certified or called as the winner of the Michigan Senate general election by 2026-11-10, whether another candidate wins or the race remains uncalled.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260901-01
- **Issued:** 2026-09-01  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** The Federal Register publishes at least one Presidential Document adjusting duties on steel or aluminum imports into the United States, with a publication date between 2026-09-08 and 2026-11-06.
- **Resolution criterion:** TRUE if federalregister.gov lists at least one document of type Presidential Document, published between 2026-09-08 and 2026-11-06 inclusive, whose title or subject references adjusting imports of steel or aluminum into the United States, checked on 2026-11-10.
- **Failure condition:** No Presidential Document adjusting steel or aluminum import duties carries a Federal Register publication date inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260903-48
- **Issued:** 2026-09-03  ·  **Deadline:** 2026-11-10
- **Domain:** economics_markets
- **Claim:** ICE Brent front-month futures settle at or below 88.00 dollars per barrel on at least one trading day between 2026-09-08 and 2026-11-06. Reference: 96.70 on the packet date.
- **Resolution criterion:** MET if the ICE published settlement price for the Brent front-month contract is 88.00 dollars or lower on any trading day between 2026-09-08 and 2026-11-06 inclusive.
- **Failure condition:** Every ICE Brent front-month settlement inside the window prints above 88.00 dollars per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260908-27
- **Issued:** 2026-09-08  ·  **Deadline:** 2026-11-10
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds CVE-2026-44756 (SAP Kernel OVERPASS) or CVE-2026-58240 (SAP NetWeaver Message Server S4GET) with a dateAdded value between 2026-09-08 and 2026-11-06.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed at the deadline contains an entry for CVE-2026-44756 or CVE-2026-58240 with dateAdded between 2026-09-08 and 2026-11-06 inclusive; FALSE otherwise.
- **Failure condition:** At the deadline the KEV catalog carries neither CVE-2026-44756 nor CVE-2026-58240 with a dateAdded on or before 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260908-55
- **Issued:** 2026-09-08  ·  **Deadline:** 2026-11-10
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog carries at least one SAP vendor CVE with a dateAdded value between 2026-09-09 and 2026-11-06.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains an entry with vendorProject SAP whose dateAdded field falls between 2026-09-09 and 2026-11-06 inclusive.
- **Failure condition:** No SAP entry in the KEV catalog carries a dateAdded inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260909-08
- **Issued:** 2026-09-09  ·  **Deadline:** 2026-11-10
- **Domain:** economics/markets
- **Claim:** ICE Brent crude will settle at or above 110.00 USD per barrel on at least one trading day between 2026-09-10 and 2026-11-06. Reference: 101.13 USD per barrel on the packet date of 2026-09-09.
- **Resolution criterion:** ICE Brent front-month futures settlement price, as reported by ICE, the EIA, or a Reuters/Bloomberg market-close report, reaches or exceeds 110.00 USD per barrel on any trading day in the window; checked against the settlement record on 2026-11-10.
- **Failure condition:** MISS if the ICE Brent settlement price never reaches 110.00 USD per barrel on any trading day in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260917-22
- **Issued:** 2026-09-17  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Between 2026-09-28 and 2026-11-06, the Riksdag approves a prime minister nominated by the speaker following the September 2026 Swedish general election.
- **Resolution criterion:** TRUE if the Riksdag voting record on riksdagen.se shows a prime minister vote held between 2026-09-28 and 2026-11-06 in which fewer than 175 members voted no, so that the nominee was approved.
- **Failure condition:** No Riksdag prime minister vote in which fewer than 175 members vote no is held between 2026-09-28 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260918-49
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-10
- **Domain:** cyber
- **Claim:** CISA adds a CVE for the Microsoft Azure AI Foundry flaw described in the September 18, 2026 report, CVSS 10.0 and already patched by Microsoft, to its Known Exploited Vulnerabilities catalog between 2026-09-25 and 2026-11-06.
- **Resolution criterion:** TRUE if the CISA KEV catalog lists an Azure AI Foundry CVE with a dateAdded value between 2026-09-25 and 2026-11-06; checked 2026-11-10 against cisa.gov/known-exploited-vulnerabilities-catalog.
- **Failure condition:** No Azure AI Foundry CVE appears in the CISA KEV catalog with a dateAdded in the stated window as of 2026-11-10.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165736ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Azure AI Foundry'] with dateAdded in [2026-09-25..2026-11-06] across 1805 catalog rows

### KKR-20260918-53
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Republicans retain majority control of the U.S. Senate after the November 3, 2026 election.
- **Resolution criterion:** TRUE if Republicans hold 51 or more Senate seats, or 50 seats with the Vice President breaking ties, per AP or major-network calls after the November 3, 2026 election; checked 2026-11-10.
- **Failure condition:** Democrats and Democratic-caucusing independents hold 51 or more Senate seats as of 2026-11-10, ending Republican Senate control.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260922-47
- **Issued:** 2026-09-22  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Russia and Ukraine both publicly confirm an active moratorium on strikes against energy infrastructure, sustained for at least 5 consecutive days, at some point between 2026-09-23 and 2026-11-06.
- **Resolution criterion:** True if statements from both the Russian and Ukrainian governments or their authorized spokespeople, reported by Reuters or AP, confirm an energy-infrastructure strike moratorium holding for 5 or more consecutive days within the window; false otherwise.
- **Failure condition:** No 5-consecutive-day energy strike moratorium is confirmed by both governments within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260922-48
- **Issued:** 2026-09-22  ·  **Deadline:** 2026-11-10
- **Domain:** crime_security
- **Claim:** The armed group responsible for the 15 deaths in the Far North Cameroon raid conducts a further attack on a populated locality in Far North Region, Cameroon, between 2026-09-23 and 2026-11-06.
- **Resolution criterion:** True if two or more of Reuters, AP, or Al Jazeera report a further attack by the same or an affiliated armed group on a populated locality in Far North Region within the window; false otherwise.
- **Failure condition:** No further attack on a populated locality in Far North Region by this armed group is corroborated by two or more of the named outlets within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-13
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-10
- **Domain:** crime/security
- **Claim:** Between 2026-09-25 and 2026-11-06 Polish authorities (National Prosecutor Office, ABW, or police) announce the detention or formal charging of at least one person in connection with the 2026-09-23 fire at the Exatel-operated Starlink ground station at Wola Krobowska.
- **Resolution criterion:** TRUE if between 2026-09-25 and 2026-11-06 Polish prosecutors, ABW, or police announce a detention or formal charge tied specifically to the Wola Krobowska station fire, reported by PAP, Reuters, or AP; FALSE otherwise.
- **Failure condition:** No detention or formal charge tied to the Wola Krobowska station fire is announced by Polish authorities between 2026-09-25 and 2026-11-06, a finding of accidental cause or an unattributed investigation update not counting.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-15
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-10
- **Domain:** disaster
- **Claim:** Between 2026-09-26 and 2026-11-06, the President issues a Major Disaster Declaration for the State of Hawaii for Hurricane Nolo, as listed in the FEMA disaster declarations database.
- **Resolution criterion:** TRUE if the FEMA declarations database on fema.gov lists a Major Disaster Declaration (DR number) for Hawaii whose incident description names Nolo or its late-September 2026 rainfall, declared between 2026-09-26 and 2026-11-06.
- **Failure condition:** MISS if, at the deadline, no Major Disaster Declaration for Hawaii attributable to Nolo appears in the FEMA declarations database with a declaration date inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-28
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-10
- **Domain:** military/conflict
- **Claim:** The Ethiopian federal government declares a new state of emergency covering Tigray, Afar, Amhara or the whole country between 2026-09-26 and 2026-11-06.
- **Resolution criterion:** TRUE if Reuters, AP or AFP reports that the Ethiopian Council of Ministers or federal parliament declared or approved a new state of emergency covering Tigray, Afar, Amhara or all of Ethiopia between 2026-09-26 and 2026-11-06; otherwise FALSE.
- **Failure condition:** The Ethiopian federal government declares no new state of emergency covering Tigray, Afar, Amhara or the whole country between 2026-09-26 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-29
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-10
- **Domain:** military/conflict
- **Claim:** Between 2026-09-26 and 2026-11-06, Pakistan or Turkiye officially announces strikes on Houthi targets or a deployment of additional combat or air-defence units to Saudi Arabia.
- **Resolution criterion:** TRUE if the government or military of Pakistan or Turkiye announces, between 2026-09-26 and 2026-11-06, strikes on Houthi targets or deployment of additional combat or air-defence units to Saudi Arabia, as reported by Reuters or AP; otherwise FALSE.
- **Failure condition:** Neither Pakistan nor Turkiye announces strikes on Houthi targets or a deployment of additional combat or air-defence units to Saudi Arabia between 2026-09-26 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-41
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-10
- **Domain:** cyber
- **Claim:** OFAC will add a wallet address or entity to its Specially Designated Nationals list with designation remarks naming the Bitget hack (reported theft of approximately 351.6 million dollars, suspected North Korea attribution), between 2026-10-02 and 2026-11-06.
- **Resolution criterion:** OFAC's SDN list (sanctionssearch.ofac.treas.gov) or a Federal Register notice contains an entry whose designation remarks name the Bitget hack, with a listing date between 2026-10-02 and 2026-11-06 inclusive.
- **Failure condition:** No OFAC SDN entry naming the Bitget hack is published with a listing date between 2026-10-02 and 2026-11-06, regardless of whether other agencies issue non-SDN attribution statements.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-02
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-10
- **Domain:** economics/markets
- **Claim:** The S&P 500 will close below 7,500.00 on at least one trading day between 2026-11-01 and 2026-11-07, based on the prior-session close of 7,682.84 on 2026-09-28.
- **Resolution criterion:** The S&P 500 closing price on any trading day between 2026-11-01 and 2026-11-07 is less than 7,500.00, as reported by CNBC Top News, MarketWatch, or Bloomberg.
- **Failure condition:** The S&P 500 closes at or above 7,500.00 on every trading day between 2026-11-01 and 2026-11-07, as reported by the cited sources.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-11
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-10
- **Domain:** economics/markets
- **Claim:** Between 2026-11-01 and 2026-11-07, the EUR/USD exchange rate will close below 1.10 on at least one weekday.
- **Resolution criterion:** The EUR/USD exchange rate will close below 1.10 on at least one weekday between 2026-11-01 and 2026-11-07, inclusive, as reported by Bloomberg or Reuters
- **Failure condition:** The EUR/USD exchange rate closes at or above 1.10 on every weekday between 2026-11-01 and 2026-11-07
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260930-02
- **Issued:** 2026-09-30  ·  **Deadline:** 2026-11-10
- **Domain:** disaster
- **Claim:** Between 2026-11-01 and 2026-11-07, the USGS will record a magnitude 5.0 or greater earthquake in the United States with a depth of less than 50 km.
- **Resolution criterion:** The USGS records a magnitude 5.0 or greater earthquake in the United States with a depth of less than 50 km between 2026-11-01 and 2026-11-07.
- **Failure condition:** The USGS does not record a magnitude 5.0 or greater earthquake in the United States with a depth of less than 50 km between 2026-11-01 and 2026-11-07.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260930-53
- **Issued:** 2026-09-30  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Steve Hilton receives the most votes in the California governor general election held on 2026-11-03.
- **Resolution criterion:** California Secretary of State unofficial results posted as of 2026-11-10 show Steve Hilton with the most votes in the governor contest held on 2026-11-03.
- **Failure condition:** Another candidate holds more votes than Steve Hilton in the California governor contest in the unofficial count as of 2026-11-10.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261001-47
- **Issued:** 2026-10-01  ·  **Deadline:** 2026-11-10
- **Domain:** military/conflict
- **Claim:** The United States and Iran both publicly confirm an agreement that restores a ceasefire or reopens the Strait of Hormuz to commercial shipping, announced between 2026-10-02 and 2026-11-06.
- **Resolution criterion:** Both the US government and the Iranian government publicly confirm, between 2026-10-02 and 2026-11-06, an agreement to restore a ceasefire or reopen the Strait of Hormuz, as reported by Reuters and AP.
- **Failure condition:** The United States and Iran do not both confirm an agreement restoring a ceasefire or reopening the Strait of Hormuz between 2026-10-02 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261002-42
- **Issued:** 2026-10-02  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** Between 2026-10-05 and 2026-11-06, the United States will formally prohibit or license-restrict exports of diesel or distillate fuel oil, through an executive order, proclamation, or Commerce rule published in the Federal Register.
- **Resolution criterion:** The Federal Register carries an executive order, proclamation, or Commerce rule published between 2026-10-05 and 2026-11-06 that prohibits or license-restricts US exports of diesel or distillate fuel oil, either generally or to European countries.
- **Failure condition:** No Federal Register document published between 2026-10-05 and 2026-11-06 prohibits or license-restricts US exports of diesel or distillate fuel oil.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-30
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** In the scheduled 2026-10-27 Knesset election, Likud, Shas, United Torah Judaism, Otzma Yehudit and Religious Zionism-Zehut together win 61 or more of the 120 seats.
- **Resolution criterion:** TRUE if Central Elections Committee official final results for the 2026-10-27 election give Likud, Shas, United Torah Judaism, Otzma Yehudit and Religious Zionism-Zehut a combined 61 or more seats; otherwise FALSE.
- **Failure condition:** The five named lists win a combined 60 or fewer seats in the 2026-10-27 Knesset election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-44
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-10
- **Domain:** cyber
- **Claim:** CISA adds a GitLab vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-10-05 and 2026-11-06.
- **Resolution criterion:** The CISA KEV catalog JSON carries at least one entry with vendorProject GitLab and a dateAdded value between 2026-10-05 and 2026-11-06 inclusive.
- **Failure condition:** The count of KEV entries with vendorProject GitLab and dateAdded between 2026-10-05 and 2026-11-06 is zero.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165739ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['GitLab'] with dateAdded in [2026-10-05..2026-11-06] across 1805 catalog rows - CVE-2026-97229

### KKR-20261004-40
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-10
- **Domain:** political
- **Claim:** In the Knesset election held on 2026-10-27, Likud wins strictly more seats than any other single list.
- **Resolution criterion:** TRUE if final official results of the 2026-10-27 Knesset election published by the Israeli Central Elections Committee give Likud more seats than every other list; a tie for first is FALSE.
- **Failure condition:** Likud does not win strictly more Knesset seats than every other list in an election held on 2026-10-27.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261004-55
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-10
- **Domain:** crime/security
- **Claim:** Between 2026-10-05 and 2026-11-06, Japanese prosecutors formally indict, on a murder charge, the US Marine arrested in Okinawa on suspicion of killing a woman, as reported on 2026-10-04.
- **Resolution criterion:** Japanese prosecutors file a murder indictment against the arrested US Marine on a date between 2026-10-05 and 2026-11-06, reported by at least two of Kyodo, NHK, Reuters, or AP.
- **Failure condition:** Japanese prosecutors do not file a murder indictment against the arrested US Marine on any date between 2026-10-05 and 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

