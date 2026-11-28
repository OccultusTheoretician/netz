# KKR RESOLUTION AUDIT PACKET
Generated 271658Z NOV 26 · 197 projections (part 8 of 8; packet total 2360) past deadline, awaiting adjudication.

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

### KKR-20261019-13
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The United States imposes new sanctions on Iranian oil exports between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The US Treasury publishes an executive order or OFAC notice imposing new sanctions on Iranian oil exports during the event window.
- **Failure condition:** The US Treasury does not publish an executive order or OFAC notice imposing new sanctions on Iranian oil exports during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-72
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-20
- **Domain:** military/conflict
- **Claim:** Russia and Ukraine will both publicly announce a general ceasefire between 2026-10-21 and 2026-11-17.
- **Resolution criterion:** Official statements from both the Russian and Ukrainian governments, reported by Reuters and AP, announce a general ceasefire covering all front lines, dated between 2026-10-21 and 2026-11-17.
- **Failure condition:** At least one of the two governments made no announcement of a general ceasefire dated between 2026-10-21 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-74
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-20
- **Domain:** crime/security
- **Claim:** Australian authorities will upgrade the charges against Brendan Nugent to include murder or manslaughter between 2026-10-21 and 2026-11-17.
- **Resolution criterion:** Court records or police statements, reported by ABC, BBC or the Guardian, show Brendan Nugent charged with murder or manslaughter in connection with the attack on Helen Haines, with the charge dated between 2026-10-21 and 2026-11-17.
- **Failure condition:** No murder or manslaughter charge against Brendan Nugent is dated between 2026-10-21 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261021-18
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** CISA adds at least one PHP Group (PHP) vulnerability to the Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-21 and 2026-11-18.
- **Resolution criterion:** The CISA KEV JSON feed contains at least one entry whose vendorProject is PHP Group (product PHP) with dateAdded between 2026-10-21 and 2026-11-18 inclusive.
- **Failure condition:** No KEV entry with vendorProject PHP Group carries a dateAdded between 2026-10-21 and 2026-11-18.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-56
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-20
- **Domain:** military/conflict
- **Claim:** Between 2026-11-10 and 2026-11-17, a major offensive operation by Russian forces will be confirmed by two hostile sides (RU, UA) to have begun in the Luhansk region of Ukraine.
- **Resolution criterion:** At least two reports from hostile sides (RU, UA) confirm the start of a major offensive operation in Luhansk during the event window, with at least one report citing a significant troop or equipment movement.
- **Failure condition:** No report from two hostile sides confirms a major offensive operation in Luhansk during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-85
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** James Talarico wins the 2026-11-03 US Senate general election in Texas, as called by the Associated Press.
- **Resolution criterion:** TRUE if the Associated Press has called the 2026-11-03 Texas US Senate general election for James Talarico by the deadline; FALSE if AP has called it for another candidate or has not called it by the deadline.
- **Failure condition:** By 2026-11-20 the Associated Press had called the Texas US Senate race for a candidate other than James Talarico, or had not called it for him.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261101-08
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake is recorded by the USGS between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The USGS catalog carries a date-added value between 2026-11-10 and 2026-11-17 for an event with magnitude 6.0 or greater.
- **Failure condition:** No earthquake with magnitude 6.0 or greater is recorded by the USGS between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261101-10
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** An active exploitation of a critical infrastructure vulnerability is added to the CISA KEV catalog between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-10 and 2026-11-17 for a vulnerability with an Exploit Added date.
- **Failure condition:** The CISA KEV catalog contains no new entries with an Exploit Added date between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165828ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Exploit'] with dateAdded in [2026-11-10..2026-11-17] across 1805 catalog rows

### KKR-20261101-12
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A tropical cyclone with sustained winds of at least 65 knots is recorded by GDACS between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The GDACS catalog carries a date-added value between 2026-11-10 and 2026-11-17 for a tropical cyclone with sustained winds of at least 65 knots.
- **Failure condition:** No tropical cyclone with sustained winds of at least 65 knots is recorded by GDACS between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-03
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A confirmed forest fire event is logged by GDACS with an event type of WF between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** A confirmed forest fire event is logged by GDACS with an event type of WF between 2026-11-10 and 2026-11-17.
- **Failure condition:** No confirmed forest fire event is logged by GDACS with an event type of WF between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-05
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** A confirmed cyberattack on supermarket refrigeration systems is reported across Europe between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** A confirmed cyberattack on supermarket refrigeration systems is reported across Europe between 2026-11-10 and 2026-11-17.
- **Failure condition:** No confirmed cyberattack on supermarket refrigeration systems is reported across Europe between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261104-02
- **Issued:** 2026-11-04  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** WTI Crude oil closes below 85.00 USD per barrel on any trading day between 2026-11-11 and 2026-11-18.
- **Resolution criterion:** The closing price of WTI Crude is strictly less than 85.00 USD on at least one trading day in the window. Reference: 91.85 USD on the packet date.
- **Failure condition:** WTI Crude closes at or above 85.00 USD on every trading day in the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-06
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The European Union imposes a formal antitrust fine on TikTok exceeding 500 million euros between 2026-11-09 and 2026-11-20.
- **Resolution criterion:** The European Commission publishes a press release or official decision imposing a fine on TikTok exceeding 500 million euros between 2026-11-09 and 2026-11-20.
- **Failure condition:** The European Commission does not publish a fine exceeding 500 million euros on TikTok between 2026-11-09 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-10
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** A cyberattack on refrigeration systems is catalogued in the CISA KEV between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-10 and 2026-11-17 for a vulnerability related to refrigeration systems.
- **Failure condition:** The CISA KEV catalog does not contain a refrigeration-related entry with a date-added value between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-12
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A forest fire in China is confirmed by GDACS between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** GDACS issues a forest fire alert for China with an event date between 2026-11-10 and 2026-11-17.
- **Failure condition:** GDACS does not issue a forest fire alert for China with an event date between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-13
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The UK government formally extends the Palantir NHS contract between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** A UK government announcement or official document confirms the extension of the Palantir NHS contract between 2026-11-10 and 2026-11-17.
- **Failure condition:** The UK government does not announce or document the extension of the Palantir NHS contract between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-14
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** Tesla announces the final wind-down of Cybertruck production in Texas between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** Tesla issues a public announcement or press release confirming the final wind-down of Cybertruck production in Texas between 2026-11-10 and 2026-11-17.
- **Failure condition:** Tesla does not issue a public announcement or press release confirming the final wind-down of Cybertruck production in Texas between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-15
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The EU imposes a fine on TikTok for mental health failures between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The European Commission issues a formal decision or fine against TikTok regarding mental health failures between 2026-11-10 and 2026-11-17.
- **Failure condition:** The European Commission does not issue a formal decision or fine against TikTok regarding mental health failures between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-01
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** WTI Crude settles below 85.00 USD per barrel on any weekday between 2026-11-16 and 2026-11-20
- **Resolution criterion:** The settlement price of WTI Crude is strictly less than 85.00 USD on the specified date
- **Failure condition:** WTI Crude settles at 85.00 USD or higher on all weekdays in the window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261108-33
- **Issued:** 2026-11-08  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A forest fire in Australia is classified as a major disaster by the Australian Government between 2026-11-08 and 2026-11-15.
- **Resolution criterion:** A forest fire in Australia is classified as a major disaster by the Australian Government between 2026-11-08 and 2026-11-15.
- **Failure condition:** No forest fire in Australia is classified as a major disaster by the Australian Government between 2026-11-08 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261108-35
- **Issued:** 2026-11-08  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in Japan between 2026-11-08 and 2026-11-15.
- **Resolution criterion:** A magnitude 6.0 or greater earthquake occurs in Japan between 2026-11-08 and 2026-11-15.
- **Failure condition:** No magnitude 6.0 or greater earthquake occurs in Japan between 2026-11-08 and 2026-11-15.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165828ZZ - sha256 fe5b20bc9f99085d...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-08&endtime=2026-11-16&minlatitude=24.0&maxlatitude=46.0&minlongitude=122.0&maxlongitude=146.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261109-08
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-09 and 2026-11-16 for a vulnerability with CVE identifier matching the SSHole flaw described in item 19.
- **Resolution criterion:** True if the CISA KEV catalog lists the CVE with a date-added value within the window; False if the CVE is absent from the catalog by the deadline.
- **Failure condition:** The CISA KEV catalog does not list the specific CVE for the SSHole flaw by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261109-09
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 95.00 USD per barrel on at least one trading day between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** True if the closing price of WTI Crude exceeds 95.00 USD on any day in the window; False if it remains at or below 95.00 USD for the entire window.
- **Failure condition:** WTI Crude does not close above 95.00 USD on any trading day in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261109-11
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** Nvidia stock closes below 110 USD per share on at least one trading day between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** True if Nvidia stock closes below 110 USD on any day in the window; False if it remains at or above 110 USD for the entire window.
- **Failure condition:** Nvidia stock does not close below 110 USD on any trading day in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-11
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-10 and 2026-11-17 for at least one CVE that explicitly names OpenSSH, GPUStack, FreeSWITCH, or IBM Aspera Faspex.
- **Resolution criterion:** The CISA KEV catalog contains at least one record with date-added between 2026-11-10 and 2026-11-17 for a CVE naming OpenSSH, GPUStack, FreeSWITCH, or IBM Aspera Faspex.
- **Failure condition:** The CISA KEV catalog contains no records with date-added between 2026-11-10 and 2026-11-17 for the specified CVEs.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165829ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['OpenSSH', 'GPUStack', 'FreeSWITCH', 'IBM Aspera Faspex'] with dateAdded in [2026-11-10..2026-11-17] across 1805 catalog rows

### KKR-20261110-12
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** The S&P 500 index closes below 7,400.00 on at least one trading day between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The S&P 500 index closes below 7,400.00 on at least one trading day between 2026-11-10 and 2026-11-17. Reference: 7,502.77 on the packet date.
- **Failure condition:** The S&P 500 index closes at or above 7,400.00 on every trading day between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-13
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The House of Representatives votes to impeach Pete Hegseth between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The House of Representatives votes to impeach Pete Hegseth on a recorded roll call vote between 2026-11-10 and 2026-11-17.
- **Failure condition:** The House of Representatives does not vote to impeach Pete Hegseth on a recorded roll call vote between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-14
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** The USGS records a magnitude 5.0 or greater earthquake between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The USGS records at least one earthquake with magnitude 5.0 or greater between 2026-11-10 and 2026-11-17.
- **Failure condition:** The USGS records no earthquakes with magnitude 5.0 or greater between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-15
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** The Brent crude oil price closes below $85.00 on at least one trading day between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The Brent crude oil price closes below $85.00 on at least one trading day between 2026-11-10 and 2026-11-17. Reference: 90.62 on the packet date.
- **Failure condition:** The Brent crude oil price closes at or above $85.00 on every trading day between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-16
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** A Russian Turla group hacker is publicly attributed with a cyberattack on a French supermarket chain between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** A French government agency or court officially attributes a cyberattack on a French supermarket chain to the Russian Turla group between 2026-11-10 and 2026-11-17.
- **Failure condition:** A French government agency or court does not officially attribute a cyberattack on a French supermarket chain to the Russian Turla group between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-17
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A significant forest fire is recorded in Australia between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The GDACS Alerts records a significant forest fire in Australia between 2026-11-10 and 2026-11-17.
- **Failure condition:** The GDACS Alerts records no significant forest fires in Australia between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-18
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** The US Senate confirms a judicial nominee between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** The US Senate confirms at least one judicial nominee on a recorded roll call vote between 2026-11-10 and 2026-11-17.
- **Failure condition:** The US Senate confirms no judicial nominees on a recorded roll call vote between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-08
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** The 10-year Treasury yield closes above 5.15 percent on any trading day between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The 10-year Treasury yield closing value on any trading day between 2026-11-12 and 2026-11-19 is strictly greater than 5.15 percent.
- **Failure condition:** The 10-year Treasury yield closing value on every trading day between 2026-11-12 and 2026-11-19 is 5.15 percent or lower.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165830ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 6 business days in window; max BC_10YEAR 5.15 on 2026-11-13; threshold > 5.15; 0 day(s) satisfying

### KKR-20261112-13
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-12 and 2026-11-19 for a vulnerability with CVE-2026-118383 (MongoDB)
- **Resolution criterion:** The CISA KEV catalog contains an entry for CVE-2026-118383 with a date-added value falling between 2026-11-12 and 2026-11-19.
- **Failure condition:** The CISA KEV catalog does not contain an entry for CVE-2026-118383 with a date-added value between 2026-11-12 and 2026-11-19.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165831ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-118383'] with dateAdded in [2026-11-12..2026-11-19] across 1805 catalog rows

### KKR-20261112-07
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-21
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for CVE-2026-118383 (MongoDB) between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The CISA KEV catalog entry for CVE-2026-118383 exists and has a date-added value falling within the event window.
- **Failure condition:** The CISA KEV catalog does not list CVE-2026-118383 with a date-added value in the window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165831ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-118383'] with dateAdded in [2026-11-12..2026-11-19] across 1805 catalog rows

### KKR-20261112-09
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-21
- **Domain:** disaster
- **Claim:** A GDACS alert is issued for a forest fire in Chad between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The GDACS Alerts feed carries an event with eventtype WF and location Chad with a date-added value between 2026-11-12 and 2026-11-19.
- **Failure condition:** The GDACS Alerts feed carries no event with eventtype WF and location Chad with a date-added value between 2026-11-12 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-10
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-21
- **Domain:** disaster
- **Claim:** A GDACS alert is issued for a flood in Myanmar between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The GDACS Alerts feed carries an event with eventtype FL and location Myanmar with a date-added value between 2026-11-12 and 2026-11-19.
- **Failure condition:** The GDACS Alerts feed carries no event with eventtype FL and location Myanmar with a date-added value between 2026-11-12 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-11
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-21
- **Domain:** disaster
- **Claim:** A GDACS alert is issued for a forest fire in Sudan between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The GDACS Alerts feed carries an event with eventtype WF and location Sudan with a date-added value between 2026-11-12 and 2026-11-19.
- **Failure condition:** The GDACS Alerts feed carries no event with eventtype WF and location Sudan with a date-added value between 2026-11-12 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-12
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-21
- **Domain:** disaster
- **Claim:** A GDACS alert is issued for a forest fire in South Sudan between 2026-11-12 and 2026-11-19.
- **Resolution criterion:** The GDACS Alerts feed carries an event with eventtype WF and location South Sudan with a date-added value between 2026-11-12 and 2026-11-19.
- **Failure condition:** The GDACS Alerts feed carries no event with eventtype WF and location South Sudan with a date-added value between 2026-11-12 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-05
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-22
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake occurs between 2026-11-17 and 2026-11-20
- **Resolution criterion:** The USGS catalog records an event with magnitude 5.0 or greater occurring within the event window
- **Failure condition:** No event with magnitude 5.0 or greater is recorded by the USGS during the event window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261104-01
- **Issued:** 2026-11-04  ·  **Deadline:** 2026-11-22
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for a new CVE between 2026-11-11 and 2026-11-18.
- **Resolution criterion:** A new CVE entry appears in the CISA KEV catalog with a date-added value falling within the event window.
- **Failure condition:** No new CVE entries are added to the CISA KEV catalog during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261104-03
- **Issued:** 2026-11-04  ·  **Deadline:** 2026-11-22
- **Domain:** economics
- **Claim:** CVS Health completes the legal separation of its pharmacy business from its insurance business between 2026-11-11 and 2026-11-18.
- **Resolution criterion:** CVS Health files a definitive legal document effecting the separation of its pharmacy business from its insurance business during the event window.
- **Failure condition:** CVS Health does not file a definitive legal document effecting the separation during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260918-26
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds Check Point CVE-2026-91843, the pre-authentication root code-execution flaw in Security Management Server and Log Server, to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-09-19 and 2026-11-20.
- **Resolution criterion:** TRUE if the CISA KEV catalog JSON lists CVE-2026-91843 with a dateAdded value between 2026-09-19 and 2026-11-20 inclusive; FALSE otherwise.
- **Failure condition:** CISA did not add CVE-2026-91843 to the KEV catalog with a dateAdded between 2026-09-19 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165833ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-91843'] with dateAdded in [2026-09-19..2026-11-20] across 1805 catalog rows

### KKR-20260918-27
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds at least one further Linux Kernel vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-09-21 and 2026-11-20, continuing the kernel additions logged on 2026-09-18.
- **Resolution criterion:** TRUE if the CISA KEV catalog JSON lists at least one entry with vendorProject Linux and product Kernel whose dateAdded falls between 2026-09-21 and 2026-11-20 inclusive.
- **Failure condition:** CISA added no Linux Kernel entry to the KEV catalog with a dateAdded between 2026-09-21 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165833ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Linux', 'Kernel'] with dateAdded in [2026-09-21..2026-11-20] across 1805 catalog rows - CVE-2026-46300

### KKR-20260918-35
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** An earthquake of magnitude 6.0 or greater strikes within 250 km of the epicenter of the M6.5 event 169 km west of Nikolski, Alaska (USGS event us7000ti1p) between 2026-09-21 and 2026-11-20 UTC.
- **Resolution criterion:** TRUE if the USGS ComCat catalog lists an event of magnitude 6.0 or greater within 250 km of the us7000ti1p epicenter with origin time between 2026-09-21 and 2026-11-20 UTC.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurred within 250 km of the us7000ti1p epicenter between 2026-09-21 and 2026-11-20 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165834ZZ - sha256 6d289aec293f0477...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-09-21&endtime=2026-11-21&latitude=52.8796&longitude=-171.3965&maxradiuskm=250&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261004-41
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-23
- **Domain:** crime/security
- **Claim:** Between 2026-10-05 and 2026-11-20, Japanese prosecutors indict the US Marine arrested by Okinawa police over the killing of a woman at a Naha hotel, on any charge connected to her death or robbery.
- **Resolution criterion:** TRUE if Kyodo, NHK or The Japan Times report the Naha District Public Prosecutors Office indicted the Marine on any charge connected to the death or robbery of the woman between 2026-10-05 and 2026-11-20; otherwise FALSE.
- **Failure condition:** The Marine is not indicted on any charge connected to the death or robbery of the woman between 2026-10-05 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-39
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-102255, the SonicWall SMA1000 pre-authentication SSRF flaw, to its Known Exploited Vulnerabilities catalog between 2026-10-09 and 2026-11-20.
- **Resolution criterion:** The CISA KEV catalog lists CVE-2026-102255 with a dateAdded value between 2026-10-09 and 2026-11-20.
- **Failure condition:** CVE-2026-102255 is not added to the CISA KEV catalog on any date between 2026-10-09 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165837ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-102255'] with dateAdded in [2026-10-09..2026-11-20] across 1805 catalog rows

### KKR-20261010-31
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** ICE Brent front-month crude oil futures settle below 95.00 dollars per barrel on 2026-11-20. Reference: 104.72 on the packet date.
- **Resolution criterion:** TRUE if the official ICE settlement price of the front-month Brent futures contract on 2026-11-20 is below 95.00; FALSE if it is 95.00 or higher. Reference: 104.72 on the packet date.
- **Failure condition:** The front-month Brent futures contract settles at or above 95.00 dollars per barrel on 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-30
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** Between 2026-10-20 and 2026-11-19, an earthquake of magnitude 6.5 or greater occurs within 300 km of the epicenter of the 2026-10-19 07:49 UTC M6.0 Vanuatu earthquake.
- **Resolution criterion:** True if the USGS ComCat catalog lists an earthquake of magnitude 6.5 or greater with origin time from 2026-10-20 00:00 UTC through 2026-11-19 23:59 UTC and epicenter within 300 km of the 2026-10-19 07:49 UTC Vanuatu M6.0 epicenter.
- **Failure condition:** No magnitude 6.5 or greater earthquake occurs within 300 km of the 2026-10-19 Vanuatu M6.0 epicenter between 2026-10-20 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-21
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** The 10-Year US Treasury Yield closes above 5.20 on any weekday between 2026-11-16 and 2026-11-20.
- **Resolution criterion:** The 10-Year US Treasury Yield closes above 5.20 on at least one weekday within the window.
- **Failure condition:** The 10-Year US Treasury Yield closes at or below 5.20 on every weekday between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165839ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 5.12 on 2026-11-16; threshold > 5.20; 0 day(s) satisfying

### KKR-20261020-45
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** The CISA KEV catalog adds a Siemens Software Center vulnerability, the flaw ClickFix attackers reportedly exploited, with a date-added value between 2026-10-21 and 2026-11-20.
- **Resolution criterion:** TRUE if the CISA KEV catalog lists a Siemens Software Center CVE with dateAdded between 2026-10-21 and 2026-11-20 inclusive; otherwise FALSE.
- **Failure condition:** No Siemens Software Center CVE carries a KEV dateAdded value inside 2026-10-21 to 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165840ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Siemens'] with dateAdded in [2026-10-21..2026-11-20] across 1805 catalog rows

### KKR-20261021-28
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-109618 or CVE-2026-109619, the PHP2Shell remote code execution flaws in PHP, to its Known Exploited Vulnerabilities catalog between 2026-10-21 and 2026-11-20.
- **Resolution criterion:** The CISA KEV catalog lists CVE-2026-109618 or CVE-2026-109619 with a dateAdded value between 2026-10-21 and 2026-11-20 inclusive.
- **Failure condition:** Neither PHP2Shell CVE has been added to the CISA KEV catalog with an addition date from 2026-10-21 through 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165842ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['CVE-2026-109618', 'CVE-2026-109619'] with dateAdded in [2026-10-21..2026-11-20] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261021-47
- **Issued:** 2026-10-21  ·  **Deadline:** 2026-11-23
- **Domain:** military/conflict
- **Claim:** US military forces carry out at least one airstrike or missile strike on Houthi targets inside Yemen between 2026-10-22 and 2026-11-19.
- **Resolution criterion:** CENTCOM or the Pentagon confirms a US strike on Houthi targets in Yemen between 2026-10-22 and 2026-11-19, or Reuters and the Associated Press both report US forces conducted one in that period.
- **Failure condition:** No US strike on Houthi targets inside Yemen takes place between 2026-10-22 and 2026-11-19.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261022-17
- **Issued:** 2026-10-22  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** WTI Crude closes below 95.00 on at least one trading day between 2026-11-16 and 2026-11-20.
- **Resolution criterion:** Reference: 98.51 on 2026-10-26. WTI Crude closes below 95.00 on at least one trading day between 2026-11-16 and 2026-11-20.
- **Failure condition:** WTI Crude does not close below 95.00 on any trading day between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-18
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds at least one PHP vulnerability (KEV vendorProject PHP, such as the PHP2Shell flaws) to its Known Exploited Vulnerabilities catalog with a dateAdded value between 2026-10-22 and 2026-11-20.
- **Resolution criterion:** TRUE if the CISA KEV catalog lists an entry with vendorProject PHP whose dateAdded falls between 2026-10-22 and 2026-11-20 inclusive; otherwise FALSE.
- **Failure condition:** CISA has not added any vulnerability with vendorProject PHP to the KEV catalog with a dateAdded between 2026-10-22 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-74
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** WTI Crude closes below 95.00 on the Nasdaq exchange on at least one trading day between 2026-11-16 and 2026-11-20
- **Resolution criterion:** WTI Crude closes below 95.00 on the Nasdaq exchange on at least one trading day between 2026-11-16 and 2026-11-20. Reference: 102.11 on the packet date
- **Failure condition:** WTI Crude closes at or above 95.00 on every trading day between 2026-11-16 and 2026-11-20
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-96
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** CISA adds at least one PHP2Shell vulnerability, CVE-2026-109618 or CVE-2026-109619, to the Known Exploited Vulnerabilities catalog between 2026-10-23 and 2026-11-20.
- **Resolution criterion:** The CISA KEV catalog JSON feed lists CVE-2026-109618 or CVE-2026-109619 with a dateAdded value between 2026-10-23 and 2026-11-20 inclusive.
- **Failure condition:** Neither CVE-2026-109618 nor CVE-2026-109619 carries a KEV dateAdded value between 2026-10-23 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165843ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['CVE-2026-109618', 'CVE-2026-109619'] with dateAdded in [2026-10-23..2026-11-20] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261023-97
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-23
- **Domain:** military/conflict
- **Claim:** Russian, Ukrainian and US government delegations hold a trilateral negotiating session, in Abu Dhabi or elsewhere, between 2026-11-01 and 2026-11-20.
- **Resolution criterion:** True if at least two of the three governments, or both Reuters and AP, confirm that a session with Russian, Ukrainian and US delegations all present took place between 2026-11-01 and 2026-11-20.
- **Failure condition:** No session with Russian, Ukrainian and US delegations all present took place between 2026-11-01 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-02
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake is recorded by USGS in Japan between 2026-11-14 and 2026-11-21
- **Resolution criterion:** USGS reports a significant earthquake with magnitude 6.0 or higher in Japan within the window
- **Failure condition:** No earthquake of magnitude 6.0 or higher is recorded by USGS in Japan during the window
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165844ZZ - sha256 c376bcfa536b097c...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-14&endtime=2026-11-22&minlatitude=24.0&maxlatitude=46.0&minlongitude=122.0&maxlongitude=146.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261107-03
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** political
- **Claim:** A US federal judge issues a permanent injunction against the deployment of food delivery robots in Philadelphia between 2026-11-14 and 2026-11-21
- **Resolution criterion:** A federal court order permanently blocking food delivery robot deployment in Philadelphia is issued
- **Failure condition:** No such federal injunction is issued during the window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-04
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** military
- **Claim:** Iranian forces seize or block a commercial vessel in the Strait of Hormuz between 2026-11-14 and 2026-11-21
- **Resolution criterion:** Iranian forces seize or block a commercial vessel in the Strait of Hormuz within the window
- **Failure condition:** No commercial vessel is seized or blocked by Iranian forces in the Strait of Hormuz during the window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-05
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 95.00 USD on the NYMEX settlement between 2026-11-14 and 2026-11-21.
- **Resolution criterion:** WTI Crude closes above 95.00 USD on the NYMEX settlement between 2026-11-14 and 2026-11-21. Reference: 90.83 USD on the packet date.
- **Failure condition:** WTI Crude closes at or below 95.00 USD on the NYMEX settlement on all days in the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-06
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in Japan between 2026-11-14 and 2026-11-21.
- **Resolution criterion:** A magnitude 6.0 or greater earthquake occurs in Japan between 2026-11-14 and 2026-11-21.
- **Failure condition:** No magnitude 6.0 or greater earthquake occurs in Japan during the event window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165844ZZ - sha256 c376bcfa536b097c...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-14&endtime=2026-11-22&minlatitude=24.0&maxlatitude=46.0&minlongitude=122.0&maxlongitude=146.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261107-07
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** A new CVE is added to the CISA KEV catalog for an exploited vulnerability in a critical infrastructure system between 2026-11-14 and 2026-11-21.
- **Resolution criterion:** A new CVE is added to the CISA KEV catalog for an exploited vulnerability in a critical infrastructure system between 2026-11-14 and 2026-11-21.
- **Failure condition:** No new CVEs for exploited vulnerabilities in critical infrastructure systems are added to the CISA KEV catalog during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-09
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** The Brent crude oil price closes above 105 USD per barrel on any weekday between 2026-11-16 and 2026-11-20. Reference: 98.32 on the packet date.
- **Resolution criterion:** The Brent crude oil price closing value on the ICE exchange is strictly greater than 105 USD per barrel on at least one trading day within the window.
- **Failure condition:** The Brent crude oil price closes at or below 105 USD per barrel on every trading day between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-07
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** The US 10-year Treasury yield closes above 5.20 on any weekday between 2026-11-17 and 2026-11-20.
- **Resolution criterion:** The US 10-year Treasury yield closes above 5.20 on any weekday between 2026-11-17 and 2026-11-20.
- **Failure condition:** The US 10-year Treasury yield does not close above 5.20 on any weekday between 2026-11-17 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165844ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 4 business days in window; max BC_10YEAR 5.10 on 2026-11-17; threshold > 5.20; 0 day(s) satisfying

### KKR-20261110-10
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** Gold closes above 4,200.00 on the London Bullion Market on any weekday between 2026-11-17 and 2026-11-20.
- **Resolution criterion:** Gold closes above 4,200.00 on the London Bullion Market on any weekday between 2026-11-17 and 2026-11-20.
- **Failure condition:** Gold does not close above 4,200.00 on the London Bullion Market on any weekday between 2026-11-17 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-15
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** The 10-year US Treasury yield closes above 5.20 on at least one trading day between 2026-11-16 and 2026-11-20
- **Resolution criterion:** The 10-year US Treasury yield closes above 5.20 on at least one trading day between 2026-11-16 and 2026-11-20. Reference: 5.07 on the packet date.
- **Failure condition:** The 10-year US Treasury yield closes at or below 5.20 on every trading day between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165845ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 5.12 on 2026-11-16; threshold > 5.20; 0 day(s) satisfying

### KKR-20261113-06
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-13 and 2026-11-20 for a zero-day vulnerability exploited for root access on Windows systems.
- **Resolution criterion:** The CISA KEV catalog lists a CVE with a date-added value between 2026-11-13 and 2026-11-20 and a description containing the phrase 'root access' and 'Windows'.
- **Failure condition:** The CISA KEV catalog does not list a new CVE matching the description with a date-added value between 2026-11-13 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165846ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Windows'] with dateAdded in [2026-11-13..2026-11-20] across 1805 catalog rows

### KKR-20261113-08
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** economics
- **Claim:** The 10-year Treasury yield closes above 5.30 percent on any trading day between 2026-11-16 and 2026-11-20.
- **Resolution criterion:** The 10-year Treasury yield closing price is above 5.30 percent on any trading day between 2026-11-16 and 2026-11-20.
- **Failure condition:** The 10-year Treasury yield closing price is 5.30 percent or lower on every trading day between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165846ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 5 business days in window; max BC_10YEAR 5.12 on 2026-11-16; threshold > 5.30; 0 day(s) satisfying

### KKR-20261113-10
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** A major Microsoft 365 outage disrupts Outlook or Teams for more than 24 hours starting between 2026-11-16 and 2026-11-20.
- **Resolution criterion:** Microsoft confirms a disruption to Outlook or Teams lasting more than 24 hours starting between 2026-11-16 and 2026-11-20.
- **Failure condition:** Microsoft does not confirm a disruption to Outlook or Teams lasting more than 24 hours starting between 2026-11-16 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-13
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** A forest fire notification with a green status is recorded by GDACS between 2026-11-13 and 2026-11-20.
- **Resolution criterion:** A forest fire notification with a green status is recorded by GDACS between 2026-11-13 and 2026-11-20.
- **Failure condition:** GDACS records no forest fire notifications with a green status between 2026-11-13 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-15
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake is recorded by USGS between 2026-11-13 and 2026-11-20.
- **Resolution criterion:** A magnitude 5.0 or greater earthquake is recorded by USGS between 2026-11-13 and 2026-11-20.
- **Failure condition:** USGS records no earthquakes with a magnitude of 5.0 or greater between 2026-11-13 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-16
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** political
- **Claim:** The US Commerce Department officially adds a China-linked entity to the Entity List between 2026-11-13 and 2026-11-20.
- **Resolution criterion:** The US Commerce Department officially adds a China-linked entity to the Entity List between 2026-11-13 and 2026-11-20.
- **Failure condition:** The US Commerce Department does not add a China-linked entity to the Entity List between 2026-11-13 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-17
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** Microsoft confirms that the November security updates caused Windows activation failures between 2026-11-13 and 2026-11-20.
- **Resolution criterion:** Microsoft confirms that the November security updates caused Windows activation failures between 2026-11-13 and 2026-11-20.
- **Failure condition:** Microsoft does not confirm that the November security updates caused Windows activation failures between 2026-11-13 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-04
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for an exploited vulnerability in Microsoft Exchange Server between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value for an exploited vulnerability in Microsoft Exchange Server between 2026-11-15 and 2026-11-21.
- **Failure condition:** No new CISA KEV entry for Microsoft Exchange Server is added to the catalog between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165847ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Microsoft Exchange'] with dateAdded in [2026-11-15..2026-11-21] across 1805 catalog rows

### KKR-20261114-05
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** WTI Crude closes above 92.00 USD per barrel on the NYMEX settlement on 2026-11-20.
- **Resolution criterion:** WTI Crude closes above 92.00 USD per barrel on the NYMEX settlement on 2026-11-20. Reference: 88.56 USD on the packet date.
- **Failure condition:** WTI Crude closes at or below 92.00 USD per barrel on the NYMEX settlement on 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-06
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake is recorded by the USGS Significant Quakes feed between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** A magnitude 6.0 or greater earthquake is recorded by the USGS Significant Quakes feed between 2026-11-15 and 2026-11-21.
- **Failure condition:** No magnitude 6.0 or greater earthquake is recorded by the USGS Significant Quakes feed between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-07
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in South Sudan between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in South Sudan between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in South Sudan between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-08
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in Peru between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in Peru between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in Peru between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165847ZZ - sha256 81e1f909becb33a1...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minlatitude=-18.5&maxlatitude=0.0&minlongitude=-81.5&maxlongitude=-68.5&minmagnitude=5.0
  - observed: 4 event(s) returned; top magnitudes [6.7, 5.9, 5.4]

### KKR-20261114-09
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in Australia between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in Australia between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in Australia between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-10
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in India between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in India between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in India between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-11
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in the Northern Mid-Atlantic Ridge between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in the Northern Mid-Atlantic Ridge between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in the Northern Mid-Atlantic Ridge between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-12
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in the Solomon Islands between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes feed records a magnitude 5.0 or greater earthquake in the Solomon Islands between 2026-11-15 and 2026-11-21.
- **Failure condition:** The USGS Significant Quakes feed does not record a magnitude 5.0 or greater earthquake in the Solomon Islands between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-18
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** Grand Theft Auto VI launches on PlayStation 5 and Xbox Series X|S on its scheduled release date of 2026-11-19.
- **Resolution criterion:** True if Rockstar Games or Take-Two Interactive confirms the game launched and became playable on 2026-11-19, with the PlayStation Store listing it as released on that date.
- **Failure condition:** The game does not become commercially available to play on 2026-11-19 on either platform.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-17
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-23
- **Domain:** economics/markets
- **Claim:** Nvidia reports revenue of at least 110.16 billion dollars, the top of its own guidance range, for its fiscal Q3 2027 quarter ended 2026-10-25, in results scheduled for release on 2026-11-17.
- **Resolution criterion:** TRUE if revenue for the quarter ended 2026-10-25, in Nvidia results filed on SEC EDGAR between 2026-11-17 and 2026-11-23, is at least 110.16 billion dollars. Reference: guidance 108.0 billion plus or minus 2 percent. Otherwise FALSE.
- **Failure condition:** Nvidia revenue for the quarter ended 2026-10-25 is below 110.16 billion dollars, or no results for that quarter are released by 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-31
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-23
- **Domain:** political
- **Claim:** Donald Trump, Xi Jinping and Vladimir Putin hold an in-person three-way meeting in Shenzhen, China, between 2026-11-18 and 2026-11-20.
- **Resolution criterion:** True if a White House, Kremlin or Chinese Foreign Ministry readout, or both Reuters and AP, record all three leaders meeting together in person in Shenzhen between 2026-11-18 and 2026-11-20 local time.
- **Failure condition:** The three leaders do not meet together in person in Shenzhen between 2026-11-18 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-32
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-23
- **Domain:** political
- **Claim:** The International Court of Justice judgment in The Gambia v. Myanmar, scheduled for delivery on 2026-11-19, finds that Myanmar breached the Genocide Convention by committing genocide against the Rohingya.
- **Resolution criterion:** True if the operative clause of the judgment delivered on 2026-11-19 and published on icj-cij.org declares that Myanmar violated the Genocide Convention by committing genocide. Any lesser finding, or none, is false.
- **Failure condition:** The operative clause delivered on 2026-11-19 does not find that Myanmar committed genocide.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261118-11
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-23
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for CVE-2026-114938 between 2026-11-18 and 2026-11-21.
- **Resolution criterion:** The CISA KEV catalog lists CVE-2026-114938 with a date-added value falling within the window 2026-11-18 to 2026-11-21.
- **Failure condition:** The CISA KEV catalog does not list CVE-2026-114938 with a date-added value between 2026-11-18 and 2026-11-21.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165847ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-114938'] with dateAdded in [2026-11-18..2026-11-21] across 1805 catalog rows

### KKR-20260820-24
- **Issued:** 2026-08-20  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** CISA adds at least one Citrix NetScaler ADC or NetScaler Gateway CVE to the Known Exploited Vulnerabilities catalog, with a date-added value between 2026-08-21 and 2026-11-20.
- **Resolution criterion:** The CISA KEV catalog JSON contains an entry with vendorProject Citrix and a product field naming NetScaler, whose dateAdded falls between 2026-08-21 and 2026-11-20 inclusive.
- **Failure condition:** No Citrix NetScaler entry in the KEV catalog carries a dateAdded inside the stated window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165848ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 5 matching entries for ['Citrix', 'NetScaler'] with dateAdded in [2026-08-21..2026-11-20] across 1805 catalog rows - CVE-2026-19490, CVE-2026-8452, CVE-2026-88771, CVE-2026-88772, CVE-2026-88779

### KKR-20260829-78
- **Issued:** 2026-08-29  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The UK government announces activation of Operation Safeguard or a new prison early release measure between 2026-09-01 and 2026-11-20.
- **Resolution criterion:** TRUE if a gov.uk press release or written ministerial statement dated in that window announces Operation Safeguard activation, Operation Early Dawn, or a new early release scheme.
- **Failure condition:** No gov.uk publication dated in the window announces any of those prison capacity measures.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260906-25
- **Issued:** 2026-09-06  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog carries an entry for CVE-2026-19490, the Citrix NetScaler authentication bypass, added between 2026-09-06 and 2026-11-20.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains CVE-2026-19490 with a dateAdded value between 2026-09-06 and 2026-11-20 inclusive.
- **Failure condition:** CVE-2026-19490 is absent from the KEV catalog, or carries a dateAdded outside that range.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260906-89
- **Issued:** 2026-09-06  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** The CISA KEV catalog adds an entry naming VMware Workstation or VMware Fusion with a dateAdded value between 2026-09-07 and 2026-11-20.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains a vulnerability whose product string contains Workstation or Fusion under a vendorProject of Broadcom or VMware, with dateAdded between 2026-09-07 and 2026-11-20 inclusive.
- **Failure condition:** No KEV entry for VMware Workstation or Fusion carries a dateAdded inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260909-26
- **Issued:** 2026-09-09  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Chris Pappas wins the 2026-11-03 US Senate general election in New Hampshire, defeating John Sununu.
- **Resolution criterion:** Official results published by the New Hampshire Secretary of State (sos.nh.gov) for the 2026-11-03 US Senate general election show Pappas receiving more votes than any other candidate.
- **Failure condition:** Any candidate other than Chris Pappas receives the most votes in the 2026-11-03 New Hampshire US Senate general election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260912-56
- **Issued:** 2026-09-12  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The UN Security Council adopts a resolution whose subject is Iran at a meeting held between 2026-09-14 and 2026-11-20.
- **Resolution criterion:** TRUE if the UN Security Council resolutions register lists a resolution adopted 2026-09-14 through 2026-11-20 whose subject is Iran or the Iran nuclear file.
- **Failure condition:** No Iran-subject Security Council resolution is adopted inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260917-43
- **Issued:** 2026-09-17  ·  **Deadline:** 2026-11-24
- **Domain:** military/conflict
- **Claim:** The United States and Iran conclude a ceasefire or cessation-of-hostilities agreement between 2026-09-18 and 2026-11-20 that both governments publicly confirm.
- **Resolution criterion:** Reuters or AP reports that the US government and the Iranian government each confirmed a US-Iran ceasefire or cessation-of-hostilities agreement concluded between 2026-09-18 and 2026-11-20.
- **Failure condition:** No US-Iran ceasefire or cessation-of-hostilities agreement accepted by both governments is concluded from 2026-09-18 through 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260918-28
- **Issued:** 2026-09-18  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant-maturity yield prints at or above 5.25 percent on at least one trading day between 2026-09-21 and 2026-11-20. Reference: 5.00 percent on the packet date.
- **Resolution criterion:** TRUE if FRED series DGS10 shows a daily value of 5.25 or higher on any date from 2026-09-21 through 2026-11-20. Reference: 5.00 percent on the packet date.
- **Failure condition:** Every DGS10 daily value from 2026-09-21 through 2026-11-20 is below 5.25 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260919-25
- **Issued:** 2026-09-19  ·  **Deadline:** 2026-11-24
- **Domain:** crime/security
- **Claim:** South African police arrest a suspect they publicly link to one or more of the nine Ekurhuleni killings of women, with the arrest made between 2026-09-21 and 2026-11-20, excluding the July 2026 Kempton Park arrest.
- **Resolution criterion:** TRUE if SAPS announces, and Reuters, AP, AFP, or News24 reports, an arrest made between 2026-09-21 and 2026-11-20 of a suspect SAPS links to any of the nine Ekurhuleni killings; otherwise FALSE.
- **Failure condition:** No suspect was arrested between 2026-09-21 and 2026-11-20 whom SAPS links to any of the nine Ekurhuleni killings.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260922-43
- **Issued:** 2026-09-22  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** GDACS wildfire event 1032333 in Indonesia, at Green alert level and in its 63rd day of coverage as of 22 Sep 2026, is escalated by GDACS to Orange or Red alert level at any point between 2026-09-22 and 2026-11-20.
- **Resolution criterion:** True if the GDACS event report for eventid 1032333 shows an Orange or Red alert level at any point in the window; false if the event remains Green or is closed and archived at Green through window close.
- **Failure condition:** GDACS event 1032333 never carries an Orange or Red alert level through the end of the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260923-36
- **Issued:** 2026-09-23  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Direct US-Iran bilateral talks at foreign-minister level or above convene between 2026-09-24 and 2026-11-20, acknowledged by both governments.
- **Resolution criterion:** TRUE if the US State Department or White House and the Iranian foreign ministry each confirm a direct bilateral meeting at or above foreign-minister level held between 2026-09-24 and 2026-11-20, carried by at least two of Reuters, AP, and AFP.
- **Failure condition:** No direct bilateral meeting at or above foreign-minister level is acknowledged by both governments as having occurred inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-29
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The US Supreme Court grants, in whole or in part, a federal government application to stay or vacate a lower-court order restricting deportations to third countries, by an order entered between 2026-09-25 and 2026-11-20.
- **Resolution criterion:** TRUE if the supremecourt.gov docket shows an order granting such an application in whole or in part, entered between 2026-09-25 and 2026-11-20; an administrative stay alone, a denial, or no ruling resolves FALSE.
- **Failure condition:** No Supreme Court order granting, in whole or in part, a federal application to stay or vacate a third-country deportation restriction is entered between 2026-09-25 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-31
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The 10-year Treasury constant-maturity yield closes at or above 5.50 percent on at least one business day between 2026-09-28 and 2026-11-20. Reference: 5.21 percent on the packet date.
- **Resolution criterion:** TRUE if FRED series DGS10 shows a value of 5.50 or higher for any date from 2026-09-28 through 2026-11-20; FALSE if every value in that span is below 5.50. Reference: 5.21 percent at seal.
- **Failure condition:** The 10-year constant-maturity yield stays below 5.50 percent on every business day from 2026-09-28 through 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-43
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-24
- **Domain:** military_conflict
- **Claim:** Pakistan and/or Turkiye will formally announce, through an official government statement, military participation in Saudi-led coalition operations against Houthi forces in Yemen, between 2026-10-02 and 2026-11-20.
- **Resolution criterion:** An official Pakistani or Turkish government statement, or a joint Saudi-coalition communique, reported by at least two independent outlets, confirms Pakistani or Turkish military participation in coalition operations against the Houthis, dated between 2026-10-02 and 2026-11-20.
- **Failure condition:** No official Pakistani or Turkish statement confirming military participation in coalition operations against the Houthis is issued within 2026-10-02 to 2026-11-20; continued diplomatic signaling alone does not satisfy this.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-13
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** Between 2026-11-15 and 2026-11-22, a new flood alert will be issued by GDACS for a location in Southeast Asia.
- **Resolution criterion:** GDACS issues a new flood alert for a location in Southeast Asia between 2026-11-15 and 2026-11-22.
- **Failure condition:** No new flood alert is issued by GDACS for a location in Southeast Asia during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-18
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Democrats win a majority of the US House of Representatives in the 2026-11-03 midterm election, with Associated Press race calls assigning Democratic candidates at least 218 seats as of 2026-11-24.
- **Resolution criterion:** TRUE if, as of 2026-11-24, Associated Press race calls for the 2026-11-03 US House general elections assign at least 218 of 435 seats to Democratic candidates.
- **Failure condition:** Democratic candidates hold fewer than 218 AP-called House seats on 2026-11-24, whether because Republicans retain a majority or because enough races remain uncalled.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260930-04
- **Issued:** 2026-09-30  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Between 2026-11-15 and 2026-11-22, the Federal Register will publish a notice of a new U.S. government rule related to AI safety with a docket number starting with 'FR-2026-XXXX'.
- **Resolution criterion:** The Federal Register publishes a notice of a new U.S. government rule related to AI safety with a docket number starting with 'FR-2026-XXXX' between 2026-11-15 and 2026-11-22.
- **Failure condition:** The Federal Register does not publish a notice of a new U.S. government rule related to AI safety with a docket number starting with 'FR-2026-XXXX' between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261007-20
- **Issued:** 2026-10-07  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** A forest fire notification is catalogued in the GDACS Alerts database with an event type of WF between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The GDACS Alerts database contains a record with eventtype WF and a date-added value falling between 2026-11-15 and 2026-11-21.
- **Failure condition:** No forest fire notification with eventtype WF is added to the GDACS Alerts database between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-23
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The US Supreme Court grants certiorari in a case involving the ICC between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The US Supreme Court grants certiorari in a case involving the ICC and the order is filed in the public docket between 2026-11-15 and 2026-11-21.
- **Failure condition:** The US Supreme Court does not grant certiorari in a case involving the ICC between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261010-25
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake is recorded by the USGS between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes catalog carries a date-added value between 2026-11-15 and 2026-11-21 for an event with magnitude 6.0 or higher.
- **Failure condition:** The USGS Significant Quakes catalog contains no events with magnitude 6.0 or higher with a date-added value between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-67
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant-maturity yield is at or above 5.50 percent on 2026-11-20. Reference: 5.24 percent on the packet date.
- **Resolution criterion:** YES if FRED series DGS10 shows a value of 5.50 or higher for 2026-11-20. Reference: 5.24 percent on the packet date.
- **Failure condition:** The 10-year US Treasury constant-maturity yield for 2026-11-20 is below 5.50 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-19
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake is recorded by the USGS between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake between 2026-11-15 and 2026-11-22.
- **Failure condition:** The USGS Significant Quakes catalog records no magnitude 6.0 or greater earthquake between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-44
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Democratic candidates win or lead in at least 218 of 435 US House districts in the general election held on 2026-11-03, per Associated Press results compiled between 2026-11-03 and 2026-11-20.
- **Resolution criterion:** Associated Press House results as of 2026-11-20, covering vote counting between 2026-11-03 and 2026-11-20, show Democratic candidates having won or leading in at least 218 of 435 districts.
- **Failure condition:** Associated Press House results as of 2026-11-20 show Democratic candidates winning or leading in 217 or fewer of 435 districts.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-09
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes catalog records a magnitude 7.0 or greater earthquake between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** The USGS Significant Quakes catalog lists an event with magnitude 7.0 or higher.
- **Failure condition:** No magnitude 7.0 or greater earthquake is recorded by the USGS during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-29
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-24
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-20 the US Department of Defense or US Central Command publicly announces a US military strike on at least one target located inside the internationally recognized territory of Iran.
- **Resolution criterion:** An official DoD or CENTCOM release, briefing, or official account post acknowledges a US strike on a target inside Iran conducted between 2026-10-19 and 2026-11-20. Strikes on proxies or vessels outside Iran do not count.
- **Failure condition:** No official DoD or CENTCOM statement acknowledges a US strike inside Iranian territory conducted between 2026-10-19 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-20
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** The USGS catalog records an earthquake of magnitude 6.0 or greater in Russia between 2026-11-15 and 2026-11-21.
- **Resolution criterion:** The USGS Significant Quakes catalog carries a date-added value between 2026-11-15 and 2026-11-21 for an event with magnitude 6.0 or greater located in Russia.
- **Failure condition:** The USGS catalog does not record any magnitude 6.0 or greater earthquake in Russia between 2026-11-15 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-29
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The 10-year Treasury constant maturity yield, published on FRED as series DGS10, is at or above 5.25 percent for the observation dated 2026-11-20. Reference: 5.10 percent on the packet date 2026-10-17.
- **Resolution criterion:** FRED series DGS10 shows a value of 5.25 or higher for the observation dated 2026-11-20. Reference level at seal: 5.10 percent on 2026-10-17. A value below 5.25 resolves false.
- **Failure condition:** The DGS10 observation dated 2026-11-20 is below 5.25 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-28
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** CISA adds a SiteGuard WAF vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-10-19 and 2026-11-20.
- **Resolution criterion:** The CISA KEV JSON feed contains an entry whose vendorProject or product field includes SiteGuard, with dateAdded between 2026-10-19 and 2026-11-20 inclusive.
- **Failure condition:** The SiteGuard WAF flaw is not added to the KEV catalog with a dateAdded inside the 2026-10-19 to 2026-11-20 window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-19
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** A significant cyberattack disrupts Microsoft Exchange services between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** A significant cyberattack disrupts Microsoft Exchange services between 2026-11-15 and 2026-11-22.
- **Failure condition:** No significant cyberattack disrupting Microsoft Exchange services is reported between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-23
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The S&P 500 closes below 7300.00 on at least one trading day between 2026-10-20 and 2026-11-20. Reference: 7712.71 on the packet date 2026-10-19.
- **Resolution criterion:** True if the S&P 500 official daily close (S&P Dow Jones Indices, FRED series SP500) is below 7300.00 on any trading day from 2026-10-20 through 2026-11-20 inclusive. Reference level: 7712.71 on 2026-10-19.
- **Failure condition:** Every S&P 500 official daily close from 2026-10-20 through 2026-11-20 is at or above 7300.00.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-24
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** WTI crude front-month futures settle at or above 110.00 USD per barrel on at least one trading day between 2026-10-20 and 2026-11-20. Reference: 97.75 on the packet date 2026-10-19.
- **Resolution criterion:** True if the official CME NYMEX settlement price for the front-month WTI crude futures contract is at or above 110.00 USD per barrel on any trading day from 2026-10-20 through 2026-11-20. Reference: 97.75 on 2026-10-19.
- **Failure condition:** No front-month WTI settlement from 2026-10-20 through 2026-11-20 reaches 110.00 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-55
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Democratic candidates win at least 218 of the 435 seats in the US House of Representatives in the general election held on 2026-11-03, with Associated Press race calls showing this by 2026-11-24.
- **Resolution criterion:** Associated Press race calls as of 2026-11-24 show Democratic candidates winning at least 218 House seats in the 2026-11-03 general election.
- **Failure condition:** Democrats win fewer than 218 House seats in the 2026-11-03 election, or the House majority is still undecided on 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-58
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Donald Trump and Vladimir Putin meet in person for talks at the same venue between 2026-10-26 and 2026-11-20.
- **Resolution criterion:** At least two of Reuters, AP and BBC report that Trump and Putin were physically together for talks between 2026-10-26 and 2026-11-20, including any three-way meeting with Xi Jinping.
- **Failure condition:** Trump and Putin are not physically together for talks at any time between 2026-10-26 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-27
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** France declares a state of emergency under the law of 3 April 1955 for all or part of its territory in response to the current unrest, with the decree published in the Journal officiel between 2026-10-20 and 2026-11-20.
- **Resolution criterion:** A decree declaring a state of emergency under the law of 3 April 1955 for any part of French territory appears on Legifrance (Journal officiel) with publication date between 2026-10-20 and 2026-11-20 inclusive.
- **Failure condition:** No decree declaring a state of emergency under the law of 3 April 1955 carries a Journal officiel publication date between 2026-10-20 and 2026-11-20; curfews, troop deployments and prefectoral orders alone do not satisfy the condition.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-31
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds at least one Siemens entry with a date-added value between 2026-10-21 and 2026-11-20, following the reported in-the-wild exploitation of a Siemens Software Center flaw.
- **Resolution criterion:** The CISA KEV catalog JSON contains at least one entry whose vendorProject field contains the string Siemens and whose dateAdded value falls between 2026-10-21 and 2026-11-20 inclusive.
- **Failure condition:** The KEV catalog contains no entry with vendorProject containing Siemens and dateAdded between 2026-10-21 and 2026-11-20, including if the flaw was catalogued before 2026-10-21 or never catalogued.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165849ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Siemens'] with dateAdded in [2026-10-21..2026-11-20] across 1805 catalog rows

### KKR-20261020-34
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** USGS catalogs at least one earthquake of magnitude 6.0 or greater with epicenter within 250 km of the 2026-10-20 M6.3 Vanuatu event (USGS id us6000u3jl) and origin time between 2026-10-21 and 2026-11-20.
- **Resolution criterion:** The USGS ComCat earthquake catalog contains at least one event with magnitude 6.0 or greater, epicenter within 250 km of event us6000u3jl, and origin time between 2026-10-21 00:00 UTC and 2026-11-20 23:59 UTC.
- **Failure condition:** No USGS-catalogued event of magnitude 6.0 or greater with epicenter within 250 km of us6000u3jl has an origin time between 2026-10-21 and 2026-11-20.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165849ZZ - sha256 b955fd22a5b2c67d...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-21&endtime=2026-11-21&latitude=-13.9347&longitude=165.5746&maxradiuskm=250&minmagnitude=6.0
  - observed: 6 event(s) returned; top magnitudes [6.8, 6.2, 6.1]

### KKR-20261023-03
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** ICE Brent crude front-month futures settle above 120.00 USD per barrel on at least one trading day between 2026-10-23 and 2026-11-20. Reference: 111.58 on the packet date.
- **Resolution criterion:** ICE Brent Crude futures front-month contract settles strictly above 120.00 USD per barrel on at least one trading day between 2026-10-23 and 2026-11-20 inclusive, per ICE published settlement prices. Reference at seal: 111.58.
- **Failure condition:** Every ICE Brent front-month settlement between 2026-10-23 and 2026-11-20 is at or below 120.00 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-05
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** CISA adds a GitLab vulnerability to its Known Exploited Vulnerabilities catalog with dateAdded between 2026-10-22 and 2026-11-20.
- **Resolution criterion:** The CISA KEV catalog JSON contains at least one entry with vendorProject GitLab and dateAdded between 2026-10-22 and 2026-11-20 inclusive.
- **Failure condition:** No KEV entry with vendorProject GitLab carries a dateAdded between 2026-10-22 and 2026-11-20 inclusive.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165851ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['GitLab'] with dateAdded in [2026-10-22..2026-11-20] across 1805 catalog rows - CVE-2026-97229

### KKR-20261023-22
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** An earthquake of USGS magnitude 6.0 or greater occurs within 100 km of the epicenter of USGS event us6000u43g, the M7.0 east-northeast of Nagqu, China, between 2026-10-23 and 2026-11-21 UTC.
- **Resolution criterion:** TRUE if USGS ComCat lists an event with preferred magnitude 6.0 or greater, origin time between 2026-10-23 and 2026-11-21 UTC, and epicenter within 100 km of event us6000u43g; otherwise FALSE.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurs within 100 km of the us6000u43g epicenter between 2026-10-23 and 2026-11-21 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165851ZZ - sha256 e3b0c44298fc1c14...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid=preferred
  - observed: event id preferred could not be resolved to an epicentre: <HTTPError 404: 'Not Found'>

### KKR-20261023-83
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** military/conflict
- **Claim:** US forces conduct at least one strike on a target on Iranian land territory between 2026-10-24 and 2026-11-20 that US Central Command, the Pentagon or the White House publicly acknowledges.
- **Resolution criterion:** TRUE if US Central Command, the Pentagon or the White House publicly acknowledges a US strike on a target on Iranian land territory that occurred between 2026-10-24 and 2026-11-20, as reported by Reuters or AP.
- **Failure condition:** US forces conducted no publicly acknowledged strike on a target on Iranian land territory between 2026-10-24 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-84
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The ICE front-month Brent crude futures contract settles at or above 125.00 US dollars per barrel on at least one trading day between 2026-10-26 and 2026-11-20. Reference: Brent 111.27 on the packet date.
- **Resolution criterion:** TRUE if the ICE Futures Europe daily settlement price of the front-month Brent crude futures contract is 125.00 US dollars or higher on at least one trading day between 2026-10-26 and 2026-11-20 inclusive. Reference: 111.27 on 2026-10-23.
- **Failure condition:** No ICE front-month Brent settlement at or above 125.00 US dollars occurred on any trading day between 2026-10-26 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-110
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The ICE Brent front-month futures settlement price on 2026-11-20 is below 100.00 USD per barrel. Reference: 111.27 USD per barrel on the packet date, per the packet market snapshot.
- **Resolution criterion:** The ICE Brent front-month settlement price for 2026-11-20 is below 100.00 USD per barrel; 100.00 or higher resolves false. Reference level 111.27 on the packet date.
- **Failure condition:** The ICE Brent front-month settlement price on 2026-11-20 is 100.00 USD per barrel or higher.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-01
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** Between 2026-11-15 and 2026-11-22, a magnitude 6.0 or higher earthquake will be recorded by the USGS in Vanuatu with a depth of less than 50km.
- **Resolution criterion:** The USGS Significant Quakes database records an earthquake in Vanuatu with magnitude ≥6.0 and depth <50km between 2026-11-15 and 2026-11-22.
- **Failure condition:** No earthquake of magnitude 6.0 or higher with depth less than 50km is recorded in Vanuatu between 2026-11-15 and 2026-11-22 in the USGS Significant Quakes database.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-15
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Pacific Ring of Fire between 2026-11-15 and 2026-11-22
- **Resolution criterion:** The USGS Significant Quakes catalog records a magnitude 6.0 or greater earthquake occurring between 2026-11-15 and 2026-11-22.
- **Failure condition:** The USGS Significant Quakes catalog records no magnitude 6.0 or greater earthquake between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-12
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-24
- **Domain:** economics/markets
- **Claim:** The S&P 500 index records at least one official daily close at or below 7200.00 dated between 2026-10-26 and 2026-11-20 inclusive. Reference: 7623.68 on the packet date.
- **Resolution criterion:** True if FRED series SP500, the S&P Dow Jones Indices official close, shows any observation dated 2026-10-26 through 2026-11-20 inclusive at or below 7200.00; otherwise false. Reference: 7623.68 on the packet date.
- **Failure condition:** No S&P 500 official daily close dated 2026-10-26 through 2026-11-20 is at or below 7200.00.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-33
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** Nigeria confirms at least one new Ebola case between 2026-10-26 and 2026-11-20, raising its cumulative confirmed count above the total held on 2026-10-25.
- **Resolution criterion:** TRUE if an NCDC situation report or WHO Disease Outbreak News shows Nigeria with a higher cumulative confirmed Ebola case count for a date between 2026-10-26 and 2026-11-20 than on 2026-10-25.
- **Failure condition:** No additional person in Nigeria is laboratory-confirmed with Ebola between 2026-10-26 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-27
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-24
- **Domain:** cyber
- **Claim:** CISA adds at least one of the PHP2Shell vulnerabilities, CVE-2026-109618 or CVE-2026-109619, to the Known Exploited Vulnerabilities catalog with a dateAdded value between 2026-10-26 and 2026-11-20.
- **Resolution criterion:** True if the CISA KEV catalog JSON feed contains an entry for CVE-2026-109618 or CVE-2026-109619 whose dateAdded field is between 2026-10-26 and 2026-11-20 inclusive.
- **Failure condition:** Neither CVE-2026-109618 nor CVE-2026-109619 appears in the CISA KEV catalog with a dateAdded value inside the window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165852ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['CVE-2026-109618', 'CVE-2026-109619'] with dateAdded in [2026-10-26..2026-11-20] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261028-28
- **Issued:** 2026-10-28  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** No candidate wins more than 50 percent in the 2026-11-03 Georgia US Senate general election, sending the race to a runoff.
- **Resolution criterion:** TRUE if Georgia Secretary of State results (certified, or final unofficial if certification is pending) for the 2026-11-03 US Senate general election show no candidate above 50 percent; FALSE otherwise.
- **Failure condition:** A candidate received more than 50 percent of the votes cast in the 2026-11-03 Georgia US Senate general election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-06
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Philippines between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** The USGS Significant Quakes catalog lists an event with magnitude 6.0 or greater in the Philippines within the event window.
- **Failure condition:** The USGS Significant Quakes catalog does not list an event with magnitude 6.0 or greater in the Philippines within the event window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165853ZZ - sha256 35b67bcdbbb2fc11...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-23&minlatitude=4.5&maxlatitude=21.0&minlongitude=116.0&maxlongitude=127.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261029-07
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-24
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes catalog lists an event with magnitude 6.0 or greater in the Philippines between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** The USGS Significant Quakes catalog lists an event with magnitude 6.0 or greater in the Philippines within the event window.
- **Failure condition:** The USGS Significant Quakes catalog does not list an event with magnitude 6.0 or greater in the Philippines within the event window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165853ZZ - sha256 35b67bcdbbb2fc11...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-23&minlatitude=4.5&maxlatitude=21.0&minlongitude=116.0&maxlongitude=127.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261031-02
- **Issued:** 2026-10-31  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The US Senate passes a bill to fund the government before the 2026-11-21 deadline.
- **Resolution criterion:** The US Senate passes a continuing resolution or appropriations bill before 2026-11-21.
- **Failure condition:** The US Senate fails to pass a continuing resolution or appropriations bill before 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-18
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-24
- **Domain:** military_conflict
- **Claim:** Russian and Ukrainian delegations attend US-mediated talks in Abu Dhabi between 2026-11-04 and 2026-11-20.
- **Resolution criterion:** True if Reuters and AP both report Russian and Ukrainian delegations attended US-mediated talks in Abu Dhabi held between 2026-11-04 and 2026-11-20.
- **Failure condition:** No US-mediated session attended by both Russian and Ukrainian delegations takes place in Abu Dhabi between 2026-11-04 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261108-01
- **Issued:** 2026-11-08  ·  **Deadline:** 2026-11-24
- **Domain:** military/conflict
- **Claim:** Between 2026-11-08 and 2026-11-21 inclusive, US or Israeli forces conduct at least one new airstrike or missile strike on Iranian territory, corroborated by at least two of Reuters, AP, and AFP.
- **Resolution criterion:** True if at least two of Reuters, AP, AFP report a US or Israeli strike on Iranian soil occurring between 2026-11-08 and 2026-11-21. Strikes before 2026-11-08 do not count.
- **Failure condition:** No strike on Iranian territory occurring in the window is corroborated by two of the named wire services by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261108-10
- **Issued:** 2026-11-08  ·  **Deadline:** 2026-11-24
- **Domain:** crime/security
- **Claim:** Polish prosecutors formally charge at least one person over the Krakow shooting between 2026-11-07 and 2026-11-20.
- **Resolution criterion:** TRUE if Polish prosecutors announce charges against a suspect in the Krakow shooting between 2026-11-07 and 2026-11-20, reported by Reuters, AP or PAP; otherwise FALSE.
- **Failure condition:** No person is formally charged over the Krakow shooting between 2026-11-07 and 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261110-55
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** The US House of Representatives adopts at least one article of impeachment against Defense Secretary Pete Hegseth in a floor vote held between 2026-11-10 and 2026-11-20.
- **Resolution criterion:** TRUE if the Clerk of the House roll call record on Congress.gov shows adoption of a resolution containing an article of impeachment against Hegseth with a vote date between 2026-11-10 and 2026-11-20.
- **Failure condition:** The House does not adopt any article of impeachment against Hegseth between 2026-11-10 and 2026-11-20, including because the measure is tabled, referred, defeated or not voted on.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261112-37
- **Issued:** 2026-11-12  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Donald Trump, Xi Jinping and Vladimir Putin hold a dedicated in-person three-way meeting between 2026-11-13 and 2026-11-22, the window around the APEC leaders meeting in Shenzhen.
- **Resolution criterion:** TRUE if at least two of Reuters, AP and AFP report a dedicated in-person meeting of all three leaders held between 2026-11-13 and 2026-11-22; plenaries, gala dinners and group photos do not count.
- **Failure condition:** Trump, Xi and Putin did not meet together in a dedicated three-way session between 2026-11-13 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-16
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-24
- **Domain:** political
- **Claim:** Donald Trump, Vladimir Putin and Xi Jinping hold an in-person trilateral meeting, all three present together, in China between 2026-11-17 and 2026-11-21, around the APEC Leaders Meeting in Shenzhen on 2026-11-18 and 2026-11-19.
- **Resolution criterion:** True if at least two of Reuters, AP, BBC or Xinhua report that the three leaders met together in person in China between 2026-11-17 and 2026-11-21.
- **Failure condition:** No in-person meeting with Trump, Putin and Xi all present together takes place in China between 2026-11-17 and 2026-11-21.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-14
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-24
- **Domain:** economics
- **Claim:** The S&P 500 index closes below 7,400 on at least one trading day between 2026-11-16 and 2026-11-23
- **Resolution criterion:** Reference: 7,561.67 on the packet date. The S&P 500 close is below 7,400 on any day between 2026-11-16 and 2026-11-23.
- **Failure condition:** The S&P 500 close remains at or above 7,400 on every trading day between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260802-07
- **Issued:** 2026-08-02  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** On 2026-11-25, a political scandal involving a U.S. federal official will lead to a formal investigation by Congress, confirmed by a major news outlet.
- **Resolution criterion:** A formal investigation by Congress into a political scandal involving a U.S. federal official is confirmed by a major news outlet on 2026-11-25.
- **Failure condition:** No formal investigation by Congress into a political scandal involving a U.S. federal official is confirmed by a major news outlet on 2026-11-25.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260911-63
- **Issued:** 2026-09-11  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** Democratic candidates win at least 218 of 435 US House seats in the 2026-11-03 general election.
- **Resolution criterion:** True if Associated Press race calls made by 2026-11-23 credit Democrats with 218 or more House seats from the 2026-11-03 election; false otherwise.
- **Failure condition:** Democrats win fewer than 218 House seats in the 2026-11-03 election, or their 218th seat remains undecided on 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-05
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** A political scandal involving a U.S. federal official or elected representative will be confirmed by two major news outlets (e.g., Guardian World, CNBC Top News, NPR News) between 2026-11-15 and 2026-11-22, resulting in a public resignation or indictment.
- **Resolution criterion:** Two major news outlets (Guardian World, CNBC Top News, or NPR News) report that a U.S. federal official or elected representative resigned or was indicted due to a political scandal between 2026-11-15 and 2026-11-22.
- **Failure condition:** No report from two major news outlets confirms a U.S. federal official or elected representative resigned or was indicted due to a political scandal between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-49
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-25
- **Domain:** economics/markets
- **Claim:** The US 10-year constant maturity Treasury yield for 2026-11-20 is at or above 5.50 percent. Reference: 5.26 percent in the packet market snapshot of 2026-10-06.
- **Resolution criterion:** FRED series DGS10 reports a value of 5.50 or higher for 2026-11-20. Reference: 5.26 percent on the packet date 2026-10-06.
- **Failure condition:** The US 10-year constant maturity Treasury yield for 2026-11-20 is below 5.50 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-61
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** Ethiopian forces carry out an air, drone, artillery or ground attack on targets inside the internationally recognized territory of Eritrea between 2026-10-10 and 2026-11-22.
- **Resolution criterion:** TRUE if the Ethiopian government acknowledges such an attack, or at least two of Reuters, AP and AFP report it as established fact rather than solely as an Eritrean claim, for an attack in the window.
- **Failure condition:** No Ethiopian military strike or incursion into Eritrean territory takes place between 2026-10-10 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-49
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-25
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant maturity yield for 2026-11-20 is at or above 5.25 percent. Reference: 5.05 percent in the packet market snapshot of 2026-10-15.
- **Resolution criterion:** FRED series DGS10 reports a value of 5.25 or higher for observation date 2026-11-20, as retrieved on or after 2026-11-25.
- **Failure condition:** The 10-year US Treasury constant maturity yield for 2026-11-20 is below 5.25 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-50
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-25
- **Domain:** economics/markets
- **Claim:** The Nasdaq Composite records a daily close below 24000 on at least one trading day between 2026-10-19 and 2026-11-20. Reference: 26611.73 in the packet market snapshot of 2026-10-15.
- **Resolution criterion:** FRED series NASDAQCOM shows a daily closing value below 24000 for any observation date from 2026-10-19 through 2026-11-20 inclusive, as retrieved on or after 2026-11-25.
- **Failure condition:** Every Nasdaq Composite daily close from 2026-10-19 through 2026-11-20 is at or above 24000.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-59
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-22, a Ukrainian drone or missile strike causes fire or damage at an oil refinery, oil terminal or fuel depot in St Petersburg city or Leningrad Oblast.
- **Resolution criterion:** YES if Reuters or AP, citing Russian regional or Ukrainian officials, reports a Ukrainian strike causing fire or damage at an oil refinery, oil terminal or fuel depot in St Petersburg or Leningrad Oblast between 2026-10-19 and 2026-11-22.
- **Failure condition:** No Ukrainian strike causes fire or damage at any oil refinery, oil terminal or fuel depot in St Petersburg or Leningrad Oblast between 2026-10-19 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-42
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** Donald Trump, Vladimir Putin and Xi Jinping hold an in-person three-way meeting, with no other leader taking part, between 2026-11-14 and 2026-11-22 around the APEC summit in Shenzhen.
- **Resolution criterion:** TRUE if official readouts from at least two of the White House, Kremlin and Xinhua confirm Trump, Putin and Xi met together in person, with no other leader taking part, between 2026-11-14 and 2026-11-22.
- **Failure condition:** No in-person meeting joined by Trump, Putin and Xi and no other leader takes place between 2026-11-14 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-18
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Vanuatu Islands between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** The USGS catalog carries a date-added value for an event with magnitude >= 6.0 in the Vanuatu Islands between 2026-11-15 and 2026-11-22.
- **Failure condition:** The USGS catalog contains no magnitude 6.0 or greater earthquake in the Vanuatu Islands between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-02
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** A Houthi missile or drone attack on Saudi territory kills at least one person between 2026-10-23 and 2026-11-22, confirmed by Saudi authorities.
- **Resolution criterion:** The Saudi Press Agency or Saudi Ministry of Defense confirms at least one person killed on Saudi territory by a Houthi-launched missile or drone in an attack occurring between 2026-10-23 and 2026-11-22.
- **Failure condition:** No Houthi missile or drone attack on Saudi territory between 2026-10-23 and 2026-11-22 kills anyone.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-06
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** The French government declares a state of emergency under the law of 3 April 1955 covering any part of metropolitan France by decree dated between 2026-10-23 and 2026-11-22.
- **Resolution criterion:** A decree declaring a state of emergency under the law of 3 April 1955 covering any part of metropolitan France is published in the Journal officiel de la Republique francaise dated between 2026-10-23 and 2026-11-22.
- **Failure condition:** No state-of-emergency decree under the 1955 law covering metropolitan France is issued between 2026-10-23 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-109
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** US forces strike a target inside Iran, on land or in territorial waters, on a date between 2026-10-26 and 2026-11-22, as confirmed by US Central Command or the White House.
- **Resolution criterion:** A US Central Command release or White House statement confirms US strikes on targets inside Iran dated between 2026-10-26 and 2026-11-22, and Reuters or AP carries the confirmation.
- **Failure condition:** No US strike on a target inside Iran took place between 2026-10-26 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-60
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** The Democratic Party wins at least 218 of the 435 seats in the United States House of Representatives in the general election held on 2026-11-03.
- **Resolution criterion:** By the deadline, the Associated Press has projected, or Clerk of the House results show, Democrats winning at least 218 House seats in the 2026-11-03 general election.
- **Failure condition:** Democrats win fewer than 218 of the 435 House seats in the 2026-11-03 general election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-18
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-25
- **Domain:** crime/security
- **Claim:** Between 2026-10-25 and 2026-11-22 inclusive, Queensland Police Service publicly announces that at least one person has been charged over the Loganholme drive-by shooting reported on 2026-10-25.
- **Resolution criterion:** True if a Queensland Police Service media release or Queensland court listing records at least one person charged over the Loganholme shooting, with the charge announced 2026-10-25 through 2026-11-22 inclusive; otherwise false.
- **Failure condition:** No person has been charged by Queensland Police over the Loganholme shooting with the charge announced on or before 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261101-01
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-25
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value for a critical zero-day or actively exploited vulnerability between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** A new entry appears in the CISA Known Exploited Vulnerabilities catalog with a date-added value falling within the event window.
- **Failure condition:** The CISA KEV catalog shows no new entries with a date-added value between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261105-14
- **Issued:** 2026-11-05  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for Mozambique between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A forest fire notification is issued by GDACS for Mozambique between 2026-11-16 and 2026-11-23.
- **Failure condition:** GDACS does not issue a forest fire notification for Mozambique between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261105-15
- **Issued:** 2026-11-05  ·  **Deadline:** 2026-11-25
- **Domain:** economics
- **Claim:** The Bank of England raises its interest rate by at least 25 basis points between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The Bank of England raises its interest rate by at least 25 basis points between 2026-11-16 and 2026-11-23.
- **Failure condition:** The Bank of England does not raise its interest rate by at least 25 basis points between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261105-16
- **Issued:** 2026-11-05  ·  **Deadline:** 2026-11-25
- **Domain:** cyber
- **Claim:** A cyberattack disrupts critical infrastructure in France between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A cyberattack disrupts critical infrastructure in France between 2026-11-16 and 2026-11-23.
- **Failure condition:** No cyberattack disrupts critical infrastructure in France between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261105-17
- **Issued:** 2026-11-05  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** Joshua Wong is released from prison in Hong Kong between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** Joshua Wong is released from prison in Hong Kong between 2026-11-16 and 2026-11-23.
- **Failure condition:** Joshua Wong is not released from prison in Hong Kong between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-17
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** Donald Trump, Xi Jinping and Vladimir Putin hold a dedicated in-person three-leader meeting between 2026-11-14 and 2026-11-22.
- **Resolution criterion:** An official readout from the White House, the Kremlin or the Chinese Foreign Ministry confirms a dedicated three-leader meeting of Trump, Xi and Putin, separate from any multilateral summit session, held in person between 2026-11-14 and 2026-11-22.
- **Failure condition:** No dedicated in-person meeting of all three leaders takes place between 2026-11-14 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-39
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** Delhi records an official daily AQI of 401 or higher, the Severe band, on at least one day between 2026-11-09 and 2026-11-22.
- **Resolution criterion:** True if the CPCB 4 PM National AQI Bulletin lists Delhi at 401 or higher for any date from 2026-11-09 through 2026-11-22.
- **Failure condition:** The CPCB daily AQI for Delhi stays at 400 or below on every day from 2026-11-09 through 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-08
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A forest fire notification is catalogued by GDACS for Mozambique between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The GDACS Alerts feed records a new event with eventtype WF and location Mozambique with a date-added value between 2026-11-16 and 2026-11-23.
- **Failure condition:** The GDACS Alerts feed contains no new event with location Mozambique and eventtype WF with a date-added value between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-10
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** A US federal judge issues a ruling in the Home Office asylum seeker kidnapping case between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A US federal court docket records a new entry with the case title containing 'Home Office' and 'asylum seeker' and an event date between 2026-11-16 and 2026-11-23.
- **Failure condition:** No new docket entry for the Home Office asylum seeker case with an event date between 2026-11-16 and 2026-11-23 appears in the US federal court record.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261107-11
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake is recorded by USGS in Japan between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The USGS Significant Quakes feed records an event with magnitude 5.0 or greater and location Japan with an event date between 2026-11-16 and 2026-11-23.
- **Failure condition:** The USGS Significant Quakes feed contains no event with magnitude 5.0 or greater and location Japan with an event date between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165853ZZ - sha256 fc739653da08075d...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-16&endtime=2026-11-24&minlatitude=24.0&maxlatitude=46.0&minlongitude=122.0&maxlongitude=146.0&minmagnitude=5.0
  - observed: 4 event(s) returned; top magnitudes [5.4, 5.3, 5.2]

### KKR-20261107-12
- **Issued:** 2026-11-07  ·  **Deadline:** 2026-11-25
- **Domain:** cyber
- **Claim:** A cyberattack causes a service disruption to a major French bank between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A wire service reports a service disruption to a major French bank caused by a cyberattack with a report date between 2026-11-16 and 2026-11-23.
- **Failure condition:** No wire service reports a service disruption to a major French bank caused by a cyberattack with a report date between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261108-34
- **Issued:** 2026-11-08  ·  **Deadline:** 2026-11-25
- **Domain:** military_conflict
- **Claim:** Russia launches a major offensive operation in Ukraine that results in the capture of a town with a population over 50,000 between 2026-11-15 and 2026-11-22.
- **Resolution criterion:** Russia launches a major offensive operation in Ukraine that results in the capture of a town with a population over 50,000 between 2026-11-15 and 2026-11-22.
- **Failure condition:** Russia does not launch a major offensive operation in Ukraine that results in the capture of a town with a population over 50,000 between 2026-11-15 and 2026-11-22.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261109-01
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-25
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-16 and 2026-11-23 for a vulnerability with 'SSHole' in its title.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-16 and 2026-11-23 for a vulnerability with 'SSHole' in its title.
- **Failure condition:** The CISA KEV catalog does not carry a date-added value between 2026-11-16 and 2026-11-23 for a vulnerability with 'SSHole' in its title.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165854ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['SSHole'] with dateAdded in [2026-11-16..2026-11-23] across 1805 catalog rows

### KKR-20261109-24
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-25
- **Domain:** military/conflict
- **Claim:** UKMTO logs at least one new incident of a commercial vessel attacked or seized in the Strait of Hormuz or Gulf of Oman between 2026-11-10 and 2026-11-23.
- **Resolution criterion:** The UKMTO incident list shows at least one attack, strike, or seizure of a merchant vessel in the Strait of Hormuz or Gulf of Oman dated 2026-11-10 to 2026-11-23 inclusive.
- **Failure condition:** The UKMTO incident list records no attack, strike, or seizure of a merchant vessel in the Hormuz or Gulf of Oman area dated within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-13
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake is recorded by USGS between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The USGS Significant Quakes catalog records at least one event with magnitude 5.0 or greater between 2026-11-16 and 2026-11-23.
- **Failure condition:** The USGS Significant Quakes catalog records no events with magnitude 5.0 or greater between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-15
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A forest fire is recorded by GDACS in Nigeria between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** GDACS Alerts records a forest fire in Nigeria between 2026-11-16 and 2026-11-23.
- **Failure condition:** GDACS Alerts records no forest fire in Nigeria between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-11
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-25
- **Domain:** military_conflict
- **Claim:** Iran launches a drone or missile attack on a US military base in Bahrain between 2026-11-16 and 2026-11-23
- **Resolution criterion:** The event is confirmed if two or more wire services (e.g., Reuters, AP, AFP) report a kinetic attack on a US base in Bahrain within the window.
- **Failure condition:** No kinetic attack on a US base in Bahrain is reported by two wire services within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261115-12
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A magnitude 5.0 or greater earthquake occurs in the Philippines between 2026-11-16 and 2026-11-23
- **Resolution criterion:** The USGS reports an earthquake with magnitude 5.0 or greater in the Philippines with an origin time between 2026-11-16 and 2026-11-23.
- **Failure condition:** The USGS reports no earthquakes with magnitude 5.0 or greater in the Philippines between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165854ZZ - sha256 89abf0aa0bbae994...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-16&endtime=2026-11-24&minlatitude=4.5&maxlatitude=21.0&minlongitude=116.0&maxlongitude=127.0&minmagnitude=5.0
  - observed: 2 event(s) returned; top magnitudes [5.1, 5]

### KKR-20261115-13
- **Issued:** 2026-11-15  ·  **Deadline:** 2026-11-25
- **Domain:** economics
- **Claim:** A major US airline announces a pilot strike between 2026-11-16 and 2026-11-23
- **Resolution criterion:** A major US airline (e.g., Delta, United, American) announces a pilot strike that will begin within 30 days, reported by two wire services.
- **Failure condition:** No major US airline announces a pilot strike between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261116-07
- **Issued:** 2026-11-16  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A new forest fire notification is issued by GDACS for Australia between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A new forest fire notification is issued by GDACS for Australia between 2026-11-16 and 2026-11-23.
- **Failure condition:** No new forest fire notification is issued by GDACS for Australia in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261116-08
- **Issued:** 2026-11-16  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A new forest fire notification is issued by GDACS for Botswana between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A new forest fire notification is issued by GDACS for Botswana between 2026-11-16 and 2026-11-23.
- **Failure condition:** No new forest fire notification is issued by GDACS for Botswana in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261116-09
- **Issued:** 2026-11-16  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A new forest fire notification is issued by GDACS for Nigeria between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A new forest fire notification is issued by GDACS for Nigeria between 2026-11-16 and 2026-11-23.
- **Failure condition:** No new forest fire notification is issued by GDACS for Nigeria in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261116-10
- **Issued:** 2026-11-16  ·  **Deadline:** 2026-11-25
- **Domain:** disaster
- **Claim:** A new flood alert is issued by GDACS for Croatia between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** A new flood alert is issued by GDACS for Croatia between 2026-11-16 and 2026-11-23.
- **Failure condition:** No new flood alert is issued by GDACS for Croatia in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261118-12
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-25
- **Domain:** political
- **Claim:** Hakeem Jeffries is elected Speaker of the House of Representatives between 2026-11-20 and 2026-11-23.
- **Resolution criterion:** A roll call vote recorded on Congress.gov confirms Hakeem Jeffries received a majority of votes cast for Speaker of the House between 2026-11-20 and 2026-11-23.
- **Failure condition:** Congress.gov does not record a roll call vote confirming Hakeem Jeffries as Speaker of the House between 2026-11-20 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-14
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-26
- **Domain:** military
- **Claim:** The UK deploys more than 100 Typhoon fighter jets to Saudi Arabia between 2026-11-20 and 2026-11-24.
- **Resolution criterion:** UK government reports or wire services confirm the deployment of more than 100 Typhoon fighter jets to Saudi Arabia between 2026-11-20 and 2026-11-24.
- **Failure condition:** UK government reports or wire services confirm the deployment of 100 or fewer Typhoon fighter jets to Saudi Arabia between 2026-11-20 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-07
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-26
- **Domain:** military_conflict
- **Claim:** A confirmed military strike occurs in the Strait of Hormuz between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** Two or more independent wire services report a confirmed military strike in the Strait of Hormuz between 2026-11-16 and 2026-11-23.
- **Failure condition:** No two independent wire services report a confirmed military strike in the Strait of Hormuz between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-09
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-26
- **Domain:** disaster
- **Claim:** A confirmed earthquake of magnitude 6.0 or greater occurs in Papua New Guinea between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The USGS catalog lists an earthquake in Papua New Guinea with a magnitude of 6.0 or greater between 2026-11-16 and 2026-11-23.
- **Failure condition:** The USGS catalog does not list an earthquake in Papua New Guinea with a magnitude of 6.0 or greater between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165854ZZ - sha256 c1320636ab66e347...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-16&endtime=2026-11-24&minlatitude=-12.0&maxlatitude=0.0&minlongitude=140.0&maxlongitude=156.0&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261113-11
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-26
- **Domain:** political
- **Claim:** The UN Security Council adopts a new resolution on Iran between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** The UN Security Council adopts a new resolution on Iran between 2026-11-16 and 2026-11-23.
- **Failure condition:** The UN Security Council does not adopt a new resolution on Iran between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261113-12
- **Issued:** 2026-11-13  ·  **Deadline:** 2026-11-26
- **Domain:** crime_security
- **Claim:** A confirmed terrorist attack occurs in the United States between 2026-11-16 and 2026-11-23.
- **Resolution criterion:** Two or more independent wire services report a confirmed terrorist attack in the United States between 2026-11-16 and 2026-11-23.
- **Failure condition:** No two independent wire services report a confirmed terrorist attack in the United States between 2026-11-16 and 2026-11-23.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-01
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-26
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Solomon Islands between 2026-11-17 and 2026-11-24.
- **Resolution criterion:** A magnitude 6.0 or greater earthquake occurs in the Solomon Islands between 2026-11-17 and 2026-11-24.
- **Failure condition:** No magnitude 6.0 or greater earthquake occurs in the Solomon Islands between 2026-11-17 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261114-02
- **Issued:** 2026-11-14  ·  **Deadline:** 2026-11-26
- **Domain:** disaster
- **Claim:** A magnitude 5.5 or greater earthquake occurs in Peru between 2026-11-17 and 2026-11-24.
- **Resolution criterion:** A magnitude 5.5 or greater earthquake occurs in Peru between 2026-11-17 and 2026-11-24.
- **Failure condition:** No magnitude 5.5 or greater earthquake occurs in Peru between 2026-11-17 and 2026-11-24.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165854ZZ - sha256 515c0addf8ea0279...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-17&endtime=2026-11-25&minlatitude=-18.5&maxlatitude=0.0&minlongitude=-81.5&maxlongitude=-68.5&minmagnitude=5.5
  - observed: 2 event(s) returned; top magnitudes [6.7, 5.9]

### KKR-20261118-13
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-26
- **Domain:** political
- **Claim:** The ICJ issues a ruling on the Rohingya genocide case against Myanmar between 2026-11-20 and 2026-11-24.
- **Resolution criterion:** The International Court of Justice publishes a judgment document regarding the Rohingya genocide case against Myanmar with a date between 2026-11-20 and 2026-11-24.
- **Failure condition:** The International Court of Justice does not publish a judgment document regarding the Rohingya genocide case against Myanmar with a date between 2026-11-20 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261118-14
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-26
- **Domain:** disaster
- **Claim:** The USGS Significant Quakes catalog records an earthquake of magnitude 6.0 or greater between 2026-11-20 and 2026-11-24.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with a magnitude of 6.0 or greater with a date between 2026-11-20 and 2026-11-24.
- **Failure condition:** The USGS Significant Quakes catalog does not record an event with a magnitude of 6.0 or greater with a date between 2026-11-20 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261118-15
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-26
- **Domain:** political
- **Claim:** Jensen Huang appears before the Senate Banking Committee between 2026-11-20 and 2026-11-24.
- **Resolution criterion:** A Senate Banking Committee hearing transcript or schedule confirms Jensen Huang testified or appeared before the committee on a date between 2026-11-20 and 2026-11-24.
- **Failure condition:** A Senate Banking Committee hearing transcript or schedule does not confirm Jensen Huang testified or appeared before the committee on a date between 2026-11-20 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261118-16
- **Issued:** 2026-11-18  ·  **Deadline:** 2026-11-26
- **Domain:** political
- **Claim:** The EU formally approves the €45 billion loan to Ukraine between 2026-11-20 and 2026-11-24.
- **Resolution criterion:** The European Union publishes an official decision or press release formally approving the €45 billion loan to Ukraine with a date between 2026-11-20 and 2026-11-24.
- **Failure condition:** The European Union does not publish an official decision or press release formally approving the €45 billion loan to Ukraine with a date between 2026-11-20 and 2026-11-24.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).
