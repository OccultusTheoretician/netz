# KKR RESOLUTION AUDIT PACKET
Generated 271658Z NOV 26 · 197 projections (part 7 of 8; packet total 2360) past deadline, awaiting adjudication.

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

### KKR-20260923-31
- **Issued:** 2026-09-23  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The US Treasury 10-year par yield closes at or above 5.25 percent on at least one business day between 2026-09-24 and 2026-11-13. Reference: 5.06 percent on the packet date, 2026-09-23.
- **Resolution criterion:** TRUE if the Daily Treasury Par Yield Curve Rates series carries a 10-year value of 5.25 or greater on any business day dated 2026-09-24 through 2026-11-13 inclusive.
- **Failure condition:** Every 10-year par yield published for business days inside the window is below 5.25 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-30
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** The President approves a major disaster declaration for the State of Hawaii covering Hurricane Nolo impacts between 2026-09-26 and 2026-11-13.
- **Resolution criterion:** TRUE if OpenFEMA DisasterDeclarationsSummaries lists a DR declaration for Hawaii with declarationDate from 2026-09-26 through 2026-11-13 and an incident period touching 2026-09-24 through 2026-09-28; otherwise FALSE.
- **Failure condition:** No major disaster (DR) declaration for Hawaii with an incident period touching 2026-09-24 through 2026-09-28 is approved between 2026-09-26 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-45
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-16
- **Domain:** economic
- **Claim:** The 10-year US Treasury yield (reference: 5.21 percent on 2026-09-25, per the Treasury daily par yield curve) will reach 5.50 percent or higher on at least one business day between 2026-10-02 and 2026-11-13.
- **Resolution criterion:** The US Treasury Daily Par Yield Curve Rates (home.treasury.gov) show a 10-year rate of 5.50 percent or higher on at least one business day within 2026-10-02 to 2026-11-13 inclusive.
- **Failure condition:** The Treasury daily par yield curve 10-year rate does not reach 5.50 percent on any business day within 2026-10-02 to 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165757ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 29 business days in window; max BC_10YEAR 5.31 on 2026-10-05; threshold >= 5.50; 0 day(s) satisfying

### KKR-20260926-47
- **Issued:** 2026-09-26  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** CNN remains excluded from the standing White House press pool rotation for Air Force One travel as of 2026-11-16.
- **Resolution criterion:** WHCA statements or two independent outlets confirm CNN is excluded from the standard Air Force One pool rotation on 2026-11-16.
- **Failure condition:** CNN is confirmed as part of the standard Air Force One press pool rotation on or before 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-50
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** Between 2026-10-01 and 2026-11-06, the US President signs an executive order or proclamation that suspends, lifts or terminates the ban on imports of Canadian alcohol, dairy products or motorcycles that took effect on 2026-09-29.
- **Resolution criterion:** A presidential document signed 2026-10-01 through 2026-11-06 that suspends, lifts or terminates the import ban on Canadian alcohol, dairy or motorcycles appears on federalregister.gov or whitehouse.gov by the deadline.
- **Failure condition:** The US import ban on Canadian alcohol, dairy products and motorcycles stays in force in full through 2026-11-06.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-19
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-16
- **Domain:** crime/security
- **Claim:** At least one person is criminally charged in connection with the September 2026 security incident at RAF Fairford between 2026-10-05 and 2026-11-13.
- **Resolution criterion:** True if Counter Terrorism Policing or the Crown Prosecution Service announces a charge tied to the RAF Fairford incident dated between 2026-10-05 and 2026-11-13, as reported by BBC or the Guardian.
- **Failure condition:** No person is charged over the RAF Fairford incident between 2026-10-05 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-15
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** The US Senate confirms the nomination of a new Federal Reserve Board member between 2026-10-16 and 2026-11-13.
- **Resolution criterion:** The US Senate confirms the nomination of a new Federal Reserve Board member between 2026-10-16 and 2026-11-13.
- **Failure condition:** The US Senate does not confirm the nomination of a new Federal Reserve Board member between 2026-10-16 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-18
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-16
- **Domain:** military_conflict
- **Claim:** Ethiopia and Eritrea agree to a ceasefire or de-escalation of hostilities between 2026-10-16 and 2026-11-13.
- **Resolution criterion:** Ethiopia and Eritrea agree to a ceasefire or de-escalation of hostilities between 2026-10-16 and 2026-11-13.
- **Failure condition:** Ethiopia and Eritrea do not agree to a ceasefire or de-escalation of hostilities between 2026-10-16 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261010-26
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** The Brent crude oil price closes at or above 110.00 on the ICE exchange between 2026-11-09 and 2026-11-13. Reference: 104.72 on the packet date.
- **Resolution criterion:** The Brent crude oil price closing value on the ICE exchange is 110.00 or higher on at least one day between 2026-11-09 and 2026-11-13.
- **Failure condition:** The Brent crude oil price closing value remains below 110.00 on every day between 2026-11-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-31
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** ICE Brent front-month crude futures (January 2027 contract) settle above 100.00 USD per barrel on 2026-11-13. Reference: front-month Brent at 106.95 on the packet date.
- **Resolution criterion:** TRUE if the ICE Brent front-month futures settlement price for 2026-11-13 is above 100.00 USD per barrel. Reference: 106.95 on 2026-10-12.
- **Failure condition:** ICE Brent front-month futures settle at or below 100.00 USD per barrel on 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-32
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** CISA adds the critical SonicWall SMA 1000 vulnerability CVE-2026-102255 to its Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-13 and 2026-11-13.
- **Resolution criterion:** TRUE if the CISA KEV catalog JSON lists CVE-2026-102255 with a dateAdded value between 2026-10-13 and 2026-11-13 inclusive.
- **Failure condition:** CISA does not add CVE-2026-102255 to the KEV catalog between 2026-10-13 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165759ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-102255'] with dateAdded in [2026-10-13..2026-11-13] across 1805 catalog rows

### KKR-20261012-33
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** CISA adds the maximum-severity GitLab code execution vulnerability CVE-2026-97229 to its Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-13 and 2026-11-13.
- **Resolution criterion:** TRUE if the CISA KEV catalog JSON lists CVE-2026-97229 with a dateAdded value between 2026-10-13 and 2026-11-13 inclusive.
- **Failure condition:** CISA does not add CVE-2026-97229 to the KEV catalog between 2026-10-13 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165759ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['CVE-2026-97229'] with dateAdded in [2026-10-13..2026-11-13] across 1805 catalog rows - CVE-2026-97229

### KKR-20261012-37
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** At least one earthquake of magnitude 6.0 or greater occurs within 150 km of the epicenter of the M 7.7 Panama earthquake (USGS event us6000u18k) with origin time between 2026-10-13 and 2026-11-12 UTC.
- **Resolution criterion:** TRUE if the USGS ComCat catalog lists an event of magnitude 6.0 or greater within 150 km of the us6000u18k epicenter with origin time between 2026-10-13 and 2026-11-12 UTC.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurs within 150 km of the us6000u18k epicenter between 2026-10-13 and 2026-11-12 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165800ZZ - sha256 61fb1be31f865d35...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-13&endtime=2026-11-13&latitude=7.6069&longitude=-80.7566&maxradiuskm=150&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261012-71
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** An earthquake of magnitude 6.0 or greater occurs within 150 km of the epicenter of USGS event us6000u18k, the M7.7 Panama earthquake, between 2026-10-13 and 2026-11-12 UTC.
- **Resolution criterion:** YES if the USGS ComCat catalog lists an event of magnitude 6.0 or greater within 150 km of the us6000u18k epicenter with an origin time between 2026-10-13 and 2026-11-12 UTC.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurred within 150 km of the us6000u18k epicenter between 2026-10-13 and 2026-11-12 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165801ZZ - sha256 61fb1be31f865d35...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-13&endtime=2026-11-13&latitude=7.6069&longitude=-80.7566&maxradiuskm=150&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261014-26
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** Between 2026-10-15 and 2026-11-13, CISA adds a Ghostscript vulnerability to the KEV catalog.
- **Resolution criterion:** The CISA KEV catalog JSON contains an entry whose vendorProject or product field contains Ghostscript, with dateAdded between 2026-10-15 and 2026-11-13 inclusive.
- **Failure condition:** No KEV entry naming Ghostscript carries a dateAdded between 2026-10-15 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165801ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Ghostscript'] with dateAdded in [2026-10-15..2026-11-13] across 1805 catalog rows

### KKR-20261014-30
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** An earthquake of magnitude 6.0 or greater occurs within 150 km of the USGS epicenter of the M7.7 Panama event us6000u18k, with origin time between 2026-10-15 and 2026-11-13 UTC.
- **Resolution criterion:** The USGS ComCat catalog lists an event of magnitude 6.0 or greater with epicenter within 150 km of event us6000u18k and origin time between 2026-10-15 00:00 UTC and 2026-11-13 23:59 UTC.
- **Failure condition:** No USGS-catalogued earthquake of magnitude 6.0 or greater occurs within 150 km of us6000u18k between 2026-10-15 and 2026-11-13 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165802ZZ - sha256 d05603a11415712b...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-15&endtime=2026-11-14&latitude=7.6069&longitude=-80.7566&maxradiuskm=150&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261014-43
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** CISA adds at least one Microsoft vulnerability to the KEV catalog with a date-added value between 2026-11-10 and 2026-11-12, around the scheduled November 2026 Patch Tuesday on 2026-11-10.
- **Resolution criterion:** The CISA KEV catalog carries at least one entry with vendorProject Microsoft and a dateAdded value between 2026-11-10 and 2026-11-12 inclusive.
- **Failure condition:** CISA adds no Microsoft CVE to KEV with a dateAdded from 2026-11-10 through 2026-11-12.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165803ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Microsoft'] with dateAdded in [2026-11-10..2026-11-12] across 1805 catalog rows - CVE-2026-124194

### KKR-20261020-13
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Vanuatu Islands between 2026-11-10 and 2026-11-14.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with a magnitude of 6.0 or greater in the Vanuatu Islands between 2026-11-10 and 2026-11-14.
- **Failure condition:** The USGS Significant Quakes catalog records no events with a magnitude of 6.0 or greater in the Vanuatu Islands between 2026-11-10 and 2026-11-14.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165804ZZ - sha256 1563960b62439664...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-10&endtime=2026-11-15&minlatitude=-20.5&maxlatitude=-13.0&minlongitude=166.0&maxlongitude=170.5&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261023-32
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** After disclosure of the CVSS 10.0 GitLab code execution flaw, the CISA KEV catalog adds at least one entry with vendorProject GitLab and a dateAdded value between 2026-10-22 and 2026-11-12.
- **Resolution criterion:** Fetch the CISA known exploited vulnerabilities JSON catalog after the deadline; true if any entry has vendorProject equal to GitLab and dateAdded from 2026-10-22 through 2026-11-12 inclusive.
- **Failure condition:** No KEV entry with vendorProject GitLab has a dateAdded value from 2026-10-22 through 2026-11-12.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165804ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Fetch', 'GitLab'] with dateAdded in [2026-10-22..2026-11-12] across 1805 catalog rows - CVE-2026-97229

### KKR-20261023-37
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** France declares a state of emergency covering any part of metropolitan France between 2026-10-23 and 2026-11-12.
- **Resolution criterion:** The Journal Officiel on Legifrance publishes a decree declaring a state of emergency under the 1955 law that covers any part of metropolitan France, dated 2026-10-23 through 2026-11-12 inclusive.
- **Failure condition:** No decree declaring a state of emergency for any part of metropolitan France is issued from 2026-10-23 through 2026-11-12.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-41
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** The Federal Register publishes a presidential executive order addressing mortgage insurance or mortgage refinancing costs between 2026-10-26 and 2026-11-13.
- **Resolution criterion:** TRUE if the Federal Register lists an executive order whose text addresses mortgage insurance or mortgage refinancing costs, with a publication date between 2026-10-26 and 2026-11-13.
- **Failure condition:** No executive order addressing mortgage insurance or mortgage refinancing costs is published in the Federal Register between 2026-10-26 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-03
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A magnitude 7.0 or greater earthquake occurs between 2026-11-01 and 2026-11-15
- **Resolution criterion:** The USGS catalog records an event with a magnitude of 7.0 or greater
- **Failure condition:** No USGS event with a magnitude of 7.0 or greater is recorded by 2026-11-15
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-08
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** The USGS catalog records an earthquake of Magnitude 6.0 or greater in the Bonin Islands region between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** The USGS catalog records an earthquake of Magnitude 6.0 or greater in the Bonin Islands region between 2026-11-01 and 2026-11-14.
- **Failure condition:** The USGS catalog records no earthquake of Magnitude 6.0 or greater in the Bonin Islands region during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-09
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** military
- **Claim:** Saudi Arabia and Iran sign a bilateral security agreement to reduce tensions in the Red Sea between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** Saudi Arabia and Iran sign a bilateral security agreement to reduce tensions in the Red Sea between 2026-11-01 and 2026-11-14.
- **Failure condition:** Saudi Arabia and Iran do not sign a bilateral security agreement to reduce tensions in the Red Sea during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-11
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** military
- **Claim:** A major cyberattack disrupts power generation in Sudan between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** A major cyberattack disrupts power generation in Sudan between 2026-11-01 and 2026-11-14.
- **Failure condition:** No major cyberattack disrupting power generation in Sudan is reported during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-12
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The European Central Bank cuts its main refinancing rate by at least 25 basis points between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** The European Central Bank cuts its main refinancing rate by at least 25 basis points between 2026-11-01 and 2026-11-14.
- **Failure condition:** The European Central Bank does not cut its main refinancing rate by at least 25 basis points during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-13
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for a major population center in Indonesia between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** A forest fire notification is issued by GDACS for a major population center in Indonesia between 2026-11-01 and 2026-11-14.
- **Failure condition:** GDACS does not issue a forest fire notification for a major population center in Indonesia during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-14
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** The UK government announces a new policy to incentivize carmakers to turn EVs into grid storage between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** The UK government announces a new policy to incentivize carmakers to turn EVs into grid storage between 2026-11-01 and 2026-11-14.
- **Failure condition:** The UK government does not announce a new policy to incentivize carmakers to turn EVs into grid storage during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-48
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-109618 or CVE-2026-109619, the PHP2Shell remote code execution flaws, to its Known Exploited Vulnerabilities catalog between 2026-10-26 and 2026-11-13.
- **Resolution criterion:** TRUE if the CISA KEV catalog lists CVE-2026-109618 or CVE-2026-109619 with a dateAdded value between 2026-10-26 and 2026-11-13 inclusive; otherwise FALSE.
- **Failure condition:** CISA did not add either PHP2Shell CVE to the KEV catalog between 2026-10-26 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165805ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['CVE-2026-109618', 'CVE-2026-109619'] with dateAdded in [2026-10-26..2026-11-13] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261029-27
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** CISA adds a Cisco ASA or FTD vulnerability to the Known Exploited Vulnerabilities catalog between 2026-10-29 and 2026-11-12.
- **Resolution criterion:** The CISA KEV catalog contains an entry with vendorProject Cisco, a product field naming ASA or FTD, and a dateAdded value between 2026-10-29 and 2026-11-12 inclusive.
- **Failure condition:** CISA adds no Cisco ASA or FTD vulnerability to the KEV catalog between 2026-10-29 and 2026-11-12.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165807ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['Cisco'] with dateAdded in [2026-10-29..2026-11-12] across 1805 catalog rows - CVE-2026-20320, CVE-2026-76418

### KKR-20261030-09
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** The UK Home Office issues a travel ban for a specific individual between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** The UK Home Office publishes a notice of a travel ban for a named individual on or before 2026-11-15.
- **Failure condition:** The UK Home Office issues no new travel bans during the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261030-11
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A forest fire notification is issued by GDACS for Mozambique between 2026-11-01 and 2026-11-14
- **Resolution criterion:** A forest fire notification is issued by GDACS for Mozambique between 2026-11-01 and 2026-11-14
- **Failure condition:** GDACS does not issue a forest fire notification for Mozambique between 2026-11-01 and 2026-11-14
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261030-13
- **Issued:** 2026-10-30  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A significant earthquake (Magnitude 6.0 or higher) is recorded by USGS between 2026-11-01 and 2026-11-14
- **Resolution criterion:** A significant earthquake (Magnitude 6.0 or higher) is recorded by USGS between 2026-11-01 and 2026-11-14
- **Failure condition:** USGS does not record an earthquake of Magnitude 6.0 or higher between 2026-11-01 and 2026-11-14
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261031-03
- **Issued:** 2026-10-31  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The S&P 500 closes below 7,400 on at least one trading day between 2026-11-02 and 2026-11-13
- **Resolution criterion:** The S&P 500 settles below 7,400 on a NYSE trading day between 2026-11-02 and 2026-11-13
- **Failure condition:** The S&P 500 does not close below 7,400 on any trading day in the window
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261101-09
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The 10-year US Treasury yield closes above 5.00 percent on at least one trading day between 2026-11-09 and 2026-11-13. Reference: 4.93 on the packet date.
- **Resolution criterion:** The 10-year Treasury yield settlement price is strictly greater than 5.00 on the final close of the window.
- **Failure condition:** The 10-year US Treasury yield closes at or below 5.00 on every trading day between 2026-11-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165808ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 4 business days in window; max BC_10YEAR 5.15 on 2026-11-13; threshold > 5.00; 2 day(s) satisfying

### KKR-20261101-11
- **Issued:** 2026-11-01  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** Brent crude oil closes above 115.00 on at least one trading day between 2026-11-09 and 2026-11-13. Reference: 113.43 on the packet date.
- **Resolution criterion:** The Brent crude oil settlement price is strictly greater than 115.00 on the final close of the window.
- **Failure condition:** Brent crude oil closes at or below 115.00 on every trading day between 2026-11-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-02
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The S&P 500 index closes below 7,400 on any trading day between 2026-11-10 and 2026-11-13.
- **Resolution criterion:** The S&P 500 index closes below 7,400 on any trading day between 2026-11-10 and 2026-11-13. Reference: 7,586.77 on the packet date.
- **Failure condition:** The S&P 500 index does not close below 7,400 on any trading day between 2026-11-10 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-06
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** economics
- **Claim:** The Brent crude oil price falls below 95 per barrel on any trading day between 2026-11-10 and 2026-11-13.
- **Resolution criterion:** The Brent crude oil price falls below 95 per barrel on any trading day between 2026-11-10 and 2026-11-13. Reference: 103.31 on the packet date.
- **Failure condition:** The Brent crude oil price does not fall below 95 per barrel on any trading day between 2026-11-10 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-07
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** The US imposes new sanctions on Iran's Qeshm Island.
- **Resolution criterion:** The US Treasury OFAC publishes a notice of sanctions targeting entities or assets on Qeshm Island.
- **Failure condition:** The US Treasury OFAC does not publish a notice of sanctions targeting entities or assets on Qeshm Island.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-08
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** military/conflict
- **Claim:** A new Russian offensive operation begins in the Kherson region.
- **Resolution criterion:** Two hostile sides report a new Russian offensive operation in the Kherson region between 2026-11-06 and 2026-11-13.
- **Failure condition:** Two hostile sides do not report a new Russian offensive operation in the Kherson region between 2026-11-06 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-09
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** The Brent crude oil price rises above 110 USD per barrel.
- **Resolution criterion:** Brent crude oil price exceeds 110 USD per barrel.
- **Failure condition:** Brent crude oil price does not exceed 110 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-10
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** cyber
- **Claim:** A new cyberattack disrupts supermarket freezers across Europe.
- **Resolution criterion:** Two independent sources report a new cyberattack disrupting supermarket freezers across Europe between 2026-11-06 and 2026-11-13.
- **Failure condition:** Two independent sources do not report a new cyberattack disrupting supermarket freezers across Europe between 2026-11-06 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-11
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** A new forest fire is confirmed by GDACS in South Sudan.
- **Resolution criterion:** GDACS Alerts carries an eventid for a new forest fire in South Sudan.
- **Failure condition:** GDACS Alerts does not carry an eventid for a new forest fire in South Sudan.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261105-18
- **Issued:** 2026-11-05  ·  **Deadline:** 2026-11-16
- **Domain:** political
- **Claim:** Israeli President Isaac Herzog formally tasks Gadi Eisenkot with forming the next government between 2026-11-05 and 2026-11-13.
- **Resolution criterion:** TRUE if the Office of the President of Israel, or at least two of Reuters, AP and Times of Israel, report the mandate conferred on Eisenkot between 2026-11-05 and 2026-11-13; otherwise FALSE.
- **Failure condition:** The mandate is not conferred on Eisenkot by the end of 2026-11-13, either because another lawmaker receives it or because no assignment is made in the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-01
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** The Nasdaq Composite Index closes below 24,000 on any trading day between 2026-11-09 and 2026-11-13 inclusive.
- **Resolution criterion:** The Nasdaq Composite Index closing value is strictly less than 24,000 on at least one trading day within the window 2026-11-09 to 2026-11-13.
- **Failure condition:** The Nasdaq Composite Index closing value remains at or above 24,000 on every trading day within the window 2026-11-09 to 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-02
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-16
- **Domain:** disaster
- **Claim:** The USGS reports a magnitude 6.0 or greater earthquake occurring between 2026-11-09 and 2026-11-13.
- **Resolution criterion:** The USGS reports an earthquake with a magnitude of 6.0 or greater occurring between 2026-11-09 and 2026-11-13.
- **Failure condition:** The USGS reports no earthquakes with a magnitude of 6.0 or greater occurring between 2026-11-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-04
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-16
- **Domain:** security
- **Claim:** A new bomb threat disrupts at least 10 flights in Europe between 2026-11-09 and 2026-11-13.
- **Resolution criterion:** A new bomb threat disrupts at least 10 flights in Europe between 2026-11-09 and 2026-11-13.
- **Failure condition:** No new bomb threat disrupts at least 10 flights in Europe between 2026-11-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-11
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-16
- **Domain:** economics/markets
- **Claim:** The Nasdaq Composite closes below 24,000 on at least one trading day between 2026-11-10 and 2026-11-13, referencing the 24,621.83 seal.
- **Resolution criterion:** The closing value of the Nasdaq Composite index is strictly below 24,000 on any trading day between 2026-11-10 and 2026-11-13.
- **Failure condition:** The Nasdaq Composite closes at or above 24,000 on every trading day between 2026-11-10 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260815-05
- **Issued:** 2026-08-15  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA KEV catalog adds at least one VMware vCenter Server entry, listed under vendorProject VMware or Broadcom, with a dateAdded value between 2026-08-17 and 2026-11-13.
- **Resolution criterion:** TRUE if a KEV entry naming VMware vCenter Server in its product field carries a dateAdded between 2026-08-17 and 2026-11-13 inclusive.
- **Failure condition:** No KEV entry naming VMware vCenter Server carries a dateAdded inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260817-44
- **Issued:** 2026-08-17  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** The World Health Organization declares the Democratic Republic of the Congo Ebola outbreak a Public Health Emergency of International Concern between 2026-08-17 and 2026-11-14.
- **Resolution criterion:** TRUE if the WHO Director-General publishes a PHEIC declaration naming the DRC Ebola outbreak between 2026-08-17 and 2026-11-14; FALSE otherwise.
- **Failure condition:** The WHO does not declare a PHEIC for the DRC Ebola outbreak between 2026-08-17 and 2026-11-14.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260819-23
- **Issued:** 2026-08-19  ·  **Deadline:** 2026-11-17
- **Domain:** crime_security
- **Claim:** Between 2026-08-19 and 2026-11-15, German federal prosecutors file a formal indictment against the Ukrainian national arrested in Croatia over the 2022 Nord Stream pipeline bombings.
- **Resolution criterion:** TRUE if the Generalbundesanwalt files a formal indictment against the Croatia-arrested individual, reported by two of Reuters, AP, or DPA, before 2026-11-17.
- **Failure condition:** German federal prosecutors do not file a formal indictment against the Croatia-arrested individual before the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260822-03
- **Issued:** 2026-08-22  ·  **Deadline:** 2026-11-17
- **Domain:** crime/security
- **Claim:** Jury selection in United States v. Jeffries et al. (E.D.N.Y., Central Islip, Judge Nusrat Choudhury), set for late October after the 2026-08-20 competency ruling, begins on a date between 2026-10-01 and 2026-11-13.
- **Resolution criterion:** The E.D.N.Y. docket for United States v. Jeffries et al. records a minute entry for jury selection or commencement of trial dated 2026-10-01 through 2026-11-13 inclusive.
- **Failure condition:** No docket entry shows jury selection or trial commencing from 2026-10-01 through 2026-11-13, whether by continuance, plea, dismissal, or severance.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260827-12
- **Issued:** 2026-08-27  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** The United States and Iran will hold a formal, publicly confirmed round of nuclear talks, direct or via an intermediary, following the 2026-08-26 report that Trump said he was not in a hurry for Iran to return to talks, between 2026-09-05 and 2026-11-15.
- **Resolution criterion:** The US State Department, Iranian Foreign Ministry, or Omani government confirms a formal round of US-Iran nuclear talks occurred, dated between 2026-09-05 and 2026-11-15, per at least two of Al Jazeera, Reuters, or AP.
- **Failure condition:** No formal, confirmed round of US-Iran nuclear talks is on record within the stated window by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260908-53
- **Issued:** 2026-09-08  ·  **Deadline:** 2026-11-17
- **Domain:** economic
- **Claim:** The United States and Canada announce removal or suspension of at least one tranche of the reciprocal tariffs now in force, announced between 2026-09-09 and 2026-11-13.
- **Resolution criterion:** TRUE if a US or Canadian government announcement dated between 2026-09-09 and 2026-11-13 removes or suspends any tariff tranche applied to the other country.
- **Failure condition:** No US or Canadian tariff tranche against the other country is removed or suspended by an announcement dated inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260908-57
- **Issued:** 2026-09-08  ·  **Deadline:** 2026-11-17
- **Domain:** military_conflict
- **Claim:** A ceasefire or cessation of hostilities involving Iran and the United States or Israel is publicly announced between 2026-09-09 and 2026-11-13.
- **Resolution criterion:** TRUE if a government or the United Nations announces a ceasefire, truce or cessation of hostilities covering Iranian and US or Israeli forces, dated inside the window.
- **Failure condition:** No such ceasefire, truce or cessation of hostilities is announced inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260910-20
- **Issued:** 2026-09-10  ·  **Deadline:** 2026-11-17
- **Domain:** crime_security
- **Claim:** The Crown Prosecution Service or Metropolitan Police confirm that either person arrested 2026-09-09 in London on suspicion of assisting Iran's foreign intelligence service has been formally charged, between 2026-10-15 and 2026-11-15.
- **Resolution criterion:** TRUE if the Metropolitan Police or CPS confirm a charge against either individual in the window, or two outlets among Reuters, PA Media, and BBC report it citing official confirmation.
- **Failure condition:** Neither individual is charged within the window; a bail extension or release with no further action counts as a miss.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260911-44
- **Issued:** 2026-09-11  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant maturity yield prints at or above 5.25 percent on at least one business day between 2026-09-14 and 2026-11-13. Reference: 4.94 percent on the packet date.
- **Resolution criterion:** FRED series DGS10 shows any daily value at or above 5.25 between 2026-09-14 and 2026-11-13 inclusive; otherwise MISS.
- **Failure condition:** Every DGS10 daily print inside the window is below 5.25 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260911-60
- **Issued:** 2026-09-11  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds GitLab CVE-2026-85706 to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-09-11 and 2026-11-13. Not listed in KEV catalog version 2026.09.10 at seal.
- **Resolution criterion:** True if the CISA KEV catalog JSON lists CVE-2026-85706 with a dateAdded value from 2026-09-11 through 2026-11-13; false otherwise.
- **Failure condition:** CISA does not add CVE-2026-85706 to the KEV catalog with a dateAdded between 2026-09-11 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165809ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['CVE-2026-85706'] with dateAdded in [2026-09-11..2026-11-13] across 1805 catalog rows - CVE-2026-85706

### KKR-20260911-64
- **Issued:** 2026-09-11  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** A laboratory-confirmed Bundibugyo virus disease case is diagnosed in a country other than the DRC between 2026-09-12 and 2026-11-13, excluding planned medical evacuations.
- **Resolution criterion:** True if a WHO Disease Outbreak News item or a national health ministry reports a laboratory-confirmed Bundibugyo case diagnosed outside the DRC, not a planned medical evacuation, between 2026-09-12 and 2026-11-13.
- **Failure condition:** No laboratory-confirmed Bundibugyo virus case, other than a planned medical evacuation, is diagnosed in any country outside the DRC between 2026-09-12 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260912-31
- **Issued:** 2026-09-12  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-09-13 and 2026-11-13, the United States and Iran both publicly announce a ceasefire, pause, or cessation of hostilities in the war that resumed on 2026-07-08: the US via the White House or the President, Iran via its President, Foreign Minister, or Supreme National Security Council.
- **Resolution criterion:** Statements from the White House or the President and from the Iranian President, Foreign Minister, or SNSC, each dated 2026-09-13 to 2026-11-13, announce or confirm the same ceasefire or pause in US-Iran hostilities.
- **Failure condition:** US-Iran hostilities continue through 2026-11-13 with no ceasefire or pause announced or confirmed by both governments within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260912-42
- **Issued:** 2026-09-12  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds at least one Check Point vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-09-13 and 2026-11-13.
- **Resolution criterion:** The public CISA KEV catalog JSON contains at least one entry whose vendorProject names Check Point and whose dateAdded falls between 2026-09-13 and 2026-11-13 inclusive.
- **Failure condition:** The KEV catalog contains no Check Point entry with a dateAdded value inside the window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165810ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 4 matching entries for ['Check Point'] with dateAdded in [2026-09-13..2026-11-13] across 1805 catalog rows - CVE-2026-123039, CVE-2026-76418, CVE-2026-85102, CVE-2026-93616

### KKR-20260913-41
- **Issued:** 2026-09-13  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds an entry for a vulnerability in any Tencent product with dateAdded between 2026-09-14 and 2026-11-13.
- **Resolution criterion:** The public CISA KEV JSON feed contains an entry whose vendorProject or product field names Tencent with a dateAdded value inside the window.
- **Failure condition:** The KEV feed contains no Tencent entry with a dateAdded value inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260913-49
- **Issued:** 2026-09-13  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog carries at least 20 entries with a dateAdded value between 2026-09-14 and 2026-11-13 inclusive.
- **Resolution criterion:** TRUE if a fetch of the CISA KEV catalog JSON counts 20 or more entries whose dateAdded field falls between 2026-09-14 and 2026-11-13 inclusive.
- **Failure condition:** Fewer than 20 KEV entries carry a dateAdded value inside the window.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165811ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 72 entries with dateAdded in [2026-09-14..2026-11-13] against a floor of 20 across 1805 catalog rows

### KKR-20260914-40
- **Issued:** 2026-09-14  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** The government of Iran issues an official announcement closing the Strait of Hormuz to commercial shipping, dated between 2026-09-15 and 2026-11-13 and corroborated by at least two of Reuters, AP, and AFP.
- **Resolution criterion:** At least two of Reuters, AP, or AFP report an official Iranian government announcement closing the Strait of Hormuz to commercial shipping, announcement dated between 2026-09-15 and 2026-11-13.
- **Failure condition:** Iran makes no official closure declaration dated within the window, or a claimed declaration fails two-wire corroboration by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260915-74
- **Issued:** 2026-09-15  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Between 2026-09-16 and 2026-11-13 the United Nations Security Council adopts a resolution whose text names the Strait of Hormuz.
- **Resolution criterion:** The Security Council resolutions list for 2026 (un.org/securitycouncil/content/resolutions) includes a resolution adopted between 2026-09-16 and 2026-11-13 whose preambular or operative text names the Strait of Hormuz.
- **Failure condition:** No Security Council resolution naming the Strait of Hormuz is adopted between 2026-09-16 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260916-66
- **Issued:** 2026-09-16  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CenterPoint Energy Inc. will file a disclosure with the US Securities and Exchange Commission (an 8-K, 8-K/A, or 10-Q) between 2026-09-23 and 2026-11-15 that states a specific number of individuals, customers, or records affected by the cyberattack disclosed around 2026-09-15, and that number will exceed 100000.
- **Resolution criterion:** TRUE if SEC EDGAR full-text search shows a CenterPoint Energy Inc. (NYSE: CNP) filing dated between 2026-09-23 and 2026-11-15 that discloses a specific affected-individual or affected-record count for the cyberattack first reported 2026-09-15, and the stated count exceeds 100000; FALSE otherwise, including if no quantified figure is filed by the deadline.
- **Failure condition:** By 2026-11-17, SEC EDGAR shows no CenterPoint Energy filing dated 2026-09-23 through 2026-11-15 that states an affected-individual or affected-record count above 100000 for this incident, whether because no quantified figure was filed or the filed figure was 100000 or below.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260919-23
- **Issued:** 2026-09-19  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-58138, the Orkes Conductor unauthenticated remote code execution flaw, to the Known Exploited Vulnerabilities catalog with a dateAdded between 2026-09-21 and 2026-11-13.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed lists CVE-2026-58138 with a dateAdded value between 2026-09-21 and 2026-11-13 inclusive; otherwise FALSE.
- **Failure condition:** CVE-2026-58138 is not in the KEV catalog with a dateAdded between 2026-09-21 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260920-28
- **Issued:** 2026-09-20  ·  **Deadline:** 2026-11-17
- **Domain:** economic
- **Claim:** Front-month Brent crude settles at or above 110.00 USD per barrel on at least one trading day between 2026-09-28 and 2026-11-13. Reference: 99.29 on the packet date 2026-09-20.
- **Resolution criterion:** TRUE if the ICE Brent front-month official settlement equals or exceeds 110.00 USD on any trading day from 2026-09-28 through 2026-11-13. Reference level 99.29 at seal.
- **Failure condition:** Brent front-month settlement never reaches 110.00 USD on any trading day inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260921-29
- **Issued:** 2026-09-21  ·  **Deadline:** 2026-11-17
- **Domain:** military_conflict
- **Claim:** The White House or Chinese MFA will announce a formal US-China AI hotline in a statement issued between 2026-09-28 and 2026-11-15.
- **Resolution criterion:** True if a White House readout or Chinese MFA briefing between 2026-09-28 and 2026-11-15 announces a bilateral AI crisis-communication channel.
- **Failure condition:** No White House or Chinese MFA statement in the window announces such a hotline or channel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260921-43
- **Issued:** 2026-09-21  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** A federal court grants a temporary restraining order or preliminary injunction against the White House access ban on CNN, MS NOW and Politico between 2026-09-22 and 2026-11-13.
- **Resolution criterion:** Docket entry on CourtListener or PACER in the suit filed by CNN, MS NOW and Politico grants TRO or preliminary injunction, dated 2026-09-22 through 2026-11-13.
- **Failure condition:** No TRO or preliminary injunction is granted in that case within the window, including denial, dismissal or no ruling.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260922-42
- **Issued:** 2026-09-22  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The Broadcom VMware VeloCloud Orchestrator vulnerability reported as CVSS 10.0 and actively exploited via certificate-based authentication bypass is added to the CISA Known Exploited Vulnerabilities catalog with a Date Added value between 2026-09-22 and 2026-11-13.
- **Resolution criterion:** True if the CISA KEV catalog carries an entry for a VeloCloud Orchestrator certificate-based authentication bypass or closely matching actively-exploited flaw with a Date Added value in the stated window; false if no such entry exists by the deadline.
- **Failure condition:** No CISA KEV entry for this VeloCloud Orchestrator vulnerability carries a Date Added value within the window by the deadline.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165812ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['VeloCloud Orchestrator'] with dateAdded in [2026-09-22..2026-11-13] across 1805 catalog rows - CVE-2026-114625, CVE-2026-93952

### KKR-20260923-18
- **Issued:** 2026-09-23  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-09-24 and 2026-11-13, the United States announces that its naval blockade of Iranian ports and vessels, in force since 2026-07-14, is lifted or suspended.
- **Resolution criterion:** A White House, Pentagon or CENTCOM statement dated inside the window declares the naval blockade of Iran lifted or suspended, and both Reuters and AP report that announcement.
- **Failure condition:** On 2026-11-13 the US naval blockade of Iran remains in effect, with no official lifting or suspension announced during the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260923-32
- **Issued:** 2026-09-23  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog carries at least one entry with vendorProject Google and a product value naming Chromium or Chrome, with a dateAdded value between 2026-09-24 and 2026-11-14.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains a vulnerability whose vendorProject is Google, whose product names Chromium or Chrome, and whose dateAdded falls between 2026-09-24 and 2026-11-14 inclusive.
- **Failure condition:** No KEV entry satisfying the vendor, product, and dateAdded conditions exists at the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-10
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-09-25 and 2026-11-13 the United States and Iran both confirm a new ceasefire, written agreement, or Strait of Hormuz reopening arrangement concluded between the two governments.
- **Resolution criterion:** TRUE if between 2026-09-25 and 2026-11-13 the White House or State Department and the Iranian Foreign Ministry or IRNA each confirm the same concluded US-Iran ceasefire, agreement, or Hormuz reopening arrangement; talks or progress claims alone are FALSE.
- **Failure condition:** By 2026-11-13 no ceasefire, agreement, or Hormuz reopening arrangement is confirmed by both the US government and the Iranian government, unilateral or mediator-only announcements being insufficient.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-42
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The Office of the Australian Information Commissioner (OAIC) will publicly confirm it has opened a Notifiable Data Breach or preliminary inquiry into the OpenAI agent intrusion at an Australian government Medicare-linked site, with confirmation occurring between 2026-09-24 and 2026-11-15.
- **Resolution criterion:** OAIC's published register, a Commissioner statement, or an OAIC media release naming the OpenAI/Medicare incident and confirming an open inquiry, dated between 2026-09-24 and 2026-11-15, verified by 2026-11-17.
- **Failure condition:** No OAIC register entry, Commissioner statement, or OAIC release confirming an opened inquiry into this specific incident exists by 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-47
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** A federal judge will hold the White House or Trump administration officials in contempt for violating the press-access restoration order, between 2026-09-24 and 2026-11-15.
- **Resolution criterion:** A federal district or appellate court issues a contempt finding against White House or administration officials tied to the CNN, MS NOW, and Politico access order, dated 2026-09-24 to 2026-11-15, per court docket, checked 2026-11-17.
- **Failure condition:** No federal court issues a contempt finding on this order against White House or administration officials by 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260924-48
- **Issued:** 2026-09-24  ·  **Deadline:** 2026-11-17
- **Domain:** crime/security
- **Claim:** UK police or the Crown Prosecution Service will formally charge Daniel Thomas in connection with the Channel dinghy-slashing arrest, between 2026-09-24 and 2026-11-15.
- **Resolution criterion:** A CPS charging announcement or UK police statement confirms Daniel Thomas has been charged over the dinghy-slashing incident, dated 2026-09-24 to 2026-11-15, per news report, checked 2026-11-17.
- **Failure condition:** No CPS or police statement confirms a formal charge against Daniel Thomas over this incident by 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-08
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-09-26 and 2026-11-13, the Kremlin and the Office of the President of Ukraine each publicly state that Russia and Ukraine have agreed to a mutual halt on strikes against energy infrastructure.
- **Resolution criterion:** TRUE if, between 2026-09-26 and 2026-11-13, both the Kremlin and the Ukrainian presidential office publicly confirm a bilateral agreement to stop strikes on energy infrastructure, as reported by Reuters and AP; unilateral or US-only announcements do not count.
- **Failure condition:** MISS if, by 2026-11-17, the Kremlin and the Ukrainian presidential office had not both confirmed a mutual energy-infrastructure strike moratorium agreed within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260925-09
- **Issued:** 2026-09-25  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-09-26 and 2026-11-13, the Ethiopian federal government declares a state of emergency covering all or part of the Tigray, Amhara, or Afar regions.
- **Resolution criterion:** TRUE if, between 2026-09-26 and 2026-11-13, the Ethiopian Council of Ministers or federal parliament issues a state of emergency declaration covering any part of Tigray, Amhara, or Afar, reported by Reuters and AP.
- **Failure condition:** MISS if, by 2026-11-17, no Ethiopian federal state of emergency declaration covering any part of Tigray, Amhara, or Afar was issued within the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260926-12
- **Issued:** 2026-09-26  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** A FEMA major disaster declaration (declarationType DR) for the State of Hawaii tied to Hurricane Nolo is issued with a declarationDate between 2026-09-26 and 2026-11-13.
- **Resolution criterion:** The OpenFEMA DisasterDeclarationsSummaries dataset contains a record with state HI, declarationType DR, declarationDate between 2026-09-26 and 2026-11-13 inclusive, and a declarationTitle or incident description naming Nolo; an EM-type declaration alone is false.
- **Failure condition:** No DR-type FEMA declaration for Hawaii referencing Nolo carries a declarationDate between 2026-09-26 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260926-31
- **Issued:** 2026-09-26  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds an entry whose vendorProject or product names Kiteworks, with a dateAdded value between 2026-09-28 and 2026-11-13.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains an entry with vendorProject or product containing Kiteworks and dateAdded between 2026-09-28 and 2026-11-13 inclusive.
- **Failure condition:** No Kiteworks vulnerability enters the CISA KEV catalog with a dateAdded between 2026-09-28 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260927-03
- **Issued:** 2026-09-27  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** On 2026-11-15, the 10-year Treasury yield will exceed 5.50% at the close of trading.
- **Resolution criterion:** The 10-year Treasury yield on 2026-11-15 will be greater than 5.50% as reported by FRED or the U.S. Treasury.
- **Failure condition:** The 10-year Treasury yield on 2026-11-15 is 5.50% or lower.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - treasury10y - fetched 20261127T165813ZZ - sha256 8483551820bcf238...
  - instrument: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2026
  - observed: 35 business days in window; max BC_10YEAR 5.31 on 2026-10-05; threshold > 5.50; 0 day(s) satisfying

### KKR-20260928-15
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The FBI, the US Department of Justice, or the US Treasury Department publicly attributes the September 2026 theft of roughly 387 million dollars in crypto assets from Bitget to North Korean state actors, in a publication dated between 2026-09-28 and 2026-11-13.
- **Resolution criterion:** TRUE if a publication on fbi.gov, ic3.gov, justice.gov, or home.treasury.gov dated between 2026-09-28 and 2026-11-13 names Bitget and attributes the theft to North Korean, DPRK, Lazarus, or TraderTraitor actors.
- **Failure condition:** No FBI, DOJ, or Treasury publication dated inside the window attributes the Bitget theft to North Korean actors; attributions by Bitget itself or by private analytics firms do not count.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-16
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** The United States and Iran publicly announce an agreed bilateral ceasefire, memorandum of understanding, or framework agreement, confirmed by both governments, between 2026-09-29 and 2026-11-13.
- **Resolution criterion:** TRUE if, between 2026-09-29 and 2026-11-13, the White House or State Department and the Iranian Foreign Ministry each publicly confirm a bilateral ceasefire, MoU, or framework agreement has been agreed, and Reuters and AP report both confirmations.
- **Failure condition:** No bilateral US-Iran agreement is confirmed by both governments inside the window, including if only one side announces or claims an agreement.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-12
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog carries at least one entry whose vendorProject or product field names Kiteworks, with a dateAdded value between 2026-09-29 and 2026-11-13 inclusive.
- **Resolution criterion:** TRUE if the CISA KEV JSON feed contains an entry naming Kiteworks in vendorProject or product with dateAdded from 2026-09-29 through 2026-11-13; FALSE otherwise.
- **Failure condition:** No KEV entry naming Kiteworks has a dateAdded within 2026-09-29 to 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260929-48
- **Issued:** 2026-09-29  ·  **Deadline:** 2026-11-17
- **Domain:** crime/security
- **Claim:** Between 2026-09-30 and 2026-11-13, UK police or the Crown Prosecution Service charge at least one of the five men arrested near RAF Fairford on or about 2026-09-27 with a criminal offence.
- **Resolution criterion:** Counter Terrorism Policing, a UK police force or the CPS announces a criminal charge against at least one of the five men arrested near RAF Fairford, with the charge dated 2026-09-30 through 2026-11-13.
- **Failure condition:** None of the five men arrested near RAF Fairford is charged with any criminal offence between 2026-09-30 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261001-50
- **Issued:** 2026-10-01  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds a Kiteworks vulnerability to the Known Exploited Vulnerabilities catalog with a dateAdded value between 2026-10-02 and 2026-11-13 inclusive.
- **Resolution criterion:** The CISA KEV catalog lists at least one entry with vendorProject Kiteworks and a dateAdded value between 2026-10-02 and 2026-11-13 inclusive.
- **Failure condition:** No CISA KEV catalog entry for a Kiteworks product has a dateAdded value between 2026-10-02 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165813ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['Kiteworks'] with dateAdded in [2026-10-02..2026-11-13] across 1805 catalog rows

### KKR-20261002-28
- **Issued:** 2026-10-02  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** Cumulative deaths in the DRC Ebola outbreak declared on 2026-05-15 reach 5,000 or more in an official count published between 2026-10-03 and 2026-11-13 (Reference: 4,018 deaths at packet seal).
- **Resolution criterion:** TRUE if a DRC Ministry of Health or WHO situation update published between 2026-10-03 and 2026-11-13 gives cumulative outbreak deaths of 5,000 or more. Reference: 4,018 deaths at packet seal.
- **Failure condition:** The official cumulative death count for the outbreak stays below 5,000 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261002-41
- **Issued:** 2026-10-02  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA will add at least one of the two maximum-severity Dell Container Storage Modules flaws, CVE-2026-63688 or CVE-2026-63692, to its KEV catalog with a date-added value between 2026-10-05 and 2026-11-13.
- **Resolution criterion:** The CISA KEV JSON feed lists CVE-2026-63688 or CVE-2026-63692 with a dateAdded value between 2026-10-05 and 2026-11-13 inclusive.
- **Failure condition:** Neither CVE-2026-63688 nor CVE-2026-63692 receives a CISA KEV date-added value between 2026-10-05 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261003-31
- **Issued:** 2026-10-03  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The ICE Brent front-month futures contract settles below 100.00 USD per barrel on 2026-11-13. Reference: 102.25 on the packet date.
- **Resolution criterion:** TRUE if the ICE Futures Europe Brent front-month settlement price for 2026-11-13 is below 100.00 USD per barrel; 100.00 or higher is FALSE. Reference: 102.25 on the packet date.
- **Failure condition:** The ICE Brent front-month settlement on 2026-11-13 is 100.00 USD per barrel or higher.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261004-56
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** Between 2026-10-05 and 2026-11-13, the US 10-year Treasury constant maturity yield closes at or above 5.60 percent on at least one business day. Reference: 5.28 percent on the packet date 2026-10-04.
- **Resolution criterion:** FRED series DGS10 shows a value of 5.60 or higher for at least one date between 2026-10-05 and 2026-11-13. Reference: 5.28 percent on the packet date.
- **Failure condition:** FRED series DGS10 stays below 5.60 percent on every date between 2026-10-05 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261005-39
- **Issued:** 2026-10-05  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** US forces conduct at least one strike on a target located on Iranian land territory or Iranian-held islands between 2026-10-06 and 2026-11-13.
- **Resolution criterion:** CENTCOM, the Pentagon, or the White House acknowledges, or both Reuters and AP report, a US strike on Iranian land or island territory dated between 2026-10-06 and 2026-11-13.
- **Failure condition:** No US strike on Iranian land or Iranian-held island territory occurred between 2026-10-06 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261005-40
- **Issued:** 2026-10-05  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** ICE Brent front-month futures settle at or above 120.00 USD per barrel on at least one trading day between 2026-10-06 and 2026-11-13. Reference: 101.99 USD per barrel on the packet date.
- **Resolution criterion:** ICE Brent front-month daily settlement is at or above 120.00 USD per barrel on any trading day between 2026-10-06 and 2026-11-13. Reference: 101.99 on the packet date.
- **Failure condition:** Every ICE Brent front-month settlement between 2026-10-06 and 2026-11-13 is below 120.00 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261005-41
- **Issued:** 2026-10-05  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The US 10-year Treasury constant-maturity yield is at or above 5.75 percent on at least one trading day between 2026-10-06 and 2026-11-13. Reference: 5.32 percent on the packet date.
- **Resolution criterion:** FRED series DGS10 reports a daily value at or above 5.75 for any date between 2026-10-06 and 2026-11-13. Reference: 5.32 percent on the packet date.
- **Failure condition:** Every FRED DGS10 daily value between 2026-10-06 and 2026-11-13 is below 5.75 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261005-61
- **Issued:** 2026-10-05  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** The United States and Iran agree a ceasefire or truce, publicly confirmed by both the White House and the Iranian government, between 2026-10-05 and 2026-11-13.
- **Resolution criterion:** TRUE if between 2026-10-05 and 2026-11-13 the White House and the Iranian government each publicly confirm a US-Iran ceasefire or truce, as reported by at least two of Reuters, AP and AFP; otherwise FALSE.
- **Failure condition:** No US-Iran ceasefire or truce is confirmed by both governments at any point from 2026-10-05 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261005-62
- **Issued:** 2026-10-05  ·  **Deadline:** 2026-11-17
- **Domain:** crime/security
- **Claim:** Between 2026-10-05 and 2026-11-13, Japanese prosecutors indict the US Marine arrested on Okinawa on 2026-10-04 over the killing of a 39-year-old woman in a Naha hotel.
- **Resolution criterion:** TRUE if Kyodo or NHK reports the Naha District Public Prosecutors Office indicted that Marine on murder, robbery-murder or any other charge tied to the death, with the indictment dated 2026-10-05 to 2026-11-13; otherwise FALSE.
- **Failure condition:** The Marine has not been indicted on any charge tied to the death by 2026-11-13, whether due to psychiatric evaluation detention, release pending disposition, or a decision not to prosecute.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261006-28
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-61500, the Rejetto HFS session-cookie signing flaw now being scanned for, to its Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-07 and 2026-11-13.
- **Resolution criterion:** The CISA KEV catalog lists CVE-2026-61500 with a dateAdded value between 2026-10-07 and 2026-11-13 inclusive.
- **Failure condition:** CVE-2026-61500 is not in the CISA KEV catalog with a dateAdded value between 2026-10-07 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165815ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-61500'] with dateAdded in [2026-10-07..2026-11-13] across 1805 catalog rows

### KKR-20261006-29
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds CVE-2026-21589, the critical unauthenticated file-read flaw in Atlassian Data Center products, to its Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-07 and 2026-11-13.
- **Resolution criterion:** The CISA KEV catalog lists CVE-2026-21589 with a dateAdded value between 2026-10-07 and 2026-11-13 inclusive.
- **Failure condition:** CVE-2026-21589 is not in the CISA KEV catalog with a dateAdded value between 2026-10-07 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165816ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['CVE-2026-21589'] with dateAdded in [2026-10-07..2026-11-13] across 1805 catalog rows - CVE-2026-21589

### KKR-20261006-33
- **Issued:** 2026-10-06  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** US forces conduct air or missile strikes on targets on Iranian soil between 2026-10-08 and 2026-11-13.
- **Resolution criterion:** US Central Command or the Pentagon confirms US air or missile strikes on targets on Iranian soil conducted between 2026-10-08 and 2026-11-13, as reported by Reuters or the Associated Press.
- **Failure condition:** No US air or missile strike hits a target on Iranian soil between 2026-10-08 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-54
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Between 2026-10-12 and 2026-11-13, the governments of the United States and Iran will both publicly announce a ceasefire or a signed agreement with each other.
- **Resolution criterion:** Between 2026-10-12 and 2026-11-13, official statements from both the US government and the Iranian government, reported by at least two of Reuters, AP and BBC, confirm a ceasefire or signed agreement between them.
- **Failure condition:** As of the deadline, the US and Iranian governments had not both announced a ceasefire or signed agreement with each other between 2026-10-12 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-60
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA will add at least one SonicWall SMA1000 vulnerability to the Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-12 and 2026-11-13.
- **Resolution criterion:** The CISA KEV catalog JSON carries at least one entry with vendorProject SonicWall, product or vulnerabilityName naming SMA1000, and dateAdded between 2026-10-12 and 2026-11-13 inclusive.
- **Failure condition:** As of the deadline, CISA had added no SonicWall SMA1000 vulnerability to the KEV catalog with a dateAdded value between 2026-10-12 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165818ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['SonicWall', 'SMA1000'] with dateAdded in [2026-10-12..2026-11-13] across 1805 catalog rows - CVE-2026-19868

### KKR-20261009-28
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds the Citrix NetScaler ADC and Gateway vulnerability CVE-2026-107406 to its Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-09 and 2026-11-13.
- **Resolution criterion:** True if the CISA KEV catalog JSON lists CVE-2026-107406 with a dateAdded value between 2026-10-09 and 2026-11-13 inclusive; otherwise false.
- **Failure condition:** CVE-2026-107406 is not added to the CISA KEV catalog between 2026-10-09 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165819ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['CVE-2026-107406'] with dateAdded in [2026-10-09..2026-11-13] across 1805 catalog rows

### KKR-20261011-29
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds at least one Apple vulnerability to the Known Exploited Vulnerabilities catalog with a date-added value between 2026-10-12 and 2026-11-13.
- **Resolution criterion:** True if the CISA KEV catalog lists at least one entry with vendorProject Apple and a dateAdded value between 2026-10-12 and 2026-11-13.
- **Failure condition:** CISA adds no Apple vulnerability to the KEV catalog on any date from 2026-10-12 through 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165820ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Apple'] with dateAdded in [2026-10-12..2026-11-13] across 1805 catalog rows - CVE-2024-27834

### KKR-20261011-43
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The US 10-year Treasury yield published by FRED as series DGS10 exceeds 5.50 percent on at least one date between 2026-10-13 and 2026-11-13. Reference: 5.24 percent at the prior-session close in the packet dated 2026-10-11.
- **Resolution criterion:** FRED series DGS10 shows a value above 5.50 for at least one observation date from 2026-10-13 through 2026-11-13 inclusive. Reference: 5.24 percent at prior-session close in the packet dated 2026-10-11.
- **Failure condition:** FRED series DGS10 is at or below 5.50 percent on every observation date from 2026-10-13 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-68
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-17
- **Domain:** crime/security
- **Claim:** Polish prosecutors charge at least one person over the alleged plot against Prime Minister Donald Tusk and the defence minister between 2026-10-12 and 2026-11-13.
- **Resolution criterion:** TRUE if Polish prosecutors announce charges against at least one person over the alleged plot against Tusk or the defence minister between 2026-10-12 and 2026-11-13, as reported by PAP or Reuters.
- **Failure condition:** No person is charged by Polish prosecutors over the alleged plot against Tusk or the defence minister between 2026-10-12 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-68
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds a SonicWall SMA 1000 series vulnerability to the Known Exploited Vulnerabilities catalog between 2026-10-13 and 2026-11-13.
- **Resolution criterion:** YES if the CISA KEV catalog carries an entry with vendorProject SonicWall, a product field naming SMA 1000 or SMA1000, and a dateAdded value between 2026-10-13 and 2026-11-13.
- **Failure condition:** No SonicWall SMA 1000 series vulnerability was added to the KEV catalog with a dateAdded value between 2026-10-13 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165821ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['SonicWall', 'SMA1000'] with dateAdded in [2026-10-13..2026-11-13] across 1805 catalog rows - CVE-2026-19868

### KKR-20261013-26
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** At least one merchant vessel is damaged or sunk by a drone, missile or naval mine strike in the Black Sea or at one of its ports between 2026-10-14 and 2026-11-13.
- **Resolution criterion:** TRUE if at least two of Reuters, AP, BBC and AFP report a merchant vessel damaged or sunk by drone, missile or mine in the Black Sea or its ports between 2026-10-14 and 2026-11-13; otherwise FALSE.
- **Failure condition:** No merchant vessel is damaged or sunk by a drone, missile or mine strike in the Black Sea or its ports between 2026-10-14 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-27
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant maturity yield (FRED series DGS10) for 2026-11-13 is below 5.00 percent. Reference: 5.21 percent on the packet date 2026-10-13.
- **Resolution criterion:** TRUE if the FRED DGS10 observation for 2026-11-13 is below 5.00 percent; FALSE if it is 5.00 percent or higher. Reference: 5.21 percent on the packet date.
- **Failure condition:** The 10-year Treasury constant maturity yield for 2026-11-13 is at or above 5.00 percent.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-29
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The Nasdaq Composite records at least one daily close below 26,000.00 between 2026-10-14 and 2026-11-13. Reference: 27,190.34 on the packet date 2026-10-13.
- **Resolution criterion:** TRUE if FRED series NASDAQCOM shows a daily close below 26,000.00 on any trading day between 2026-10-14 and 2026-11-13; otherwise FALSE. Reference: 27,190.34 on the packet date.
- **Failure condition:** Every Nasdaq Composite daily close between 2026-10-14 and 2026-11-13 is at or above 26,000.00.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-31
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Kimberly Guilfoyle resigns or is removed as US ambassador to Greece, with the departure confirmed by her, the White House or the State Department between 2026-10-13 and 2026-11-13.
- **Resolution criterion:** TRUE if at least two of AP, Reuters, CNBC, the Guardian and BBC report confirmation by Guilfoyle, the White House or the State Department, made between 2026-10-13 and 2026-11-13, that she resigned or was removed as ambassador; otherwise FALSE.
- **Failure condition:** Kimberly Guilfoyle neither resigns nor is removed as US ambassador to Greece between 2026-10-13 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-34
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** The USGS catalog records at least one earthquake of magnitude 6.0 or greater within 200 km of the epicenter of the M 7.7 Panama earthquake (USGS event us6000u18k), with origin time between 2026-10-14 and 2026-11-13 UTC.
- **Resolution criterion:** TRUE if a USGS ComCat query returns at least one event of magnitude 6.0 or greater within 200 km of the us6000u18k epicenter with origin time between 2026-10-14 and 2026-11-13 UTC; otherwise FALSE.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurs within 200 km of the M 7.7 Panama epicenter between 2026-10-14 and 2026-11-13 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165822ZZ - sha256 e54dc2325ac80845...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-14&endtime=2026-11-14&latitude=7.6069&longitude=-80.7566&maxradiuskm=200&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261013-51
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Bulgaria expels at least one Russian diplomat or declares one persona non grata between 2026-10-14 and 2026-11-13.
- **Resolution criterion:** The Bulgarian Foreign Ministry, or at least two of Reuters, AP and BBC, confirm Bulgaria declared a Russian diplomat persona non grata or ordered one to leave, between 2026-10-14 and 2026-11-13.
- **Failure condition:** Bulgaria neither declares a Russian diplomat persona non grata nor orders one to leave between 2026-10-14 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-52
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** military/conflict
- **Claim:** Russia and Ukraine both publicly confirm a mutual ceasefire along the entire front line that takes effect between 2026-10-14 and 2026-11-13.
- **Resolution criterion:** The Russian and Ukrainian governments both publicly confirm a mutual ceasefire along the entire front line taking effect between 2026-10-14 and 2026-11-13, as reported by at least two of Reuters, AP and BBC.
- **Failure condition:** No mutual Russia-Ukraine ceasefire along the entire front line takes effect between 2026-10-14 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-67
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Kimberly Guilfoyle resigns, is recalled, or is removed as US Ambassador to Greece between 2026-10-13 and 2026-11-13.
- **Resolution criterion:** The White House, State Department, or Guilfoyle announces or confirms her resignation, recall, or removal as US Ambassador to Greece between 2026-10-13 and 2026-11-13, per AP or Reuters.
- **Failure condition:** Guilfoyle had not resigned and had not been recalled or removed as US Ambassador to Greece at any point between 2026-10-13 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-71
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** At least one earthquake of magnitude 6.0 or greater strikes within 250 km of the epicenter of the M7.7 Panama earthquake (USGS event us6000u18k) between 2026-10-14 and 2026-11-13 UTC.
- **Resolution criterion:** The USGS ComCat catalog lists at least one event of magnitude 6.0 or greater within 250 km of the us6000u18k epicenter with origin time between 2026-10-14 and 2026-11-13 UTC.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurred within 250 km of the us6000u18k epicenter between 2026-10-14 and 2026-11-13 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165823ZZ - sha256 76e1ff16bab4cd99...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-14&endtime=2026-11-14&latitude=7.6069&longitude=-80.7566&maxradiuskm=250&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261014-25
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The FRED daily WTI spot series DCOILWTICO prints at or above 100.00 dollars per barrel on at least one business day between 2026-10-15 and 2026-11-13. Reference: 94.99 on the packet date.
- **Resolution criterion:** FRED series DCOILWTICO shows a value of 100.00 or higher for at least one business day dated between 2026-10-15 and 2026-11-13. Reference level: 94.99 on 2026-10-14.
- **Failure condition:** Every DCOILWTICO value dated between 2026-10-15 and 2026-11-13 is below 100.00.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-41
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The US 10-year Treasury constant maturity yield is at or above 5.50 percent on at least one business day between 2026-10-15 and 2026-11-13. Reference: 5.26 percent on the packet date 2026-10-14.
- **Resolution criterion:** FRED series DGS10 shows a daily value of 5.50 or higher for at least one date between 2026-10-15 and 2026-11-13 inclusive. Reference: 5.26 percent on 2026-10-14.
- **Failure condition:** The 10-year Treasury constant maturity yield stays below 5.50 percent on every business day from 2026-10-15 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-42
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The ICE front-month Brent futures daily settlement price is at or above 115.00 USD per barrel on at least one trading day between 2026-10-15 and 2026-11-13. Reference: 105.75 USD on the packet date 2026-10-14.
- **Resolution criterion:** ICE Futures Europe front-month Brent settlement at or above 115.00 USD per barrel on at least one trading day between 2026-10-15 and 2026-11-13, per ICE data or Reuters. Reference: 105.75 on 2026-10-14.
- **Failure condition:** ICE front-month Brent settles below 115.00 USD per barrel on every trading day from 2026-10-15 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-47
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** USGS lists at least one earthquake of magnitude 6.0 or greater within 300 km of the epicenter of the M7.7 Panama earthquake (event us6000u18k), with origin time between 2026-10-15 and 2026-11-13 UTC.
- **Resolution criterion:** A USGS ComCat search returns an event other than us6000u18k, magnitude 6.0 or greater, within 300 km of its epicenter, with origin time between 2026-10-15T00:00Z and 2026-11-13T23:59Z.
- **Failure condition:** No earthquake of magnitude 6.0 or greater other than us6000u18k occurs within 300 km of its epicenter between 2026-10-15 and 2026-11-13 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165823ZZ - sha256 8e5dfd0727c88a8d...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-15&endtime=2026-11-14&latitude=7.6069&longitude=-80.7566&maxradiuskm=300&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261016-31
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** The Republican nominee wins the Texas United States Senate general election held on 2026-11-03, as called by the Associated Press.
- **Resolution criterion:** The Associated Press race call for the 2026-11-03 Texas US Senate general election names the Republican nominee as winner. A race uncalled by AP as of the deadline resolves false.
- **Failure condition:** The AP call names a candidate other than the Republican nominee as winner, or AP has made no call, as of 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-44
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** CISA adds the Collabora Online flaw reported as exploited to backdoor Nextcloud servers to its Known Exploited Vulnerabilities catalog, with a Collabora or Nextcloud entry carrying a dateAdded value between 2026-10-16 and 2026-11-13.
- **Resolution criterion:** The CISA KEV catalog carries at least one entry whose vendorProject or product field names Collabora or Nextcloud, with a dateAdded value from 2026-10-16 through 2026-11-13 inclusive, as retrieved on or after the deadline.
- **Failure condition:** No Collabora or Nextcloud vulnerability receives a KEV dateAdded value between 2026-10-16 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165824ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 1 matching entry for ['Collabora', 'Nextcloud'] with dateAdded in [2026-10-16..2026-11-13] across 1805 catalog rows - CVE-2026-110447

### KKR-20261016-45
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-17
- **Domain:** economics/markets
- **Claim:** The Nasdaq Composite records a daily close at or below 25,000.00 on at least one trading day between 2026-10-19 and 2026-11-13. Reference: 26,438.29 in the packet Market Snapshot dated 2026-10-16.
- **Resolution criterion:** Official Nasdaq daily closes (FRED series NASDAQCOM) show at least one close at or below 25,000.00 on a trading day from 2026-10-19 through 2026-11-13. Reference: 26,438.29 on the packet date 2026-10-16.
- **Failure condition:** The Nasdaq Composite closes above 25,000.00 on every trading day from 2026-10-19 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-33
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** The USGS ComCat catalog records at least one earthquake of magnitude 6.0 or greater with epicenter within 150 km of the M6.9 Ozernovskiy, Russia event (USGS id us6000u2mq) and origin time between 2026-10-18 and 2026-11-14.
- **Resolution criterion:** USGS ComCat contains an event of magnitude 6.0 or greater whose origin time is between 2026-10-18 00:00 UTC and 2026-11-14 23:59 UTC and whose epicenter lies within 150 km of USGS event us6000u2mq.
- **Failure condition:** No ComCat event of magnitude 6.0 or greater within 150 km of us6000u2mq has an origin time between 2026-10-18 and 2026-11-14.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165825ZZ - sha256 05ef18254aa12c90...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-18&endtime=2026-11-15&latitude=52.0153&longitude=157.133&maxradiuskm=150&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261017-34
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Between 2026-10-17 and 2026-11-13 the White House names a successor to Katie Zacharia as White House press secretary on a permanent basis, not as acting or interim press secretary.
- **Resolution criterion:** A White House announcement, or reporting by two of AP, Reuters, New York Times, Washington Post, dated 2026-10-17 to 2026-11-13, identifies a named person appointed White House press secretary without an acting or interim designation.
- **Failure condition:** As of 2026-11-13 no successor to Katie Zacharia has been appointed press secretary on a non-acting, non-interim basis.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-57
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** Between 2026-10-19 and 2026-11-13, OFAC announces new Russia-related Designations on its Recent Actions page.
- **Resolution criterion:** The OFAC Recent Actions page lists an entry dated between 2026-10-19 and 2026-11-13 inclusive whose title contains Russia-related Designations, excluding entries that only update or remove designations.
- **Failure condition:** OFAC announced no new Russia-related designations between 2026-10-19 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-112
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA KEV catalog adds CVE-2026-109618 or CVE-2026-109619, the PHP2Shell flaws in PHP core, with a date-added value between 2026-10-23 and 2026-11-13.
- **Resolution criterion:** The CISA KEV catalog JSON lists CVE-2026-109618 or CVE-2026-109619 with a dateAdded value between 2026-10-23 and 2026-11-13 inclusive, as read on the deadline.
- **Failure condition:** At the deadline, neither CVE-2026-109618 nor CVE-2026-109619 is in the CISA KEV catalog with a dateAdded between 2026-10-23 and 2026-11-13.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165825ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 2 matching entries for ['CVE-2026-109618', 'CVE-2026-109619'] with dateAdded in [2026-10-23..2026-11-13] across 1805 catalog rows - CVE-2026-109618, CVE-2026-109619

### KKR-20261025-05
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in the Bonin Islands region between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with magnitude >= 6.0 in the Bonin Islands region with a date-added value between 2026-11-01 and 2026-11-14.
- **Failure condition:** No magnitude 6.0+ earthquake is recorded in the Bonin Islands region by the USGS between 2026-11-01 and 2026-11-14.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-09
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-17
- **Domain:** military
- **Claim:** Saudi Arabia intercepts a missile or drone from the Houthis between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** Saudi Arabia intercepts a missile or drone from the Houthis with corroboration from two independent sources between 2026-11-01 and 2026-11-14.
- **Failure condition:** Saudi Arabia does not intercept a missile or drone from the Houthis between 2026-11-01 and 2026-11-14.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-10
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-17
- **Domain:** disaster
- **Claim:** The USGS records a magnitude 5.0 or greater earthquake in China between 2026-11-01 and 2026-11-14.
- **Resolution criterion:** The USGS Significant Quakes catalog records an event with magnitude >= 5.0 in China with a date-added value between 2026-11-01 and 2026-11-14.
- **Failure condition:** No magnitude 5.0+ earthquake is recorded in China by the USGS between 2026-11-01 and 2026-11-14.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-13
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-17
- **Domain:** cyber
- **Claim:** The CISA Known Exploited Vulnerabilities catalog adds at least one Cisco ASA, FTD, or Secure Firewall vulnerability with a dateAdded between 2026-10-29 and 2026-11-13.
- **Resolution criterion:** The CISA KEV JSON feed contains an entry with vendorProject Cisco and a product field containing ASA, Adaptive Security Appliance, FTD, Firepower Threat Defense, or Secure Firewall, with dateAdded from 2026-10-29 through 2026-11-13.
- **Failure condition:** No KEV entry for a Cisco ASA, FTD, or Secure Firewall product carries a dateAdded between 2026-10-29 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261103-01
- **Issued:** 2026-11-03  ·  **Deadline:** 2026-11-17
- **Domain:** political
- **Claim:** The US Senate holds a confirmed majority of 51 seats or more after the 2026 midterm elections.
- **Resolution criterion:** The official Senate composition after the 2026 midterms shows the Republican party holding 51 or more seats.
- **Failure condition:** The Republican party holds 50 or fewer seats in the Senate after the 2026 midterms.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260811-34
- **Issued:** 2026-08-11  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** Hungarian President Baka, elected as an Orban critic per items 122, 124, and 125, will decline to sign or will refer to the Constitutional Court a government-backed bill, between 2026-08-18 and 2026-11-16.
- **Resolution criterion:** TRUE if Reuters, AP, or DW reports Baka refusing signature or referring a Fidesz-backed bill to the Constitutional Court between 2026-08-18 and 2026-11-16; else FALSE.
- **Failure condition:** Baka signs every government-backed bill presented to him during the window without referral or refusal.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260910-48
- **Issued:** 2026-09-10  ·  **Deadline:** 2026-11-18
- **Domain:** economics/markets
- **Claim:** The spot price of West Texas Intermediate crude reaches 110.00 USD per barrel or higher on at least one day between 2026-09-11 and 2026-11-13. Reference: 100.05 USD on the packet date.
- **Resolution criterion:** FRED series DCOILWTICO records a daily value at or above 110.00 for any date from 2026-09-11 through 2026-11-13 inclusive, read on the deadline date. Reference: 100.05 on 2026-09-10.
- **Failure condition:** No daily WTI spot value at or above 110.00 USD occurs on any date inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260910-52
- **Issued:** 2026-09-10  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** The United Nations Security Council holds a recorded vote on a draft resolution concerning Iran, its nuclear program, or the current conflict between 2026-09-11 and 2026-11-15.
- **Resolution criterion:** Official UN Security Council meeting records show a recorded vote on such a draft, with the meeting dated inside the window; adoption is not required, and a vetoed or failed vote counts.
- **Failure condition:** The Security Council takes no recorded vote on any Iran draft resolution inside the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260914-13
- **Issued:** 2026-09-14  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** The EPA publishes a proposed or final rule in the Federal Register repealing or replacing the current federal carbon dioxide emission standards for power plants, between 2026-09-21 and 2026-11-16, following the reporting on 14 September 2026 that the agency is poised to act.
- **Resolution criterion:** TRUE if a Federal Register document from the EPA proposing or finalizing repeal or replacement of the power-plant CO2 emission standards is published at any point between 2026-09-21 and 2026-11-16. FALSE otherwise.
- **Failure condition:** No EPA rule proposing or finalizing repeal or replacement of the power-plant carbon standards is published in the Federal Register between 2026-09-21 and 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260914-14
- **Issued:** 2026-09-14  ·  **Deadline:** 2026-11-18
- **Domain:** crime_security
- **Claim:** The Criminal Cases Review Commission announces a decision on whether to refer Lucy Letby's convictions to the Court of Appeal, between 2026-09-21 and 2026-11-16.
- **Resolution criterion:** TRUE if the CCRC or at least two of BBC, Guardian, or Reuters report that the CCRC has announced a decision, either referral or non-referral, on the Letby case between 2026-09-21 and 2026-11-16. FALSE otherwise.
- **Failure condition:** No CCRC decision on the Letby case referral is announced or reported between 2026-09-21 and 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260914-27
- **Issued:** 2026-09-14  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Between 2026-09-15 and 2026-11-13 Houthi (Ansar Allah) forces take control of Marib city, capital of Marib governorate in Yemen, as reported by at least two of Reuters, AP, AFP, and Al Jazeera.
- **Resolution criterion:** True if at least two of Reuters, AP, AFP, or Al Jazeera report, citing the event as occurring between 2026-09-15 and 2026-11-13, that Houthi forces control the center of Marib city. Otherwise false.
- **Failure condition:** Yemeni government-aligned forces still hold the center of Marib city at the end of 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260916-17
- **Issued:** 2026-09-16  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** GDACS lists at least one wildfire event in Indonesia at Orange or Red alert level with an event start or update date between 2026-09-17 and 2026-11-15.
- **Resolution criterion:** The public GDACS feed shows a WF event for Indonesia at Orange or Red alert with a start or update date 2026-09-17 through 2026-11-15.
- **Failure condition:** Every GDACS Indonesia wildfire entry dated 2026-09-17 through 2026-11-15 remains at Green alert, or no such entry exists.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260923-34
- **Issued:** 2026-09-23  ·  **Deadline:** 2026-11-18
- **Domain:** military_conflict
- **Claim:** A reciprocal Russia-Ukraine halt on strikes against energy infrastructure takes effect between 2026-09-24 and 2026-11-15, with both governments confirming it.
- **Resolution criterion:** TRUE if the Kremlin or Russian MFA and the Ukrainian Presidential Office each publicly confirm a reciprocal energy-strike moratorium in force with a start date between 2026-09-24 and 2026-11-15, carried by at least two of Reuters, AP, and AFP.
- **Failure condition:** At the deadline no reciprocal energy-strike moratorium has entered into force with both governments confirming it.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260927-30
- **Issued:** 2026-09-27  ·  **Deadline:** 2026-11-18
- **Domain:** economics/markets
- **Claim:** The Brent spot price is below 90.00 USD per barrel on 2026-11-13. Reference: Brent 97.44 on the packet date.
- **Resolution criterion:** TRUE if FRED series DCOILBRENTEU (EIA Europe Brent spot FOB) prints a value below 90.00 for 2026-11-13; FALSE if 90.00 or above.
- **Failure condition:** DCOILBRENTEU for 2026-11-13 is at or above 90.00 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-29
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** US and Iranian officials hold direct talks, confirmed by both governments, between 2026-09-29 and 2026-11-15.
- **Resolution criterion:** Reuters or AP reports that a direct US-Iran meeting occurred between 2026-09-29 and 2026-11-15, and both the US government and the Iranian government publicly acknowledge that meeting.
- **Failure condition:** No direct US-Iran meeting within the window is acknowledged by both governments.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261004-23
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Houthi forces take control of the centre of Taiz city in Yemen from government forces between 2026-10-05 and 2026-11-15.
- **Resolution criterion:** TRUE if at least two of Reuters, AP and AFP report that Houthi forces took control of Taiz city centre from Yemeni government forces at any time between 2026-10-05 and 2026-11-15.
- **Failure condition:** Yemeni government forces hold Taiz city centre throughout the period from 2026-10-05 to 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261008-74
- **Issued:** 2026-10-08  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** A single Russian missile, drone, or glide-bomb attack on one locality in Ukraine kills 20 or more people between 2026-10-09 and 2026-11-15.
- **Resolution criterion:** True if Reuters and AP each report that one Russian attack on a single Ukrainian locality, occurring between 2026-10-09 and 2026-11-15, killed at least 20 people, using tolls reported by the deadline.
- **Failure condition:** No single Russian attack on one Ukrainian locality between 2026-10-09 and 2026-11-15 killed 20 or more people.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261011-28
- **Issued:** 2026-10-11  ·  **Deadline:** 2026-11-18
- **Domain:** economics/markets
- **Claim:** The 10-year US Treasury constant maturity yield (FRED series DGS10) is at or above 5.50 percent on at least one business day between 2026-10-13 and 2026-11-13. Reference: 5.24 percent on the packet date.
- **Resolution criterion:** True if FRED series DGS10 shows a value of 5.50 or higher for any date between 2026-10-13 and 2026-11-13. Reference: 5.24 percent on the packet date.
- **Failure condition:** The DGS10 yield stays below 5.50 percent on every business day from 2026-10-13 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-51
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-18
- **Domain:** economics/markets
- **Claim:** ICE front-month Brent crude settles at or above 120.00 USD per barrel on at least one trading day between 2026-10-13 and 2026-11-13. Reference: 106.95 USD per barrel on the packet date 2026-10-12.
- **Resolution criterion:** True if any ICE front-month Brent futures daily settlement from 2026-10-13 through 2026-11-13 is 120.00 USD per barrel or higher, per ICE settlement data. Reference: 106.95 USD per barrel on the packet date 2026-10-12.
- **Failure condition:** Every ICE front-month Brent settlement from 2026-10-13 through 2026-11-13 is below 120.00 USD per barrel.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-52
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-18
- **Domain:** economics/markets
- **Claim:** The US 10-year Treasury yield closes at or above 5.50 percent on at least one business day between 2026-10-13 and 2026-11-13. Reference: 5.24 percent on the packet date 2026-10-12.
- **Resolution criterion:** True if FRED series DGS10 shows a value of 5.50 or higher for any date from 2026-10-13 through 2026-11-13. Reference: 5.24 percent on the packet date 2026-10-12.
- **Failure condition:** The 10-year Treasury constant-maturity yield stays below 5.50 percent on every business day from 2026-10-13 through 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-39
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Saudi Arabia and the Houthis, directly or via Oman or the UN envoy, announce a ceasefire, truce or de-escalation agreement covering cross-border attacks between 2026-10-15 and 2026-11-13.
- **Resolution criterion:** Reuters and AP both report an announced ceasefire, truce or de-escalation agreement between Saudi Arabia and the Houthis, with the announcement dated between 2026-10-15 and 2026-11-13; unilateral pledges do not count.
- **Failure condition:** No ceasefire, truce or de-escalation agreement between Saudi Arabia and the Houthis is announced between 2026-10-15 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-46
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-18
- **Domain:** crime/security
- **Claim:** A federal indictment or prosecutor information charging the Saudi national arrested on 2026-10-13 over a recording device planted at OpenAI offices is filed between 2026-10-15 and 2026-11-13.
- **Resolution criterion:** The federal court docket in the OpenAI recording-device case, via CourtListener or PACER, shows an indictment or information filed between 2026-10-15 and 2026-11-13 inclusive; a criminal complaint alone does not count.
- **Failure condition:** No indictment or information against the arrested Saudi national is filed in federal court between 2026-10-15 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-62
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** An earthquake of magnitude 6.0 or greater occurs within 200 km of the epicenter of the M7.7 Panama mainshock, USGS event us6000u18k, between 2026-10-15 and 2026-11-14.
- **Resolution criterion:** USGS ComCat lists an event with preferred magnitude 6.0 or greater, epicenter within 200 km of the us6000u18k epicenter, and origin time between 2026-10-15 and 2026-11-14 UTC.
- **Failure condition:** No earthquake of preferred magnitude 6.0 or greater occurs within 200 km of the us6000u18k epicenter between 2026-10-15 and 2026-11-14 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165826ZZ - sha256 e3b0c44298fc1c14...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid=preferred
  - observed: event id preferred could not be resolved to an epicentre: <HTTPError 404: 'Not Found'>

### KKR-20261015-30
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** US Central Command or the US Department of Defense publicly confirms a US military strike on a target located inside the territory of Iran that occurred between 2026-10-16 and 2026-11-15.
- **Resolution criterion:** True if a CENTCOM or Department of Defense statement, press release, or official social media post confirms a US strike on Iranian territory dated between 2026-10-16 and 2026-11-15. Targets at sea do not count.
- **Failure condition:** No US strike on Iranian territory occurs between 2026-10-16 and 2026-11-15, or none is confirmed by CENTCOM or the Department of Defense by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-34
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** The USGS earthquake catalog records at least one earthquake of magnitude 6.0 or greater with an epicenter within 200 km of the epicenter of USGS event us6000u18k (the M7.7 Pitaloza Arriba, Panama event) and an origin time between 2026-10-16 and 2026-11-15 UTC.
- **Resolution criterion:** True if the USGS ComCat search returns at least one event, magnitude 6.0 or higher, origin time 2026-10-16 00:00 UTC to 2026-11-15 23:59 UTC, within 200 km of the us6000u18k epicenter.
- **Failure condition:** No USGS-cataloged earthquake of magnitude 6.0 or greater occurs within 200 km of the us6000u18k epicenter between 2026-10-16 and 2026-11-15 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165826ZZ - sha256 0bdba0f0897dd8b6...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-16&endtime=2026-11-16&latitude=7.6069&longitude=-80.7566&maxradiuskm=200&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261015-62
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Between 2026-10-16 and 2026-11-15, a drone or missile hits at least one tanker vessel in the Black Sea or Sea of Azov, other than vessels already struck on or before 2026-10-15.
- **Resolution criterion:** TRUE if Reuters or AP reports a new drone or missile hit on a named tanker in the Black Sea or Sea of Azov, at sea or in port, occurring between 2026-10-16 and 2026-11-15 inclusive.
- **Failure condition:** No tanker other than those struck on or before 2026-10-15 is hit by a drone or missile in the Black Sea or Sea of Azov between 2026-10-16 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261015-70
- **Issued:** 2026-10-15  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** Between 2026-10-16 and 2026-11-15, at least one earthquake of magnitude 6.0 or greater occurs within 200 km of the epicenter of the M7.7 Pitaloza Arriba, Panama mainshock, USGS event us6000u18k.
- **Resolution criterion:** TRUE if a USGS ComCat search for magnitude 6.0 or greater within 200 km of the us6000u18k epicenter returns at least one event with a UTC origin date between 2026-10-16 and 2026-11-15 inclusive.
- **Failure condition:** No earthquake of magnitude 6.0 or greater occurs within 200 km of the us6000u18k epicenter between 2026-10-16 and 2026-11-15 UTC.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165826ZZ - sha256 0bdba0f0897dd8b6...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-16&endtime=2026-11-16&latitude=7.6069&longitude=-80.7566&maxradiuskm=200&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261016-28
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Between 2026-10-19 and 2026-11-15 at least one Houthi missile or drone attack on Saudi Arabian territory is both claimed by the Houthi military spokesman and confirmed as an interception or impact by Saudi authorities or by Reuters, AP, or AFP.
- **Resolution criterion:** A Houthi claim and an independent confirmation (Saudi Press Agency, Saudi Defense Ministry, Reuters, AP, or AFP) both describe a missile or drone attack on Saudi territory dated 2026-10-19 to 2026-11-15.
- **Failure condition:** No missile or drone attack on Saudi territory dated 2026-10-19 to 2026-11-15 is both claimed by the Houthis and confirmed by Saudi authorities or a named wire service.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-34
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** At least one wildfire igniting between 2026-10-17 and 2026-11-15 in Los Angeles, Ventura, Orange, Riverside, San Bernardino, San Diego, or Santa Barbara County reaches 10,000 acres or more per CAL FIRE incident data.
- **Resolution criterion:** The CAL FIRE incidents register lists a fire in one of the seven named counties with a start date from 2026-10-17 through 2026-11-15 and acreage of at least 10,000 as of the deadline.
- **Failure condition:** No CAL FIRE incident in the seven named counties with a start date between 2026-10-17 and 2026-11-15 shows 10,000 acres or more by 2026-11-18.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261016-67
- **Issued:** 2026-10-16  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** At least one earthquake of magnitude 7.0 or greater occurs anywhere in the world between 2026-10-19 and 2026-11-15 UTC.
- **Resolution criterion:** Resolves true if the USGS ComCat catalog, queried at the deadline, lists at least one event of magnitude 7.0 or greater with origin time between 2026-10-19 and 2026-11-15 UTC.
- **Failure condition:** No earthquake of magnitude 7.0 or greater occurs anywhere in the world between 2026-10-19 and 2026-11-15 UTC.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-10
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** France enacts a law or decree restricting protests between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** A French law or decree restricting protests is published in the Journal Officiel during the event window.
- **Failure condition:** No new law or decree restricting protests is published in the Journal Officiel during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-11
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** The UAE formally re-enters the Yemen conflict with military forces between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** UAE military forces are confirmed present in Yemen by at least two independent hostile sources during the event window.
- **Failure condition:** UAE military forces are not confirmed present in Yemen by two independent hostile sources during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-71
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Russia launches at least 700 drones and missiles combined at Ukraine in a single overnight attack between 2026-10-19 and 2026-11-15.
- **Resolution criterion:** TRUE if a Ukrainian Air Force daily summary, as carried by Reuters, AP, or Kyiv Independent, counts at least 700 drones and missiles launched in one overnight attack dated between 2026-10-19 and 2026-11-15; FALSE otherwise.
- **Failure condition:** No single overnight Russian attack on Ukraine between 2026-10-19 and 2026-11-15 involves 700 or more drones and missiles combined.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-22
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-18
- **Domain:** military
- **Claim:** A Houthi missile or drone strike hits a location in Saudi Arabia between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** Two distinct hostile sides confirm a Houthi missile or drone strike hits a location in Saudi Arabia between 2026-11-01 and 2026-11-15.
- **Failure condition:** No Houthi missile or drone strike hits a location in Saudi Arabia between 2026-11-01 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-23
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** The US bans a major Chinese AI product (e.g., DeepSeek) across federal civilian agencies between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** The US government confirms the ban of a major Chinese AI product across federal civilian agencies between 2026-11-01 and 2026-11-15.
- **Failure condition:** The US government does not confirm the ban of a major Chinese AI product across federal civilian agencies between 2026-11-01 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-24
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-18
- **Domain:** cyber
- **Claim:** A cyberattack disrupts services for a major European bank between 2026-11-01 and 2026-11-15.
- **Resolution criterion:** Two distinct hostile sides confirm a cyberattack disrupts services for a major European bank between 2026-11-01 and 2026-11-15.
- **Failure condition:** No cyberattack disrupts services for a major European bank between 2026-11-01 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261023-114
- **Issued:** 2026-10-23  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** At least one additional person in Nigeria is laboratory-confirmed with Ebola, beyond any case confirmed on or before 2026-10-23, with confirmation dated between 2026-10-24 and 2026-11-13.
- **Resolution criterion:** WHO or the Nigeria Centre for Disease Control and Prevention reports a laboratory-confirmed Ebola case in Nigeria, other than cases confirmed by 2026-10-23, with confirmation dated between 2026-10-24 and 2026-11-13.
- **Failure condition:** No person in Nigeria other than those confirmed by 2026-10-23 had an Ebola infection laboratory-confirmed between 2026-10-24 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-19
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** US military forces conduct at least one kinetic strike on a target inside the territory of Iran between 2026-10-25 and 2026-11-15.
- **Resolution criterion:** True if US Central Command or the White House publicly confirms, or Reuters and AP both report, a US kinetic strike on a target inside Iran occurring between 2026-10-25 and 2026-11-15. Interceptions of Iranian projectiles do not count.
- **Failure condition:** No US kinetic strike on a target inside the territory of Iran occurs between 2026-10-25 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-53
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** The United States military conducts at least one strike on a target located on Iranian land territory, including Iranian islands, between 2026-10-26 and 2026-11-15 inclusive.
- **Resolution criterion:** Between 2026-10-26 and 2026-11-15 inclusive, US Central Command, the Pentagon or the White House confirms, or two of Reuters, AP, AFP and BBC independently report, a US strike on a target on Iranian land.
- **Failure condition:** No US military strike on a target on Iranian land territory occurred between 2026-10-26 and 2026-11-15 inclusive.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-54
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** A single Russian missile or drone attack on one Ukrainian city kills at least 20 people between 2026-10-26 and 2026-11-15 inclusive.
- **Resolution criterion:** By the deadline, Ukrainian officials and two of Reuters, AP, AFP and BBC report a confirmed death toll of at least 20 from one Russian strike on one Ukrainian city occurring between 2026-10-26 and 2026-11-15 inclusive.
- **Failure condition:** No single Russian strike on one Ukrainian city between 2026-10-26 and 2026-11-15 inclusive killed 20 or more people.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261024-59
- **Issued:** 2026-10-24  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** A laboratory-confirmed Ebola case is identified in a country that had reported no confirmed Ebola case in 2026 before 2026-10-24, between 2026-10-26 and 2026-11-15 inclusive, excluding patients medically evacuated from abroad.
- **Resolution criterion:** Between 2026-10-26 and 2026-11-15 inclusive, WHO or a national health ministry reports a laboratory-confirmed Ebola case in a country with no confirmed Ebola case in 2026 before 2026-10-24, excluding medically evacuated patients.
- **Failure condition:** No country that had zero confirmed Ebola cases in 2026 before 2026-10-24 identified a laboratory-confirmed case, other than a medically evacuated patient, between 2026-10-26 and 2026-11-15 inclusive.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261025-28
- **Issued:** 2026-10-25  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** At least one Houthi-launched ballistic missile or drone is intercepted over, or strikes, Saudi Arabian territory between 2026-11-02 and 2026-11-15.
- **Resolution criterion:** TRUE if the Saudi-led coalition spokesman, the Saudi Ministry of Defense or the Saudi Press Agency states that a Houthi missile or drone was intercepted over or struck Saudi territory between 2026-11-02 and 2026-11-15.
- **Failure condition:** No Houthi-launched missile or drone is intercepted over or impacts Saudi Arabian territory between 2026-11-02 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-24
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Between 2026-10-27 and 2026-11-16, Saudi authorities (Ministry of Defense or the Saudi-led coalition) publicly confirm at least one new Houthi missile or drone launched toward Saudi territory, whether intercepted or impacting.
- **Resolution criterion:** True if a Saudi Ministry of Defense or coalition statement, carried by Reuters or AP, confirms at least one Houthi missile or drone launched toward Saudi territory with launch date between 2026-10-27 and 2026-11-16.
- **Failure condition:** No Houthi missile or drone launch toward Saudi territory dated within the window is confirmed by Saudi authorities.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261026-44
- **Issued:** 2026-10-26  ·  **Deadline:** 2026-11-18
- **Domain:** military/conflict
- **Claim:** Houthi forces launch at least one missile or drone at Saudi Arabian territory between 2026-11-02 and 2026-11-15.
- **Resolution criterion:** TRUE if an official Saudi or Saudi-led coalition statement, or reporting by two of Reuters, AP and AFP, confirms a Houthi missile or drone launched at Saudi territory between 2026-11-02 and 2026-11-15, intercepted or not.
- **Failure condition:** No Houthi missile or drone was launched at Saudi territory between 2026-11-02 and 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261027-37
- **Issued:** 2026-10-27  ·  **Deadline:** 2026-11-18
- **Domain:** crime/security
- **Claim:** The man serving a life sentence for murder whose escape from a Tennessee prison was reported on 2026-10-27 is apprehended, surrenders, or is confirmed dead between 2026-10-27 and 2026-11-16.
- **Resolution criterion:** TRUE if Tennessee Department of Correction, TBI, or US Marshals officials announce that the life-sentenced inmate reported escaped from a Tennessee prison on 2026-10-27 was apprehended, surrendered, or found dead between 2026-10-27 and 2026-11-16; FALSE otherwise.
- **Failure condition:** The escaped inmate remains at large, neither apprehended, surrendered, nor confirmed dead, at the end of 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261029-09
- **Issued:** 2026-10-29  ·  **Deadline:** 2026-11-18
- **Domain:** cyber
- **Claim:** A new CVE with a CVSS score of 9.0 or higher is added to the CISA KEV catalog between 2026-11-01 and 2026-11-15
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-01 and 2026-11-15 for a vulnerability with a CVSS score of 9.0 or higher
- **Failure condition:** The CISA KEV catalog does not record any vulnerability with a CVSS score of 9.0 or higher with a date-added value between 2026-11-01 and 2026-11-15
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261106-16
- **Issued:** 2026-11-06  ·  **Deadline:** 2026-11-18
- **Domain:** disaster
- **Claim:** The Central Pollution Control Board daily bulletin reports a 24-hour average air quality index of 401 or higher for Delhi on at least one day between 2026-11-07 and 2026-11-15.
- **Resolution criterion:** At least one CPCB daily AQI bulletin dated between 2026-11-07 and 2026-11-15 lists a 24-hour average AQI of 401 or higher, the severe category, for Delhi.
- **Failure condition:** The CPCB 24-hour average AQI for Delhi stays at 400 or lower on every day from 2026-11-07 through 2026-11-15.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261109-12
- **Issued:** 2026-11-09  ·  **Deadline:** 2026-11-18
- **Domain:** cyber
- **Claim:** The CISA KEV catalog records a date-added value between 2026-11-09 and 2026-11-16 for a vulnerability with CVE identifier containing SSHOLE.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-09 and 2026-11-16 for a vulnerability with CVE identifier containing SSHOLE.
- **Failure condition:** The CISA KEV catalog does not carry a date-added value between 2026-11-09 and 2026-11-16 for a vulnerability with CVE identifier containing SSHOLE.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - kev - fetched 20261127T165827ZZ - sha256 a76360009e4a6579...
  - instrument: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  - observed: 0 matching entries for ['SSHOLE'] with dateAdded in [2026-11-09..2026-11-16] across 1805 catalog rows

### KKR-20261110-04
- **Issued:** 2026-11-10  ·  **Deadline:** 2026-11-18
- **Domain:** cyber
- **Claim:** The CISA KEV catalog carries a date-added value between 2026-11-11 and 2026-11-15 for a vulnerability with CVSS score 10.0 affecting a major cloud provider.
- **Resolution criterion:** The CISA KEV catalog carries a date-added value between 2026-11-11 and 2026-11-15 for a vulnerability with CVSS score 10.0 affecting a major cloud provider.
- **Failure condition:** The CISA KEV catalog does not carry a date-added value between 2026-11-11 and 2026-11-15 for a vulnerability with CVSS score 10.0 affecting a major cloud provider.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261111-01
- **Issued:** 2026-11-11  ·  **Deadline:** 2026-11-18
- **Domain:** political
- **Claim:** Scott Colom wins the Mississippi Senate election
- **Resolution criterion:** Scott Colom is declared the winner of the Mississippi Senate election by a wire service
- **Failure condition:** Scott Colom is not declared the winner of the Mississippi Senate election
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260910-18
- **Issued:** 2026-09-10  ·  **Deadline:** 2026-11-19
- **Domain:** political
- **Claim:** Congress enacts legislation, or the federal government begins disbursing, a direct per-adult payment of approximately 5000 US dollars described as a dividend, between 2026-09-17 and 2026-11-17.
- **Resolution criterion:** TRUE if the Federal Register, a signed law at congress.gov, or a Treasury or IRS notice confirms enactment or disbursement in the window. A proposal or promise alone does not satisfy this.
- **Failure condition:** No enacted law or confirmed federal disbursement of the payment exists as of the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260920-27
- **Issued:** 2026-09-20  ·  **Deadline:** 2026-11-19
- **Domain:** military_conflict
- **Claim:** At least one commercial vessel transiting or near the Strait of Hormuz is struck or seized by Iranian or Iran-aligned forces between 2026-09-27 and 2026-11-15.
- **Resolution criterion:** TRUE if UKMTO logs an incident of a merchant vessel struck or seized in or near the Strait of Hormuz dated inside the window and at least one major wire service attributes it to Iranian or Iran-aligned forces.
- **Failure condition:** No merchant vessel in or near the Strait of Hormuz is struck or seized by Iranian or Iran-aligned forces during the window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-25
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-19
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in Panama between 2026-11-10 and 2026-11-16.
- **Resolution criterion:** The USGS Significant Quakes catalog records an earthquake of magnitude 6.0 or higher in Panama within the window.
- **Failure condition:** No earthquake of magnitude 6.0 or higher in Panama is recorded by the USGS between 2026-11-10 and 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261014-58
- **Issued:** 2026-10-14  ·  **Deadline:** 2026-11-19
- **Domain:** cyber
- **Claim:** CISA adds at least one Microsoft vulnerability to the Known Exploited Vulnerabilities catalog between 2026-11-10 and 2026-11-17, the week opening with the November 2026 Patch Tuesday.
- **Resolution criterion:** The CISA KEV JSON feed lists at least one entry with vendorProject Microsoft and a dateAdded value between 2026-11-10 and 2026-11-17.
- **Failure condition:** CISA adds no Microsoft CVE to the KEV catalog between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261017-23
- **Issued:** 2026-10-17  ·  **Deadline:** 2026-11-19
- **Domain:** political
- **Claim:** A US federal court issues a final judgment in the Elon Musk 2024 election lottery lawsuit between 2026-11-10 and 2026-11-16.
- **Resolution criterion:** A US federal court docket records a final judgment or order resolving the core dispute in the Elon Musk 2024 election lottery lawsuit between 2026-11-10 and 2026-11-16.
- **Failure condition:** The US federal court docket does not record a final judgment or order resolving the core dispute in the Elon Musk 2024 election lottery lawsuit between 2026-11-10 and 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-20
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-19
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs in Vanuatu between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** A magnitude 6.0 or greater earthquake occurs in Vanuatu between 2026-11-10 and 2026-11-17.
- **Failure condition:** No magnitude 6.0 or greater earthquake occurs in Vanuatu between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE** (rule 6 applies) - usgs - fetched 20261127T165827ZZ - sha256 4708ecf8c80ad3b0...
  - instrument: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-10&endtime=2026-11-18&minlatitude=-20.5&maxlatitude=-13.0&minlongitude=166.0&maxlongitude=170.5&minmagnitude=6.0
  - observed: 0 event(s) returned; top magnitudes []

### KKR-20261019-21
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-19
- **Domain:** military/conflict
- **Claim:** Between 2026-10-20 and 2026-11-16, a single air or drone strike in Sudan kills at least 50 people.
- **Resolution criterion:** True if Reuters, AP, or UN OCHA reports a single air or drone strike in Sudan, occurring between 2026-10-20 and 2026-11-16, with a death toll of at least 50 as of the deadline.
- **Failure condition:** No single air or drone strike in Sudan between 2026-10-20 and 2026-11-16 kills at least 50 people.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261019-22
- **Issued:** 2026-10-19  ·  **Deadline:** 2026-11-19
- **Domain:** military/conflict
- **Claim:** Between 2026-10-20 and 2026-11-16, UKMTO records at least one incident in which a merchant vessel in the Strait of Hormuz, Gulf of Oman, or Persian Gulf is fired upon, struck, or seized.
- **Resolution criterion:** True if a UKMTO incident report dated between 2026-10-20 and 2026-11-16 describes a merchant vessel in the Strait of Hormuz, Gulf of Oman, or Persian Gulf being fired upon, struck by a projectile or mine, or seized.
- **Failure condition:** No merchant vessel in the Strait of Hormuz, Gulf of Oman, or Persian Gulf is fired upon, struck, or seized between 2026-10-20 and 2026-11-16.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261020-12
- **Issued:** 2026-10-20  ·  **Deadline:** 2026-11-19
- **Domain:** political
- **Claim:** France deploys more than 10,000 police or military personnel to Paris between 2026-11-13 and 2026-11-17.
- **Resolution criterion:** French government reports or wire services confirm the deployment of more than 10,000 police or military personnel to Paris between 2026-11-13 and 2026-11-17.
- **Failure condition:** French government reports or wire services confirm the deployment of 10,000 or fewer police or military personnel to Paris between 2026-11-13 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260811-23
- **Issued:** 2026-08-11  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** The New York Fed Household Debt and Credit Report for Q3 2026 reports aggregate credit card balances above 1.26 trillion US dollars.
- **Resolution criterion:** TRUE if the Q3 2026 report published on newyorkfed.org states an aggregate credit card balance greater than 1.26 trillion dollars, published on or before the deadline.
- **Failure condition:** The Q3 2026 report shows credit card balances at or below 1.26 trillion dollars, or no such report exists by the deadline.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260912-43
- **Issued:** 2026-09-12  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** Democratic candidates win control of the US House of Representatives in the scheduled 2026-11-03 midterm elections.
- **Resolution criterion:** By 2026-11-20, at least two of AP, NBC News, CNN, Fox News project Democrats holding at least 218 US House seats from the 2026-11-03 elections.
- **Failure condition:** Two or more of the named organizations project Republican control, or no Democratic majority projection exists by 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260916-15
- **Issued:** 2026-09-16  ·  **Deadline:** 2026-11-20
- **Domain:** cyber
- **Claim:** At least one putative class action over the CenterPoint Energy cyberattack and customer data theft is filed in a United States federal district court between 2026-09-17 and 2026-11-16.
- **Resolution criterion:** A US federal district court docket on PACER shows a putative class action naming CenterPoint Energy as defendant, arising from the disclosed data breach, filed 2026-09-17 through 2026-11-16.
- **Failure condition:** No such complaint with a filing date between 2026-09-17 and 2026-11-16 appears on any US federal district court docket.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20260928-12
- **Issued:** 2026-09-28  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** Between 2026-11-10 and 2026-11-17, the U.S. dollar will trade above 1.15 against the euro.
- **Resolution criterion:** The EUR/USD exchange rate closes above 1.15 on at least one trading day between 2026-11-10 and 2026-11-17.
- **Failure condition:** The EUR/USD exchange rate never closes above 1.15 during the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261004-57
- **Issued:** 2026-10-04  ·  **Deadline:** 2026-11-20
- **Domain:** economics/markets
- **Claim:** Between 2026-10-05 and 2026-11-13, the WTI crude oil spot price is at or above 100.00 USD per barrel on at least one trading day. Reference: 91.11 USD on the packet date 2026-10-04, the prior-session close.
- **Resolution criterion:** FRED series DCOILWTICO shows a value of 100.00 or higher for at least one date between 2026-10-05 and 2026-11-13. Reference: 91.11 USD on the packet date.
- **Failure condition:** FRED series DCOILWTICO stays below 100.00 USD per barrel on every date between 2026-10-05 and 2026-11-13.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-09
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-20
- **Domain:** economics
- **Claim:** WTI Crude oil closes above 100.00 USD per barrel on at least one trading day between 2026-11-16 and 2026-11-19.
- **Resolution criterion:** The closing price of WTI Crude recorded by a major financial data provider is strictly greater than 100.00 USD.
- **Failure condition:** WTI Crude closes below or equal to 100.00 USD on every trading day within the event window.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-31
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** Florida voters approve the constitutional amendment cutting homestead property taxes with at least 60 percent yes votes in the general election of 2026-11-03.
- **Resolution criterion:** True if official Florida Division of Elections results for the 2026-11-03 general election show the homestead property tax amendment with a yes share of 60.00 percent or more; otherwise false.
- **Failure condition:** The homestead property tax amendment draws less than 60 percent yes votes in the Florida general election of 2026-11-03.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261009-66
- **Issued:** 2026-10-09  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** Florida Amendment 3 (HJR 1F, raising the homestead exemption from non-school property taxes) receives at least 60 percent Yes votes in the 2026-11-03 general election.
- **Resolution criterion:** TRUE if official results published by the Florida Division of Elections show Amendment 3 receiving Yes votes at or above 60.0 percent of votes cast on the measure; FALSE otherwise.
- **Failure condition:** Amendment 3 receives less than 60.0 percent Yes votes in the 2026-11-03 Florida general election.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261010-10
- **Issued:** 2026-10-10  ·  **Deadline:** 2026-11-20
- **Domain:** military
- **Claim:** A confirmed kinetic strike hits Saudi Arabia between 2026-11-10 and 2026-11-17
- **Resolution criterion:** Two or more independent wire services report a confirmed kinetic strike hitting Saudi Arabia between 2026-11-10 and 2026-11-17
- **Failure condition:** No independent wire services report a confirmed kinetic strike hitting Saudi Arabia between 2026-11-10 and 2026-11-17
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261012-50
- **Issued:** 2026-10-12  ·  **Deadline:** 2026-11-20
- **Domain:** political
- **Claim:** Democratic candidates win at least 218 of the 435 US House seats in the general election held on 2026-11-03.
- **Resolution criterion:** True if, as of 2026-11-20, Associated Press race calls for the 2026-11-03 general election give Democrats at least 218 House seats, counting each uncalled seat for its current leader.
- **Failure condition:** Democrats hold fewer than 218 House seats, counting called seats plus current leaders, on 2026-11-20.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261013-20
- **Issued:** 2026-10-13  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** A magnitude 6.0 or greater earthquake occurs between 2026-11-10 and 2026-11-17.
- **Resolution criterion:** USGS Significant Quakes reports an earthquake with magnitude 6.0 or greater between 2026-11-10 and 2026-11-17.
- **Failure condition:** USGS Significant Quakes does not report an earthquake with magnitude 6.0 or greater between 2026-11-10 and 2026-11-17.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

### KKR-20261018-30
- **Issued:** 2026-10-18  ·  **Deadline:** 2026-11-20
- **Domain:** disaster
- **Claim:** An earthquake of magnitude 5.0 or greater occurs within 100 km of the epicenter of the M5.7 Khuzdar, Pakistan event (USGS id us6000u2y1) between 2026-10-19 and 2026-11-18.
- **Resolution criterion:** The USGS ComCat catalog lists an event with magnitude at least 5.0, epicenter within 100 km of us6000u2y1, and origin time between 2026-10-19 00:00 UTC and 2026-11-18 23:59 UTC.
- **Failure condition:** No earthquake of magnitude 5.0 or greater occurs within 100 km of the Khuzdar epicenter between 2026-10-19 and 2026-11-18.
- **PYTHON-HELD EVIDENCE:** NONE - no keyless instrument maps this criterion (rule 6: a juror without search returns ABSTAIN here).

