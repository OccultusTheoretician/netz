# DISPOSITION - sitting of 2026-11-27

PROVENANCE: DRAFT. Drafted by the desk's assistant (claude-opus-5-5) under the operator's direction from the juror files, the console trail of the bench and the public records named below, 2026-11-27/28 (DECC-26). The rulings are the operator's, made by reviewing this sheet and running its walk; the prose is the instrument's and becomes the operator's only after his rework pass.

## 1. Docket and seats

- Docket: forecasts/audit_packet_2026-11-27.md (sha256 a35a801f833c3ff1), generated 2026-11-27 16:58Z: 2,360 open rows past deadline, 1,576 unique claims. Adjudication prompt sha256 d5b4fff5dfc1e0dd, as on 10-26. Read against the ledger: every open row whose deadline fell before 2026-11-27 is in it, none missing and none extra; the 42 rows due on 2026-11-27 go to the next sitting.
- The sitting of 2026-11-06 did not complete: its packet held 1,268 rows, juror A part 1 of 4 came back (kept by the operator as a PDF), and nothing was merged or walked. All 1,268 rows were still open and all are in this docket (11-06 part 1 -> today's parts 1-2, part 2 -> 2-3, part 3 -> 3-4, part 4 -> 4-5). The 11-06 reply is superseded by the re-cut (the operator's ruling at the start of this arc) and is not used.
- Keys pass, run and published before the sitting (15ca840): 990 determinations, 861 keyed and 129 keyless. No past-deadline row was left undetermined, so no ruling below fires the 4.03 default.
- Mechanical adjudicator: held readings for 320 rows (held_evidence_2026-11-27.json, LF-sha256 7a4a9f6afd271157): KEV 189, USGS 96, Treasury 10-year 30, Federal Register 3, GDACS 2.
- Juror B: qwen/qwen3-30b-a3b-2507, local, no search, packet only, via jury_b_chunked. 2,360 verdicts: 133 HIT, 184 MISS, 2,043 ABSTAIN (jury_B_2026-11-27.json, LF-sha256 ccd06ec17b86db7d). The console coerces 3 HIT or MISS verdicts on unheld rows to ABSTAIN (held-evidence rule) and 2 that name another row's id (evidence-match rule).
- Juror A: the searched seat, `claude`, in a silo project for the first time (run condition changed by the operator's ruling of 2026-11-27; manual section 10). Conditions, as the operator set and reported them: a new project under a neutral name with no instructions and no files; account memory off on the project; memory off in each chat before its first message; connectors off, web search on; the account-level personal preferences emptied before part 1 (his report, 2026-11-28 00:20Z) and the response style Normal. One chat per part, eight parts of 197 claims. Parts 2-5 and 6-8 ran as concurrent chats in the project (replies saved 01:11-01:12Z and 01:46Z). The model of each chat was not recorded; the seat is noted model-unspecified. The juror used the built-in election-results tool on election rows (for example KKR-20260722-01); it is not a connector, and it is part of the searched seat's tool access this sitting.
  - Part 1: JuryA_2026-11-27_part1of8.json, sha256 17b56983f0b8187a: 34 HIT, 96 MISS, 67 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 2: JuryA_2026-11-27_part2of8.json, sha256 6ec6948c5eb865bc: 54 HIT, 101 MISS, 42 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 3: JuryA_2026-11-27_part3of8.json, sha256 3bee31eadee60f10: 68 HIT, 110 MISS, 19 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 4: JuryA_2026-11-27_part4of8.json, sha256 5516757ead75bbfa: 95 HIT, 88 MISS, 14 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 5: JuryA_2026-11-27_part5of8.json, sha256 408f5bbe7c270e4e: 62 HIT, 105 MISS, 30 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 6: JuryA_2026-11-27_part6of8.json, sha256 487db13a77d6b41a: 72 HIT, 112 MISS, 13 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 7: JuryA_2026-11-27_part7of8.json, sha256 1e5f77f584e4a5aa: 73 HIT, 93 MISS, 31 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 8: JuryA_2026-11-27_part8of8.json, sha256 7f53b98fbbc55d7e: 70 HIT, 65 MISS, 62 AMBIGUOUS. Clean: 197 of 197 claims, in order, no placeholders.
  - Part 4's check flagged one row (KKR-20261019-02): the juror names the criterion's placeholder CVE; the verdict itself is researched. No ABSTAIN anywhere.
  - Merged: 1,576 claims, 528 HIT, 770 MISS, 278 AMBIGUOUS, fanned out to 2,360 rows (jury_A_2026-11-27.json, LF-sha256 d1c107d53ec6ef1b).
- Rows juried by both seats: 2,360; concordant 291 (the console's count), kappa +0.070. The seats give opposite verdicts on 13 rows (10 claims), section 3.2.
- Clerk: the assistant's record pass over every public record the docket names (manual, clerk law of 2026-11-27): the CISA KEV catalog 2026.11.25 (1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held), ComCat FDSN queries and the USGS Significant Earthquakes list, FRED series, the Treasury par curve, OpenFEMA, the NHC archive, the ECB and Bank of England series and the Federal Register API - for KEV 198 claims, USGS 163, FRED and Treasury 120, central banks and NHC 41, Federal Register 22. `desk_lookup.py clerk` runs at the walk and prints beside it; it proposes nothing. Out of reach: GDACS and any public series of NYMEX or ICE settlements; those rows rest on juror A.

## 2. The rule

As ruled on 2026-10-04 and 2026-10-12 and applied on 10-18 and 10-26, with the clerk law of 2026-11-27:
- A concordant HIT or MISS is accepted.
- Juror A alone is adopted at high or moderate confidence. A named source is not required at ruling; source-free adoptions are validated afterwards (section 6).
- Abstain, ambiguous and low confidence are left open.
- A juror-A verdict is held back where the juror's own text says an element the criterion requires was not retrieved, was inferred or was assumed, or where its evidence undercuts the verdict on the criterion's terms. This sitting the same test is applied to concordant rows, and a verdict the juror says turns on a reading (whether X counts, depends on, could be argued) goes to the operator. A sentence that says only that a primary file was not fetched while the value came from reporting of it (exchange settlements, official tallies) does not hold a row back.
- A row a public record settles literally is ruled on that record, with the query in the row's note. A record that needs a reading is the operator's, and only a literal reading settles a row.
- Opposed seats with no literal record are the operator's.

## 3. Exceptions

### 3.1 Ruled by the operator on a public record (h / m)

The record and its query are in each row's note.

- KKR-20260906-25 / -52: HIT on the record (juror A AMBIGUOUS moderate). HIT on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): CVE-2026-19490 (Citrix NetScaler) carries dateAdded 2026-09-09, inside 2026-09-06..2026-11-20.
- KKR-20260906-89 / -115: MISS on the record (juror A AMBIGUOUS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): no entry with vendorProject Broadcom or VMware and a product containing Workstation or Fusion with dateAdded 2026-09-07..2026-11-20 (95 entries in win
- KKR-20260910-48 / -55: HIT on the record (juror A MISS moderate). HIT on FRED DCOILWTICO (WTI spot, the series the criterion names): 110.01 on 2026-10-19, the one value at or above 110.00 in 2026-09-11..2026-11-13 (46 observations). Query: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILWTICO
- KKR-20260913-41 / -45: MISS on the record (juror A MISS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): no entry whose vendorProject or product names Tencent with dateAdded 2026-09-14..2026-11-13 (72 entries in window).
- KKR-20260919-23 / -29: MISS on the record (juror A MISS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): CVE-2026-58138 is not in the catalog.
- KKR-20260923-13 / -22: MISS on the record (juror A MISS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): no Oracle PeopleSoft or PeopleTools entry other than CVE-2026-35273 (dateAdded 2026-06-12) with dateAdded 2026-09-23..2026-10-23 (35 entries in window
- KKR-20260925-15 / -24: MISS on the record (juror A AMBIGUOUS low). MISS on OpenFEMA DisasterDeclarationsSummaries: for Hawaii between 2026-09-26 and 2026-11-06 the declarations are DR-4951 (Hurricane Lala) and DR-4952 (Hurricane Lowell), both 2026-10-07; Nolo holds only EM-3654, an emergency declaration of 2026-09-25, not a DR. Query: https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$filter=state eq 'HI' and declarationDate ge '2026-09-25'
- KKR-20260927-30 / -37: MISS on the record (juror A AMBIGUOUS low). MISS on FRED DCOILBRENTEU: 95.17 for 2026-11-13, not below 90.00. Query: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU
- KKR-20261002-41 / -49: MISS on the record (juror A MISS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): neither CVE-2026-63688 nor CVE-2026-63692 is in the catalog.
- KKR-20261008-53 / -63: HIT on the record (juror A MISS high). HIT on USGS ComCat: us6000u3bc M6.0, 184 km NW of Port-Olry, Vanuatu, 2026-10-19 07:49Z, and us6000u3jl M6.3, 202 km NW of Port-Olry, Vanuatu, 2026-10-20 04:20Z; both place fields contain Vanuatu, inside 2026-10-09..2026-10-23. The held reading used a Vanuatu box that misses these offshore epicentres. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-09&endtime=2026-10-24&minmag
- KKR-20261008-60 / -70: MISS on the record (juror A HIT moderate). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): no SonicWall entry whose product or vulnerabilityName names SMA1000 or SMA 1000 with dateAdded 2026-10-12..2026-11-13. The held reading matched CVE-20
- KKR-20261009-44 / -52: MISS on the record (juror A MISS low). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): CVE-2026-102255 is not in the catalog.
- KKR-20261009-48 / -56: HIT on the record (juror A MISS high). HIT on USGS ComCat: us6000u4j2 M6.8, 203 km NW of Port-Olry, Vanuatu, 2026-10-24 02:31Z, inside 2026-10-10..2026-10-24; the place field contains Vanuatu. The held reading used a Vanuatu box that misses this offshore epicentre. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-10&endtime=2026-10-25&minmagnitude=6.5&orderby=time-asc
- KKR-20261012-68 / -77: MISS on the record (juror A HIT moderate). MISS on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): no SonicWall entry whose product names SMA 1000 or SMA1000 with dateAdded 2026-10-13..2026-11-13. The held reading matched CVE-2026-19868 (dateAdded 2
- KKR-20261013-13: MISS on the record (juror A AMBIGUOUS low). MISS on the Federal Register: no document published 2026-10-20..2026-10-27 mentions Guilfoyle. Query: https://www.federalregister.gov/api/v1/documents.json?conditions[term]=Guilfoyle&conditions[publication_date][gte]=2026-10-20&conditions[publication_date][lte]=2026-10-27
- KKR-20261015-02: MISS on the record (juror A MISS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M6.0+ event in the United States 2026-10-21..2026-10-24. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-21&endtime=2026-10-25&minmagnitude=6.0&minsig=600&orderby=time-asc
- KKR-20261015-50 / -57: HIT on the record (juror A AMBIGUOUS low). HIT on FRED NASDAQCOM: 23879.20 on 2026-11-19, below 24000 (2 of 25 observations in 2026-10-19..2026-11-20). Query: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM
- KKR-20261018-28 / -34: HIT on the record (juror A AMBIGUOUS low). HIT on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): CVE-2026-106931 (EG Secure Solutions, SiteGuard Server Edition) carries dateAdded 2026-10-20, inside 2026-10-19..2026-11-20.
- KKR-20261018-30 / -36: MISS on the record (juror A MISS low). MISS on USGS ComCat: no M5.0+ event within 100 km of us6000u2y1 between 2026-10-19 and 2026-11-18. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-19&endtime=2026-11-19&minmagnitude=5.0&latitude=28.0196&longitude=66.1855&maxradiuskm=100&orderby=time-asc
- KKR-20261019-23 / -33: HIT on the record (juror A AMBIGUOUS low). HIT on FRED SP500: 7175.83 on 2026-11-19, below 7300.00 (2 of 24 observations in 2026-10-20..2026-11-20). Query: https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500
- KKR-20261019-30 / -40: HIT on the record (juror A AMBIGUOUS low). HIT on USGS ComCat: us6000u4j2 M6.8, 203 km NW of Port-Olry, Vanuatu, 2026-10-24 02:31Z, 19 km from the 2026-10-19 07:49Z M6.0 epicentre (us6000u3bc), inside 2026-10-20..2026-11-19. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-20&endtime=2026-11-20&minmagnitude=6.5&latitude=-14.0203&longitude=165.7158&maxradiuskm=300&orderby=time-asc
- KKR-20261021-18 / -26: HIT on the record (juror A HIT low). HIT on the CISA KEV catalog (catalogVersion 2026.11.25, 1,805 entries, feed sha256 a76360009e4a6579, byte-identical to the feed the adjudicator held on 2026-11-27; mirror https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json): CVE-2026-109618 and CVE-2026-109619 (vendorProject PHP Group, product PHP) carry dateAdded 2026-10-26, inside 2026-10-21..2026-11-18.
- KKR-20261023-22 / -30: MISS on the record (juror A AMBIGUOUS low). MISS on USGS ComCat: no M6.0+ event within 100 km of us6000u43g (the 2026-10-22 M7.0 near Nagqu) between 2026-10-23 and 2026-11-21. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-10-23&endtime=2026-11-22&minmagnitude=6.0&latitude=32.3376&longitude=93.7837&maxradiuskm=100&orderby=time-asc
- KKR-20261025-10: MISS on the record (juror A HIT moderate). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in China 2026-11-01..2026-11-14; ComCat has us7000ty14 M5.2, 79 km NE of Kuqa, China, below significance 600 and not on the list. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-01&endtime=2026-11-15&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.g
- KKR-20261025-12 / -20: HIT on the record (juror A MISS low). HIT on FRED SP500: 7175.83 on 2026-11-19, at or below 7200.00 (2 of 20 observations in 2026-10-26..2026-11-20). Query: https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500
- KKR-20261030-08: MISS on the record (juror A AMBIGUOUS moderate). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M6.0+ event anywhere 2026-11-01..2026-11-05, so no reading of Pacific Ocean is needed. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-01&endtime=2026-11-06&minmagnitude=6.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geoj
- KKR-20261107-11: MISS on the record (juror A HIT moderate). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in Japan 2026-11-16..2026-11-23; ComCat has four M5.0-5.4 Japanese events below significance 600, not on the list. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-16&endtime=2026-11-24&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/
- KKR-20261114-07: MISS on the record (juror A AMBIGUOUS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in South Sudan 2026-11-15..2026-11-21. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson
- KKR-20261114-09: MISS on the record (juror A AMBIGUOUS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in Australia 2026-11-15..2026-11-21. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson
- KKR-20261114-10: MISS on the record (juror A AMBIGUOUS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in India 2026-11-15..2026-11-21. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson
- KKR-20261114-11: MISS on the record (juror A AMBIGUOUS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event on the northern Mid-Atlantic Ridge 2026-11-15..2026-11-21. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson
- KKR-20261114-12: MISS on the record (juror A AMBIGUOUS low). MISS on the USGS Significant Earthquakes list (ComCat significance 600 or more): no M5.0+ event in the Solomon Islands 2026-11-15..2026-11-21; ComCat has us7000tyq5 M5.0, 137 km SSE of Kirakira, below significance 600 and not on the list. Query: https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-15&endtime=2026-11-22&minmagnitude=5.0&minsig=600&orderby=time-asc ; live list: https://eart

### 3.2 Opposed seats

- KKR-20260801-09: juror A MISS, juror B HIT; the three Adobe entries in the window are Adobe Commerce and Magento, not Campaign Classic; the held match read the vendor. Ruled on juror A, the record agreeing.
- KKR-20260926-44 / -51: juror A MISS, juror B HIT; the criterion is the single date 2026-11-13 (5.15 on the par curve and DGS10); the held reading took a 33-day window and its 5.31 on 10-05. Ruled on juror A, the record agreeing.
- KKR-20261018-08: juror A HIT, juror B MISS; CVE-2026-106931, SiteGuard Server Edition, dateAdded 2026-10-20; the held reading searched for the placeholder string. Ruled on juror A, the record agreeing.
- KKR-20261019-04: juror A HIT, juror B MISS; us7000tupl M6.0, 164 km NW of Port-Olry, Vanuatu, 11-01; the held Vanuatu box begins at 166.0 E. Ruled on juror A, the record agreeing.
- KKR-20261023-31 / -38: juror A HIT, juror B MISS; CVE-2026-109618 and -109619 (PHP Group, PHP), dateAdded 10-26; the held reading searched for the word Fetch. Ruled on juror A, the record agreeing.
- KKR-20261024-43 / -51: juror A HIT, juror B MISS; us7000ttlm and us7000tupl, M6.0, within 100 km of us6000u4j2; the held reading parsed the event id as "preferred" and got a 404. Ruled on juror A, the record agreeing.
- KKR-20261025-01: juror A MISS, juror B HIT; the named series IRLTLT01USM156N is a monthly average (October 5.13); DGS10 for 10-29 is 4.98; the held reading took a 13-day window - left to the operator. Left to the operator.
- KKR-20261026-02: juror A MISS, juror B HIT; the only Japan-region M6+ in the window is the Hasaki M6.1, not the Bonin Islands and not on the Significant list; the held box covered all of Japan. Ruled on juror A, the record agreeing.
- KKR-20261026-17: juror A MISS, juror B HIT; the Hasaki M6.1 (significance 589) is not on the Significant list; the held reading queried a ComCat box. Ruled on juror A, the record agreeing.
- KKR-20261102-08: juror A MISS, juror B HIT; the two items are OFAC sanctions Notices, not final rules; no rule naming Iran was published 11-02..11-09. Ruled on juror A, the record agreeing.

### 3.3 The clerk's own misses, printed

- The assistant's first ComCat table read every criterion naming the USGS Significant Earthquakes feed, catalog or database as all of ComCat. That list carries only events of significance 600 or more (checked against the live past-month feed, generated 2026-11-28 01:54Z: every event on it 618 or more). Re-read on the list, eight rows move from HIT to MISS: KKR-20261009-20, KKR-20261022-09, KKR-20261024-14, KKR-20261026-17, KKR-20261028-03 (juror A had MISS on all five, saying so), KKR-20261025-10 and KKR-20261107-11 (juror A HIT, ruled on the record), KKR-20261114-12 (juror A AMBIGUOUS). KKR-20261030-08 moves from a reading to a literal MISS (the list holds no M6.0+ anywhere in its window).
- KKR-20260812-13 / -30 was entered as a literal KEV HIT; the product fields read "SharePoint" and "VMware vCenter", not the strings the criterion names. It is a reading and goes to the operator.
- KKR-20261101-10 was entered as a literal KEV HIT on "any entry"; "an Exploit Added date" is not a KEV field. A reading; to the operator.

### 3.4 To the operator: 18 rows (16 claims), left open

- KKR-20260812-13 / -30 (juror A HIT moderate; record HIT by reading): True if the CISA KEV JSON feed contains an entry whose product field names SharePoint Server or vCenter Server with a dateAdded between 2026-08-13 and 2026-10-30 inclusive.
- KKR-20260831-13 / -22 (juror A AMBIGUOUS moderate; record MISS by reading): TRUE if the Federal Register publishes a rule or notice modifying Section 232 steel or aluminum tariff treatment of Canada within the window; otherwise FALSE.
- KKR-20260922-07 (juror A HIT moderate; record HIT by reading): The CISA KEV catalog includes a new vulnerability with a CVSS score of 10.0 during the window.
- KKR-20260930-03 (juror A AMBIGUOUS low; record HIT by reading): The CISA KEV catalog lists at least one new exploited vulnerability with a severity rating of 'Critical' and a date-added value between 2026-10-20 and 2026-10-27.
- KKR-20260930-07 (juror A MISS moderate; record HIT by reading): The CISA KEV catalog includes at least one new vulnerability with a severity rating of 'Critical' and a date-added value of 2026-10-01 or later between 2026-10-03 and 2026-10-10.
- KKR-20261005-03 (juror A MISS high; record HIT by reading): A new earthquake of magnitude 4.0 or higher is recorded by USGS in the Pacific Northwest between 2026-10-21 and 2026-10-28.
- KKR-20261006-21 (juror A AMBIGUOUS low; record HIT by reading): True if a KEV entry with CVSS 9.0+ is added in the window; False if no such entry is added.
- KKR-20261008-05 (juror A HIT high; record HIT by reading): The USGS Significant Quakes database records at least one earthquake with magnitude 6.0 or higher in the Pacific Ring of Fire between 2026-10-23 and 2026-10-30.
- KKR-20261008-09 (juror A MISS low; record HIT by reading): The CISA KEV catalog carries a date-added value between 2026-10-08 and 2026-10-14 for a vulnerability with CVSS score 10.0 or higher that was actively exploited in the wild during that window.
- KKR-20261008-23 (juror A MISS high; record HIT by reading): The CISA KEV catalog carries a date-added value between 2026-10-15 and 2026-10-22 for a FortiGate vulnerability.
- KKR-20261009-14 (juror A AMBIGUOUS low; record HIT by reading): The USGS records an earthquake of magnitude 6.0 or higher in the Pacific Ring of Fire between 2026-10-16 and 2026-10-23.
- KKR-20261013-05 (juror A AMBIGUOUS low; record HIT by reading): The U.S. Treasury issues a new bond with a yield of 5.25 percent or higher between 2026-10-21 and 2026-10-24.
- KKR-20261017-16 (juror A AMBIGUOUS moderate; record HIT by reading): The Federal Register carries a notice of a waiver of Russia-related sanctions or tariffs between 2026-10-17 and 2026-10-24
- KKR-20261025-01 (juror A MISS moderate; record READ by reading): The 10-year U.S. Treasury yield exceeds 5.00 percent on 2026-10-29, as confirmed by the FRED database (https://fred.stlouisfed.org/series/IRLTLT01USM156N).
- KKR-20261101-10 (juror A AMBIGUOUS moderate; record HIT by reading): The CISA KEV catalog carries a date-added value between 2026-11-10 and 2026-11-17 for a vulnerability with an Exploit Added date.
- KKR-20261110-04 (juror A AMBIGUOUS low; record MISS by reading): The CISA KEV catalog carries a date-added value between 2026-11-11 and 2026-11-15 for a vulnerability with CVSS score 10.0 affecting a major cloud provider.

### 3.5 Held back: 162 rows (100 claims), left open

Each is listed in the appendix with the juror's own clause. By kind: an element the criterion requires is not shown (two named outlets or wires assumed or unverified, a required venue not read, a partial series) - 140 rows, 85 claims; the verdict turns on a reading the juror names - 22 rows, 15 claims.

### 3.6 Override

- KKR-20260923-04: ruled on juror A (HIT). The juror's text says the verdict turns on the report date, and the criterion is the report date: AP, Al Jazeera and ITV reported the Durban shooting on 23 Sep, inside the window.

### 3.7 No void

- KKR-20261002-08: the juror calls the criterion malformed (a KEV date-added clause on a Kyiv drone-strike claim). Unrelated KEV entries do carry dateAdded values in 10-01..10-09, so the clause holds and the rest resolves on its own terms (RU and UA reports of one strike with casualties). Not the shape of the void precedents (KKR-20261013-08, -1004-01, -0913-03); left open (AMBIGUOUS low).
- KKR-20261020-14 (a failure condition neither side can meet) and KKR-20260930-04 (a placeholder docket number) are left open, AMBIGUOUS low.

## 4. Outcome

| ruling | rows | effect |
|---|---|---|
| a, concordant | 276 | hit or miss as both seats |
| 1, juror A | 1332 | hit or miss as juror A |
| h, operator | 20 | hit on the record (section 3.1) |
| m, operator | 34 | miss on the record (section 3.1) |
| s, left open | 698 | ambiguous 333, low confidence 185, held back 162, operator 18 |

Result: 732 hit, 930 miss, 0 void, 698 left open. Ledger effect: HIT 816 -> 1,548, MISS 810 -> 1,740, void 96 -> 96, open 4,281 -> 2,619.

Rows resolved by arm:

| arm | rows |
|---|---|
| control/baserate | 581 |
| manual/fable-5.1/unattested | 173 |
| manual/sonnet-5.5/unattested | 148 |
| lmstudio/qwen36-abliterated | 114 |
| lmstudio/qwen36-realist | 105 |
| manual/opus-5.5/unattested | 98 |
| lmstudio/qwen36 | 95 |
| manual/opus-5/unattested | 86 |
| lmstudio/auto | 75 |
| manual/sonnet-5/unattested | 54 |
| manual/fable-5/unattested | 46 |
| lmstudio/realist | 45 |
| manual/opus-5 | 19 |
| control/trailing | 14 |
| manual/fable-5 | 3 |
| manual/fable-5.2/unattested | 3 |
| manual/fable | 2 |
| manual/sonnet-5 | 1 |

## 5. Execution

The rulings are entered through the `kkr.py --jury` console by `jury_walk_2026-11-27.py`, built on the 10-26 driver:
- It answers each prompt by the row id on screen and refuses if the console's row set or order differs from this sheet by a single row.
- It is gated on kkr.py (LF-sha 7a1aea41a2d4b7c9) and on jury_A, jury_B and the held-evidence sidecar.
- It runs report-only first. On `--write` it asserts that exactly the 1,662 rulings changed, each to its outcome and basis, that nothing else moved, that jury_log.json gained one entry, and that rpas_verify is no worse than before.

Bench: a fresh clone at the remote HEAD 72634d1, on LF and CRLF checkouts, both modes, every assertion PASS; the bench ledger after the write read 1,548 / 1,740 / 96 / 2,619. A forced post-assert failure restored 8 files byte-identical. A simulated publish after the write: navgen, the lag face, the packet register and the OTS face ran; the new-file gate passed 13 new paths, all known; `desk.py verify` held every invariant, append-only included.

## 6. Validation

14 juror-A-alone adoptions (22 rows) go to the validation seat, in its own fresh silo project, blind to the rulings: verdicts naming no source, a HIT without a date, and verdicts where the juror asked for a check of the record venue. Adoptions a public record agrees with are not on the list.

- KKR-20260801-03 (HIT high; no date for a HIT)
- KKR-20260912-56 / -60 (MISS moderate; no source named; juror asks a check of the record venue)
- KKR-20260917-15 / -25 (MISS moderate; no source named)
- KKR-20260918-18 / -23 (HIT moderate; juror asks a check of the record venue)
- KKR-20260927-08 / -18 (MISS moderate; no source named)
- KKR-20261008-56 / -66 (MISS moderate; no source named)
- KKR-20261010-48 / -55 (MISS moderate; no source named)
- KKR-20261011-04 (MISS high; no source named)
- KKR-20261011-06 (MISS moderate; no source named)
- KKR-20261016-01 (MISS moderate; no source named)
- KKR-20261023-03 / -10 (MISS high; no source named)
- KKR-20261023-84 / -91 (MISS high; no source named)
- KKR-20261026-18 (MISS high; no source named)
- KKR-20261107-09 (MISS high; no source named)

## 7. Process notes

- The undecided share (AMBIGUOUS and ABSTAIN together) is the lowest of any sitting: 278 of 1,576 claims, 367 of 2,360 rows (15.6%), all AMBIGUOUS, against 47%, 43%, 55%, 39% and 37% of rows on 09-22, 10-04, 10-11, 10-18 and 10-26; the AMBIGUOUS share alone ran 9.8% on 09-22 and 10-04, when juror A abstained on a third of its rows. Of the 278: about 87 say in the juror's own words that the claim was not checked; 41 rest on a broken or unclear criterion; about 126 were searched and the record was thin; 24 have a record from the clerk.
- Instrument findings for the bundle (the juror found most of them and said so):
  - The held KEV matcher: CVE-2026-19868 (SonicOS SSLVPN) read as SMA1000 (KKR-20261008-60, -1012-68); vendor Adobe read as Campaign Classic (-0801-09); the criterion word "Fetch" searched as a product (-1023-31 / -38); a placeholder CVE string searched literally (-1018-08).
  - The held Treasury reading took a 33-day window for a single-date criterion (-0926-44 / -51), and a 13-day window on a monthly series (-1025-01).
  - The held USGS mapper: the Vanuatu box misses epicentres NW of Port-Olry (-1008-53, -1009-48, -1019-04); an event id parsed as "preferred" returned 404 (-1024-43 / -51); the Japan box stands in for the Bonin Islands (-1026-02); every "Significant Quakes" criterion is queried on all of ComCat.
  - The Federal Register resolver counts OFAC Notices as rules (-1102-08).
- The clerk's ComCat misread (section 3.3) was caught by reading juror A's discords against the record; it is the assistant's miss.
- The silo: the operator ran the parts concurrently in one project with memory off in each chat. A project chat with memory off neither writes memory nor searches the project's other chats, so no part saw another's replies.
- The account-level preferences were found set again on 2026-11-27 and emptied before part 1. When they returned is not on the record; juror and arm chats between that day and 11-27 may have carried them (manual section 16).

## 8. Carried

- Left open: 698 rows (509 claims) - ambiguous 333 rows (254 claims), low confidence 185 (139), held back 162 (100), operator 18 (16). Juror B abstained on almost all of them.
- The operator's rows (section 3.4) need his reading, not more searching.
- The validation seat (section 6).

## Appendix - held back, with the juror's clause

- KKR-20260728-07 (HIT moderate): Posting date inferred to fall between 08-05 and 08-12
- KKR-20260730-01 (HIT moderate): Tribune: traffic capped), so whether commercial transits were fully halted for 24 hours is debatable
- KKR-20260730-20 (HIT moderate): wire confirmation not checked directly
- KKR-20260731-27 (MISS moderate): Daily VIX closes for August were not directly checked
- KKR-20260801-18 (HIT moderate): Whether it involved autonomous third-party breach was not verified in full text
- KKR-20260804-61 (HIT moderate): whether Old Trails was the largest 2026 Washington fire statewide was not separately confirmed
- KKR-20260806-08 / -23 (HIT moderate): Assumes the call came by Nov 10
- KKR-20260809-04 (HIT moderate): Two-outlet attribution requirement assumed met via AP and other wires
- KKR-20260809-17 (MISS moderate): Turns on which line is used
- KKR-20260817-44 / -52 (MISS moderate): Periodic Emergency Committee reaffirmations could be argued as declarations
- KKR-20260822-03 (MISS moderate): Docket not checked directly
- KKR-20260822-05 (MISS moderate): Exact sentencing date not confirmed
- KKR-20260825-22 / KKR-20260827-53 (HIT moderate): Russian official acknowledgment was not directly verified for each one
- KKR-20260829-18 / -31 (HIT moderate): Each day attribution to a KCMA or Air Force statement carried by a wire was not individually verified
- KKR-20260829-50 / -69 (HIT moderate): Reports by two of BBC, Reuters, dpa, Tagesspiegel or Heise were not individually verified
- KKR-20260829-54 / -73 (HIT high): none found Two-wire carriage assumed via AP and others
- KKR-20260831-46 / -52 (HIT moderate): whether that counts as a single strike is an interpretation
- KKR-20260901-10 (HIT moderate): the two-outlet condition was not fully verified
- KKR-20260902-49 / -68 (MISS moderate): Tanker strikes off Kharg could arguably be in Iranian waters
- KKR-20260902-50 / -69 (MISS moderate): other operators not exhaustively checked
- KKR-20260903-01 / -08 (MISS moderate): The unilateral US pause could be argued as a halt to strikes, but Iran did not confirm a mutual halt
- KKR-20260903-06 / -13 (HIT moderate): Official Journal publication date not directly verified
- KKR-20260907-24 / -52 (HIT moderate): Article bodies could not be fetched, so the IDF claim and Lebanese NNA report for the same strike were not directly read
- KKR-20260907-37 / -65 (HIT high): none found Two-of-three outlet requirement assumed met via AP and Reuters coverage
- KKR-20260908-53 / -60 (HIT moderate): adjudicator should confirm this counts as a tranche
- KKR-20260910-17 / -23 (HIT moderate): Whether Microsoft counts as a frontier AI developer is an interpretation
- KKR-20260910-33 / -43 (MISS moderate): org resolutions list could not be rendered
- KKR-20260912-29 / -36 (HIT moderate): Whether BleepingComputer itself reported the public posting, rather than only the breach, was not confirmed
- KKR-20260912-43 / -50 (HIT high): none found A second named network projection (NBC, CNN or Fox) was not retrieved directly
- KKR-20260912-55 / -59 (HIT moderate): Reuters initially cited sources rather than an official announcement, and BBC or Al Jazeera carriage was not directly verified
- KKR-20260915-44 / -53 (MISS moderate): NL Times carried an item on sabotage detentions in late September, but it could not be tied to this incident or to a politie
- KKR-20260916-04 (MISS moderate): Closes for 17-23 Sep were not individually retrieved, but the pair was trending lower from below 1
- KKR-20260917-58 / -68 (MISS moderate): Intraday highs on Coinbase or Kraken were not checked
- KKR-20260918-34 / -44 (HIT high): none found Wire carriage assumed
- KKR-20260920-15 / -21 (HIT moderate): Statement is attributed to the coalition spokesman rather than explicitly the Saudi MoD, and Reuters or AP carriage was not directly confirmed
- KKR-20260922-42 / -50 (HIT moderate): none found Whether CVE-2026-93952 is the certificate-auth bypass described was not confirmed
- KKR-20260922-46 / -54 (HIT high): Reuters and Lloyds List coverage is likely but bylines were not individually checked
- KKR-20260924-47 / -55 (MISS moderate): none found Docket not checked directly
- KKR-20260928-19 / -25 (HIT moderate): EIA daily futures series for 2026-10-30 could not be retrieved
- KKR-20260930-08 (MISS moderate): Daily settlements for 6-9 Oct were not all retrieved
- KKR-20260930-12 / -20 (HIT moderate): Carriage by two of Reuters, Kyiv Independent and Ukrinform not individually verified
- KKR-20260930-27 / -36 (HIT moderate): Reuters or AP repetition of the 582 total was not directly verified
- KKR-20261002-04 (MISS moderate): none found The GDACS leg was not checked
- KKR-20261002-44 / -52 (HIT moderate): Reuters, AP or WHO publication of the figure inside the window not directly verified
- KKR-20261003-19 / -26 (HIT high): none found BBC/Guardian copies not retrieved directly, but the CPS/Counter Terrorism Policing announcement dated 2026-10-27 is widely reported
- KKR-20261004-34 / -43 (HIT moderate): Carriage by Reuters, AP or Kyiv Independent was not directly confirmed
- KKR-20261005-27 / -35 (MISS moderate): Late-October closes were not individually checked
- KKR-20261006-13 (MISS moderate): The 10-06 Commission communication could be read as an official communication on the topic
- KKR-20261006-45 / -52 (HIT moderate): Turns on whether wire reports of the Israeli statement count as stating the consulate closed or suspended operations
- KKR-20261006-59 / -67 (HIT moderate): exact EEZ coordinates were not verified
- KKR-20261007-17 (HIT moderate): The NVD date_added field itself was not checked
- KKR-20261007-25 / -34 (HIT moderate): Reuters, AP, AFP and BBC versions of the toll were not individually verified
- KKR-20261008-36 / -46 (HIT moderate): Assumes the Nov 2 Monday-night strike was Nov 2 UTC and that the President counts as the White House
- KKR-20261008-38 / -48 (HIT moderate): Reuters, AP and BBC tallies were not individually verified
- KKR-20261009-05 (HIT moderate): The two independent confirming sources were not separately verified
- KKR-20261009-31 / -40 (HIT high): none found Official certification not checked
- KKR-20261009-32 / -41 (HIT moderate): none found Depends on the Nov 2 strike falling on Nov 2
- KKR-20261009-49 / -57 (HIT moderate): AP coverage of the deaths was not directly confirmed
- KKR-20261010-09 (MISS moderate): Resolves HIT if spot rather than NYMEX front month is used
- KKR-20261010-31 / -41 (HIT moderate): 2026-11-20 settlement itself not directly retrieved
- KKR-20261011-15 (HIT moderate): Two wire services were not individually confirmed
- KKR-20261011-22 (HIT moderate): one is likely but its exact date was not pinned down
- KKR-20261011-61 / -71 (HIT moderate): Reuters or AP carriage not directly verified
- KKR-20261012-11 (HIT high): the wire-service bylines were not individually checked
- KKR-20261013-12 (HIT moderate): Turns on whether advance into Taiz includes Taiz governorate
- KKR-20261013-48 / -57 (MISS moderate): Full daily series not fetched
- KKR-20261013-50 / -59 (HIT moderate): A Reuters or AP relay was not directly verified
- KKR-20261014-12 (HIT moderate): Depends on treating the expiring Dec contract as front-month on 2026-10-30
- KKR-20261014-24 / -32 (HIT high): none found UKMTO notice itself not fetched
- KKR-20261014-60 / -66 (HIT moderate): Reuters or AP report of fire or damage not directly verified
- KKR-20261016-29 / -37 (HIT moderate): CNN had sought CENTCOM comment, so a formal CENTCOM release is not confirmed
- KKR-20261016-47 / -55 (MISS moderate): CAL FIRE incident list not fetched directly
- KKR-20261016-59 / -68 (HIT moderate): Reuters or AP coverage of these acknowledgments was not directly verified
- KKR-20261017-02 (HIT moderate): A Russian-source report was not checked
- KKR-20261017-49 / -59 (HIT high): none found UKMTO and JMIC lists not fetched directly
- KKR-20261018-12 (MISS moderate): Episode 10 could not be retrieved
- KKR-20261018-59 / -68 (HIT high): none found Reuters or AP carriage likely but not individually confirmed
- KKR-20261019-42 / -49 (HIT moderate): Official readouts from two governments not individually retrieved
- KKR-20261020-74 / -84 (MISS moderate): later charge upgrades not exhaustively checked
- KKR-20261023-70 (HIT moderate): none found Two independent wire stories were not individually fetched, though AP and Reuters routinely cover such strikes
- KKR-20261023-83 / -90 (HIT moderate): Reuters or AP carriage of the acknowledgment not directly confirmed
- KKR-20261023-109 / -118 (HIT moderate): Reuters or AP carriage not individually confirmed
- KKR-20261023-110 / -119 (HIT moderate): 2026-11-20 settle not directly retrieved
- KKR-20261024-27 / -36 (MISS moderate): SITE was not checked directly
- KKR-20261025-43 / -51 (HIT high): a CENTCOM statement was not separately checked
- KKR-20261026-15 (MISS moderate): Turns on whether an S-1/A counts as a Form S-1 filing
- KKR-20261027-10 (HIT moderate): EBU statement date not independently fetched
- KKR-20261031-06 (MISS moderate): none found Arms sales are not confirmed by Senate resolution
- KKR-20261103-18 / -25 (HIT high): none found Reuters carriage not separately checked
- KKR-20261104-11 (MISS moderate): Turns on whether restating an earlier confirmation counts
- KKR-20261105-14 (MISS moderate): Only green-level list retrieved
- KKR-20261107-08 (MISS moderate): Only green-level list retrieved
- KKR-20261108-01 / -14 (HIT moderate): Corroboration by two of Reuters, AP, AFP not individually confirmed
- KKR-20261109-09 (MISS high): 2026-11-10 settle not directly seen, but packet reference levels near 90
- KKR-20261112-09 (MISS moderate): Only green-level list retrieved
- KKR-20261113-07 (HIT moderate): Two independent wire services not individually confirmed
- KKR-20261114-05 (MISS moderate): 2026-11-20 settle not directly retrieved
- KKR-20261114-18 / -27 (HIT high): none found PlayStation Store listing not directly checked
- KKR-20261115-11 (HIT moderate): none found Second wire service inferred from Reuters citation
- KKR-20261116-08 (MISS moderate): Only green-level list retrieved

## Identity policy, 2026-11-28

The publish of 2026-11-28 stopped at the identity guard. 32 token(s) were withheld as [withheld] in 6 file(s) of this sitting by guard_fix_2026-11-28.py, using the guard's own hashes; the term list is hashed and never printed, and the pre-redaction copies stay in local custody. Files: docs/ledger.json (8 token(s); LF-sha e8fd412504d3d9d4 -> 9c9e54c092d54b3a); docs/ledger_full.html (4 token(s); LF-sha a284828bb74ccb5f -> 2e3e3f75a9716ce0); forecasts/LEDGER.md (4 token(s); LF-sha 720aba42ad83d4b9 -> 365eaedef8f8bb2a); forecasts/jury_A_2026-11-27.json (4 token(s); LF-sha d1c107d53ec6ef1b -> 2ca34d5a4759fde4); forecasts/ledger_full.html (4 token(s); LF-sha a284828bb74ccb5f -> 2e3e3f75a9716ce0); ledger.json (8 token(s); LF-sha e8fd412504d3d9d4 -> 9c9e54c092d54b3a).
