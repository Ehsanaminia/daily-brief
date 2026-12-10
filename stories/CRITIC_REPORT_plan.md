# Critic report: Stories plan (STORIES.md + stories/TOPICS.md), 7 Dec 2026

Critic: a fresh agent that did not write the plan. Read: STORIES.md, stories/TOPICS.md, stories/STATUS.md, CURRICULUM.md, CURRICULUM_v4.md (W7 to W17 lesson lists), SCHEDULE.csv, atlas/ATLAS_PLAN.md, atlas/ATLAS_SCHEDULE.csv, CRITIC.md, SOURCES.md, WRITER.md, AUTOMATION.md, build/make_feed.py, build/publish.py, .github/workflows/publish.yml, market-news-lab/data/prices.csv, TAUGHT.md, episodes 022/035/043 and story-001 to 003 (teasers only). Web checks where a source looked doubtful (links at the end).

Counts: **2 FAIL, 27 FIX**, the rest PASS.

## A. Sources (check 1)

| # | Item | Check and source | Result | Exact fix |
|---|---|---|---|---|
| 1 | S001 Petram; Gelderblom and Jonker | Petram, PhD thesis Univ. of Amsterdam 2011, English book Columbia UP 2014; Gelderblom and Jonker, "Completing a Financial Revolution...", *J. Econ. History* 64(3), 2004 | PASS | |
| 2 | S002 Amazon prospectus 1997, letters 1997/2000, 10-Ks | Exist (EDGAR; 2000 letter quotes Graham's voting/weighing machine) | PASS | |
| 3 | S003 Kahn and Milne 1977; FAJ 1976 interview; Berkshire 1995 letter | All exist. 1995 letter: Graham as Buffett's teacher and GEICO chairman (berkshirehathaway.com/letters/1995.html). The 1929 to 1932 losses need Graham's own account | FIX | Add to Main sources: "Graham, *Benjamin Graham: The Memoirs of the Dean of Wall Street* (McGraw-Hill, 1996)" |
| 4 | S004 Fed History "Oil Shock of 1973-74"; Hamilton NBER WP 16790 (2011) | Both exist as described | PASS | |
| 5 | S005 Toyota 20-F, "75 Years", Womack/Jones/Roos 1990 | Exist | PASS | |
| 6 | S006 BPL letters 1957 to 1970; Berkshire 2014 letter; Schroeder 2008 | Exist | PASS | |
| 7 | S007 Fed History essays; Volcker, *Keeping At It* (2018, with Christine Harper, PublicAffairs) | Exist | PASS | |
| 8 | S009 1989 letter "Mistakes of the First Twenty-five Years"; 2014 Munger letter; *Poor Charlie's Almanack* 2005/2023; USC 1994 talk | Exist (the 1989 section is Buffett's, not Munger's) | FIX | Notes rule: "1989 'Mistakes' section is Buffett's text; quote it as Buffett on the partnership with Munger" |
| 9 | S010 Fed History "Creation of the Bretton Woods System", "Nixon Ends Convertibility..."; Eichengreen | Exist | PASS | |
| 10 | S011 LEGO annual reports; Robertson with Breen 2013 | Exist | PASS | |
| 11 | S012 Bogle books, 1951 Princeton thesis | Exist | PASS | |
| 12 | S013 Bundesbank "Reichsbank data in Bundesbank time series" | Doubtful: the Bundesbank online time-series database does not cover the Reichsbank inflation years; the standard printed sources are the Bundesbank's 1976 volume and the 1925 Statistisches Reichsamt volume | FIX | Replace "Reichsbank data in Bundesbank time series" with "Deutsche Bundesbank (ed.), *Deutsches Geld- und Bankwesen in Zahlen 1876-1975* (1976); Statistisches Reichsamt, *Zahlen zur Geldentwertung in Deutschland 1914 bis 1923* (1925)" |
| 13 | S015 Templeton "maximum pessimism"; Templeton Growth Fund reports | The phrase is not in Templeton's own "16 Rules for Investment Success" (World Monitor 1993, reprinted by Franklin Templeton); it is sourced in L. Templeton and Phillips (2008). Early Templeton Growth Fund reports are not publicly archived | FIX | Main sources: "Templeton, '16 Rules for Investment Success' (*World Monitor*, 1993; Franklin Templeton reprint); L. Templeton and S. Phillips, *Investing the Templeton Way* (2008); Templeton Foundation biography". Delete "Templeton Growth Fund reports". Script: say the phrase is how Templeton's great-niece's book sums up his method, unless a primary Templeton text with the words is found |
| 14 | S016 ECB, Delors Report 1989, Maastricht 1992 | Exist | PASS | |
| 15 | S017 Nokia 20-F; Microsoft deal 2013 | Announced 3 Sep 2013, closed 25 Apr 2014 | PASS | |
| 16 | S018 "Chambers, Dimson and Foo, *Review of Finance* 2015" | Wrong journal: "Keynes the Stock Market Investor: A Quantitative Analysis", *Journal of Financial and Quantitative Analysis* 50(4), 2015, pp. 843-868. JEP 2013 Retrospectives paper correct | FIX | Replace with "Chambers, Dimson and Foo, 'Keynes the Stock Market Investor: A Quantitative Analysis', *J. Financial and Quantitative Analysis* 50(4), 2015" |
| 17 | S019 BoJ Okina, Shirakawa, Shiratsuka 2001 | Exists (*Monetary and Economic Studies* 19(S-1), Feb 2001) | PASS | |
| 18 | S019 "Nikkei 225 data (News Lab)" | **News Lab prices.csv has no Nikkei and starts 10 Oct 2025** (symbols: BRENT, BTC, DAX, DXY, EEM, ETH, EURUSD, GOLD, NDX, SPX, SX5E, US10Y, USDJPY). The plan's data source does not exist | FAIL | Replace with "Nikkei Inc. index data (indexes.nikkei.co.jp: close 38,915.87 on 29 Dec 1989), BoJ statistics". Also add to STORIES.md section 3: "Historical market numbers come from the official index provider, FRED or a central bank; News Lab prices.csv only covers recent data" |
| 19 | S020 Walton, *Made in America* (1992) | Exists | PASS | |
| 20 | S021 Swensen 2000/2009; Yale reports | Exist | PASS | |
| 21 | S022 Englund 1999 OREP | Exists (15(3)). Englund dates the crisis 1990 to 1993 | FIX | Title: "Sweden in the early 1990s: a banking crisis and the 'bad bank'" |
| 22 | S023 Kroc 1977 | Exists | PASS | |
| 23 | S024 Lynch 1989, 1993 | Exist | PASS | |
| 24 | S025 IMF 2000; Radelet and Sachs BPEA 1998; BIS AR 1998 | IMF Issues Brief, June 2000 (imf.org/external/np/exr/ib/2000/062300.htm); BPEA 1998:1 | PASS | |
| 25 | S027 Soros sources | Exist, but *Alchemy* (1987) predates 1992; Soros's own account of Black Wednesday is in *Soros on Soros* (1995) | FIX | Add "Soros, *Soros on Soros* (1995)". Rule line: "No politics, philanthropy or conspiracy material; the reported profit said 'as reported by'" |
| 26 | S028 FCIC 2011; Fed History; Bernanke 2015 | Exist | PASS | |
| 27 | S029 KPMG special audit 2020; Bundestag inquiry 2021 | KPMG report 28 Apr 2020; 3rd Untersuchungsausschuss final report June 2021 | PASS | |
| 28 | S030 Slack 2004 | Exists (Ecco). The NYT obituary is a news article: CURRICULUM.md section 4 says news articles are never the source of a fact | FIX | Replace "New York Times obituary 1916" with "court records of the Howland will case (Robinson v. Mandell, 1868); Slack's endnotes for each fact" |
| 29 | S033 Markowitz 1952; Nobel autobiography | Exist; Markowitz died 22 June 2023 | PASS | |
| 30 | S036 Thorp books | Exist. "the first quant fund" is a disputed claim (Princeton Newport, 1969; others claim earlier) | FIX | Title: "Edward Thorp: from blackjack to one of the first quant funds" |
| 31 | S037 FOMC 3 and 15 Mar 2020; ECB PEPP 18 Mar; FSB Holistic Review (Nov 2020) | Exist | PASS (scope: see C6) | |
| 32 | S038 Kodak Chapter 11 2012, exit 2013 | Correct (19 Jan 2012; Sep 2013) | PASS | |
| 33 | S039 Zuckerman 2019; MIT 2010; Numberphile 2015 | MIT talk "Mathematics, Common Sense, and Good Luck" (Dec 2010) exists | PASS | |
| 34 | S041 House T&I final report Sep 2020; "NTSB documents" | Report correct. The crashes were investigated by Indonesia's KNKT and Ethiopia's EAIB (NTSB only accredited). Criminal case dismissed by the court on 6 Nov 2025 at DOJ's request | FIX | Main sources: "Boeing 10-Ks; House T&I final report (Sep 2020); KNKT final report on Lion Air 610 (Oct 2019); Ethiopian AIB final report on ET302 (Dec 2022); FAA return-to-service order (Nov 2020); court records on the DOJ case (dismissed Nov 2025), 'as of' date" |
| 35 | S042 Siebert, *Changing the Rules* (2002); NYT obituary 2013 | Memoir exists; NYT obituary is a news article (same rule as #28) | FIX | Replace "New York Times obituary 2013" with "NYSE records/history page (seat bought 28 Dec 1967); Siebert's 1999 or later SEC filings for Muriel Siebert & Co." |
| 36 | S043 Commission on Gas and Heat (Oct 2022) | Interim report 10 Oct, final 31 Oct 2022 | PASS | |
| 37 | S045 Oaktree memos, Marks books | Exist | PASS | |
| 38 | S046 "BoE Financial Stability Reports (Oct and Nov/Dec 2022)" | **No Oct or Nov 2022 FSR exists**: 2022 FSRs are July and December; October has the FPC Summary and Record. Staff paper: Pinter, "An anatomy of the 2022 gilt market crisis", BoE SWP No. 1,019 (2023) | FIX (topic replaced in C5; keep for the reserve list) | "BoE Financial Stability Report (Dec 2022); FPC Summary and Record (Oct 2022); BoE market notice 28 Sep 2022; Pinter, BoE Staff Working Paper No. 1,019 (2023)" |
| 39 | S048 BlackRock-BGI 2009; Fink letters | Exist (announced June 2009) | PASS | |
| 40 | SOURCES.md tiers vs Stories sources | SOURCES.md has no tier for biographies, memoirs, company filings or newspapers; STORIES.md says "SOURCES.md tiers" | FIX | Add to STORIES.md section 3 after "Every fact has a source": "Tiers for Stories: tier 1 = filings, official records, central bank and statistics pages, court records; tier 2 = peer-reviewed papers, university-press or serious biographies, the person's own books and letters (said as 'he wrote'); newspapers and obituaries only to corroborate, never the only source (CURRICULUM.md section 4)." |
| 41 | Pre-EDGAR company milestones | SEC filings start about 1993 to 1996; founding years of Kodak, Nintendo, Toyota, Maersk, LEGO, Nokia need other sources | FIX | STORIES.md section 4, company stories, add: "Years before the company's first filing come from its official history or archive or a serious history, labelled as such in the table." |

## B. Facts in titles and notes (check 2)

| # | Item | Check | Result | Exact fix |
|---|---|---|---|---|
| 42 | CPI peak 9.1% June 2022; HICP peak 10.6% Oct 2022 | BLS CPI-U 12-month 9.1% (June 2022); Eurostat euro area HICP 10.6% (Oct 2022, flash 10.7) | PASS | Notes: say "final figure; flash was 10.7%" |
| 43 | Draghi 26 July 2012; OMT 6 Sep 2012 | Correct | PASS | |
| 44 | Simons died 2024 (not on living list) | 10 May 2024 | PASS | |
| 45 | Siebert first woman with NYSE seat, 1967 | 28 Dec 1967 | PASS | |
| 46 | Nokia/Microsoft 2013 | Correct | PASS | |
| 47 | Templeton "maximum pessimism" | See #13 | FIX | as #13 |
| 48 | Living people list "as of Dec 2026" | Cannot be confirmed from here for Dec 2026; Buffett's role changed (Greg Abel CEO from 1 Jan 2026, Buffett chairman) | FIX | TOPICS.md rule line: "Living people (check on the writing day: Buffett, Soros, Lynch, Thorp, Marks, Fink) ... Buffett: chairman, no longer CEO since 1 Jan 2026, said 'as of' the date." |

## C. Overlap (check 3; grep of CURRICULUM.md, CURRICULUM_v4.md, ATLAS_PLAN.md, ATLAS_SCHEDULE.csv)
No company story uses a series lesson's company: Amazon, Toyota, Nintendo, LEGO, BioNTech, Nokia, Walmart, McDonald's, BMW, Costco, Kodak, Boeing, Visa and Maersk have no hits. The TOPICS.md overlap claim checked only the series, not the main course or Atlas stories:

| # | Item | Check | Result | Exact fix |
|---|---|---|---|---|
| 49 | S034 "a money market fund breaks the buck" (21 Jan) | W14 #5 "Money market funds (2008 'breaking the buck')" plays Wed 20 Jan (SCHEDULE.csv), the day before; ATLAS_PLAN.md names Reserve Primary 2008 as the story of the Money market funds card (3 Feb 2027). STORIES.md S4: no angle an Atlas card already owns | FAIL | Replace row: "Thu 21 Jan \| S034 \| E12 \| 1930 to 1933: bank runs and the Great Depression \| W9 #3 banks; W14 #7 bank deposits and funding \| Federal Reserve History, 'Banking Panics of 1930-31' and 'Banking Panics of 1931-33'; Friedman and Schwartz, *A Monetary History of the United States, 1867-1960* (Princeton UP/NBER, 1963); Bernanke, 'Nonmonetary Effects of the Financial Crisis in the Propagation of the Great Depression', *AER* 73(3), 1983" |
| 50 | S046 UK gilt crisis (4 Feb) | ATLAS_PLAN.md: "UK LDI 2022 (Pension buy-ins)" is that card's story; W22 #2 LDI. Without LDI the gilt story is hollow | FIX | Replace row: "Thu 4 Feb \| S046 \| E16 \| 1994: the year the bond market crashed \| W16 #5 price and yield; W17 #4 duration (same day) \| FOMC statement and transcripts, 4 Feb 1994; Borio and McCauley, 'The anatomy of the bond market turbulence of 1994', BIS Working Paper 32 (1995); Borio and McCauley, BIS Economic Papers No. 45 (1996)". Rule: Orange County and Procter and Gamble stay with their Atlas cards (one line each at most). Move "UK gilt crisis 2022" to the reserve list with the note "only after the Pension buy-ins card, or told from the BoE side with the LDI card's agreement" |
| 51 | S029 Wirecard | Main course W11 #4 "Earnings quality and red flags (Enron, Wirecard)" (6 Jan) | FIX | TOPICS.md overlap line: "...or an Atlas card. Wirecard is also the W11 #4 case: S029 points back to it and tells the timeline and the people, not the red-flag checklist." |
| 52 | S035 Sony | DC-16 Joint ventures: Sony Ericsson (2001 to 2012), not yet played | FIX | Add to row: "(Sony Ericsson left to DC-16: one line at most)" |
| 53 | S028 2008 | W41 #4 2008, W44 #7, OD-07 LBIE, RI-20 AIG | FIX | Add to row: "economy side only (houses, banks, Fed and Treasury); AIG left to RI-20, LBIE client assets to OD-07" |
| 54 | S037 March 2020 | W41 #5 dash for cash; OD-23 Treasury market March 2020; W14 #5 MMFs March 2020; the FSB review is mainly about that market angle | FIX | Add to row: "economy side: lockdowns, output, jobs, fiscal and central bank rescue; the Treasury-market and money-fund mechanics are left to W41 #5 and OD-23" |
| 55 | S006 Buffett, S009 Munger vs RI-02 (Berkshire insurance float, 6 Jan) | Float is RI-02's real example | FIX | Add to S006 and S009 rows: "(the insurance float is left to RI-02)" |
| 56 | S048 Fink vs OD-12 and W54b (Aladdin) | Aladdin is a series and main-course case | FIX | Add to row: "(Aladdin left to OD-12 and W54b; one line at most)" |
| 57 | Sector mechanics risk: Toyota, BMW (SP-08 24 Jan, SP-20); BioNTech (SP-09 27 Jan); Walmart, Costco (SP-05 17 Jan, SP-17) | Same sectors, different companies | PASS | Rule in STORIES.md section 4 covers it; BMW (12 Jan) and BioNTech (29 Dec) play before their SP lesson, so they must not teach order books, operating leverage, trial phases or patent cliffs |

## D. Course alignment (check 4; SCHEDULE.csv; Story plays last each day)

| # | Item | Check | Result | Exact fix |
|---|---|---|---|---|
| 58 | S001 (Mon 14 Dec) link "W7 #1, #6" | W7 #6 short selling plays Tue 15 Dec | FIX | Course link: "W7 #1 (13 Dec)" |
| 59 | S012 Bogle (Sat 26 Dec) link "W9 #5 funds (28 Dec: tell funds in one plain line)" | W9 #5 plays 28 Dec: a forward link, against STORIES.md section 3 | FIX | Swap S012 and S033: "Sat 26 Dec \| S012 \| P04 \| Harry Markowitz: the man who priced diversification \| ep 035 frontier \| (sources as S033)" and "Wed 20 Jan \| S033 \| P11 \| John Bogle and the first index fund (1975 to 1976) \| W9 #5 funds; ep 035 \| (sources as S012)". Update the "after Pxx" chain and the teasers of S011, S014-row neighbours, S032 |
| 60 | S031 euro crisis (Mon 18 Jan) link "W14 money markets" | A sovereign-bond story; W16 #4 government bond markets and #5 price and yield play Sat 30 Jan | FIX | Swap S031 and S043: "Mon 18 Jan \| S031 \| E11 \| Germany's energy shock, 2022 \| W8 #1 supply and demand, #4 inflation \| (sources as S043)" and "Mon 1 Feb \| S043 \| E15 \| The euro crisis and 'whatever it takes', 2010 to 2012 \| W16 #4 government bond markets, #5 price and yield \| (sources as S031)" |
| 61 | S037 link "W15" | No W15 lesson fits | FIX | "W8 #5 central banks, #6 QE, #7 fiscal policy; W14 #5 money market funds" |
| 62 | S044 Visa link "W17 bonds II" | Unrelated | FIX | "FI-01 business models (5 Dec); W12 #1 company forms" |
| 63 | S036 Thorp link "W15 derivatives I" (W15 #1 played 23 Jan) | Warrants and options come in W19 | PASS | Note: explain a warrant in one plain line; no option pricing |
| 64 | All other links | Checked against SCHEDULE.csv: played on or before the date | PASS | |
| 65 | Drift | Links are written up to 7 days ahead from an estimate (SCHEDULE.csv) | FIX | STORIES.md section 6 step 2 add: "Course links: only lessons already played on the writing day (STATUS.md), or due by the story's date with no buffer in between; otherwise point back to an older lesson." |

## E. Balance and fit (check 5)

| # | Item | Check | Result | Exact fix |
|---|---|---|---|---|
| 66 | Mix | 16/16/16; good spread (crises, central banks, allocators, quants, value, macro). Missing an obvious banking-panic story: fixed by #49 | PASS | |
| 67 | S030 Hetty Green: gossip risk | Most of her popular image is anecdote (the miser legends, her son's leg); Slack is the only full biography | FIX | Add to row: "Legends are said as legends ('the story told about her is...') with Slack's view of whether it is true; the focus is her investing (bonds, railroads, lending in the 1907 panic)" |
| 68 | S039 Simons: thin published sources | Renaissance returns are not public; already "as reported" | PASS | |
| 69 | S027 Soros: gossip/political risk | See #25 | FIX | as #25 |
| 70 | S029 Wirecard: invented reasons and living people | Annual-report numbers were false; Braun's Munich trial is ongoing (as of the last check), Marsalek a fugitive | FIX | Add to row: "Reported figures are said as 'reported, later found false'; no year-by-year table of fake numbers as fact. People not convicted: 'accused', 'denies the charges', as of the date." |
| 71 | Listed-company portraits | Buffett (Berkshire) and Fink (BlackRock) are portraits of listed companies' leaders; the "not a view on its shares" line is only for company stories | FIX | STORIES.md section 2 item 6: "...and for listed companies, or a portrait of a listed company's leader, 'This is a story about a company, not a view on its shares today.'" |
| 72 | Invented reasons risk: S019 Japan, S007 Volcker, S040 | Economists still disagree on causes | PASS | Section 4 "what economists still disagree about" covers it |

## F. Rules, writer, feed, length (check 6)

| # | Item | Check | Result | Exact fix |
|---|---|---|---|---|
| 73 | TOPICS.md last line "candidates in STORIES.md section 7" | Reserves are in section 8 | FIX | "...candidates in STORIES.md section 8." |
| 74 | Rules vs CRITIC.md/project rules | Plain English, mechanisms, no invented reason, "as of", no advice, privacy: consistent | PASS | |
| 75 | Feed hide-until-date | make_feed.py skips `date > TODAY` (Berlin); WRITER.md: the writer runs every day and pushes about 01:30 Berlin, so the feed is rebuilt after midnight. (AUTOMATION.md still says Mon to Fri: stale.) Section 5 reasoning holds | PASS | Optional wording: "...the nightly writer pushes after midnight every day (WRITER.md)." |
| 76 | **Saturday 10:00 push and backup voices** | publish.py `last_resort()` is true from 04:40 to 11:59 Berlin. A Saturday 10:00 writer push lands in that window: if Andrew refuses, stories a week ahead are built with Ava or Piper and never rebuilt, against Ehsan's "backup voices only as last resort" (29 Nov) | FIX | Either move the writer: section 6 "every **Saturday at 13:00 Berlin**", or in build/publish.py, function build(): `for engine, voice, tries in (BACKUPS if last_resort() and meta["date"] <= today_berlin() else [("edge", ANDREW, "15")]):` with `today_berlin()` returning the Berlin date in ISO format |
| 77 | Weekly writer load | Six researched stories plus six critic rounds (up to 2 each) in one session | FIX | Section 6 step 2 add: "Write and critic the six stories in parallel (one agent per story); if the run ends early, the unfinished stories are written on Sunday." |
| 78 | First run before S004 | S004 is Thu 17 Dec; the only Saturday before it is 12 Dec | FIX | STATUS.md "Next" line: "...needs Ehsan's yes by Fri 11 Dec for the first run on Sat 12 Dec; otherwise S004 to S006 are written by hand." |
| 79 | Length | Measured rate in eps 040 to 044: about 176 words a minute. 1,600 to 1,850 words = about 9 to 10.5 min of speech, plus `[pause 60]` and pauses = about 10.5 to 12 min | FIX | Section 2 header: "Episode shape (about 10 to 12 minutes: 1,600 to 1,850 spoken words at +12%, plus the 60-second pause)" |
| 80 | Teasers after a swap | A swapped or reserve topic breaks the teaser already published the day before | FIX | Section 6 step 3 add: "If a story is swapped after the previous story is published, the swap must keep the same story type and topic area, or the previous story's teaser is re-recorded before its date." |

## Not proven objections (they change nothing)
- BMW 1959 rescue: Herbert Quandt's family history (the 2011 family-commissioned study on the Nazi era) may come up; a fair story should say so in one line with the study as the source, or keep strictly to 1959 onward.
- Two Japanese consumer-electronics/gaming stories (Nintendo, Sony) and two car makers (Toyota, BMW) in 8 weeks: a little narrow; Samsung or Airbus from the reserves could replace one later.
- Released MP3s are visible on GitHub Releases a week before the feed shows them; harmless, but not "hidden".
- GitHub scheduled runs are unreliable (publish.py comment); the hide-until-date design depends on the daily writer push. If a writer night fails, the story appears late. A dedicated cron near 05:00 Berlin would remove the dependency.
- CPI 9.1% is the US CPI-U year-on-year, not seasonally adjusted; fine if notes say so.

## Web sources used
- Chambers, Dimson and Foo, JFQA 2015: https://ideas.repec.org/a/cup/jfinqa/v50y2015i04p843-868_00.html
- BoE FSR 2022 (July, December only): https://www.bankofengland.co.uk/financial-stability-report/2022/december-2022 ; FPC Record Oct 2022: https://www.bankofengland.co.uk/financial-policy-summary-and-record/2022/october-2022
- Pinter, BoE SWP 1,019: https://www.bankofengland.co.uk/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis
- Templeton 16 rules: https://www.franklintempleton.com/forms-literature/download/TL-R16
- Simons MIT 2010: https://news.mit.edu/2010/simons-deliver-school-science-colloquium
- Berkshire 1995 letter: https://berkshirehathaway.com/letters/1995.html
- Boeing case dismissed Nov 2025: https://www.npr.org/2025/11/07/nx-s1-5601593/boeing-737-max-crashes
- Fed History banking panics: https://www.federalreservehistory.org/essays/banking-panics-1930-31
- BIS 1994 bond turbulence: https://www.bis.org/publ/work32.htm ; https://www.bis.org/publ/econ45.htm
- IMF 2000 brief: https://www.imf.org/external/np/exr/ib/2000/062300.HTM

**Overall: FAIL as it stands (2 FAIL: #18 Nikkei data source, #49 S034 overlap with W14 #5 and the Atlas card; 27 FIX). With the exact fixes above the plan should pass; the writer should check the critic's evidence before changing anything.**

## Round 2 (10 Dec 2026)
Critic round 2: fresh agent, re-checked only the round-1 FIX/FAIL items in stories/TOPICS.md, STORIES.md and stories/STATUS.md, plus the lines changed for them. Course dates checked against SCHEDULE.csv (W14 #7 Thu 21 Jan; W16 #4-#5 Sat 30 Jan; W17 #4 Thu 4 Feb); publish.py `last_resort()` window 04:40-11:59 Berlin.

| # | Round-1 item | Now | Result | Fix if any |
|---|---|---|---|---|
| 3 | S003 add Graham's memoirs | Added to S003 row | PASS | — |
| 8 | S009 1989 "Mistakes" is Buffett's text | Rule added to S009 row | PASS | — |
| 12 | S013 Bundesbank time series | Replaced with the 1976 Bundesbank volume and the 1925 Statistisches Reichsamt volume | PASS | — |
| 13, 47 | S015 "maximum pessimism" sources | 16 Rules (1993), L. Templeton and Phillips (2008), Foundation biography; fund reports deleted; phrase-attribution rule added | PASS | — |
| 16 | S018 wrong journal | JFQA 50(4), 2015 | PASS | — |
| 18 | FAIL: S019 Nikkei from News Lab | "Nikkei Inc. index data (peak close 29 Dec 1989); BoJ statistics"; STORIES.md s.3 rule on historical market numbers added | PASS | — |
| 21 | S022 title dates | "Sweden in the early 1990s: a banking crisis and the 'bad bank'" | PASS | — |
| 25, 69 | S027 Soros sources and rule line | *Soros on Soros* (1995) and the no-politics / "as reported by" line added | PASS | — |
| 28 | S030 NYT obituary | Replaced by Howland will case records and Slack's endnotes | PASS | — |
| 30 | S036 "the first quant fund" | "one of the first quant funds" | PASS | — |
| 34 | S041 NTSB documents | KNKT, Ethiopian AIB, FAA order, court records "as of" | PASS | — |
| 35 | S042 NYT obituary | NYSE history (seat 28 Dec 1967), SEC filings | PASS | — |
| 38 | Gilt crisis sources kept for the reserve list | S046 replaced; TOPICS.md last line says gilt crisis and "breaks the buck" are reserves only after their Atlas cards. But neither appears in STORIES.md section 8 (the reserve list the writer reads), and the corrected BoE sources are nowhere | FIX | STORIES.md section 8, Economy, add: "UK gilt crisis 2022 (only after the Pension buy-ins Atlas card; BoE Financial Stability Report Dec 2022, FPC Summary and Record Oct 2022, BoE market notice 28 Sep 2022, Pinter BoE Staff Working Paper No. 1,019, 2023); a money market fund breaks the buck, 2008 (only after the Money market funds Atlas card, 3 Feb 2027)." |
| 40 | Tiers for Stories | STORIES.md s.3 tier line added | PASS | — |
| 41 | Pre-filing company years | STORIES.md s.4 line added | PASS | — |
| 48 | Living people, Buffett's role | Rule line updated (chairman, no longer CEO since 1 Jan 2026, "as of") | PASS | — |
| 49 | FAIL: S034 breaks the buck overlap | S034 now "1930 to 1933: bank runs and the Great Depression", sources as proposed; link "W9 #3 banks; W14 money markets" (W14 #7 plays the same day, before the story) | PASS | — |
| 50 | S046 gilt crisis vs LDI card | S046 now "1994: the year the bond market crashed", FOMC 4 Feb 1994 and BIS WP 32; Orange County / P&G rule added; link W16 price and yield, W17 duration (W17 #4 same day). New inconsistency: STORIES.md section 8 still lists "the 1994 bond massacre" as a reserve, so it could be scheduled twice | FIX | STORIES.md section 8: delete "the 1994 bond massacre; " from the Economy list (now S046). |
| 51 | S029 vs W11 #4 | Overlap line in TOPICS.md header added | PASS | — |
| 52 | S035 Sony Ericsson | "(Sony Ericsson left to DC-16: one line at most)" | PASS | — |
| 53 | S028 2008 scope | Economy-side line added | PASS | — |
| 54 | S037 March 2020 scope | Economy-side line added | PASS | — |
| 55 | Float left to RI-02 | Added to S006 and S009 | PASS | — |
| 56 | S048 Aladdin | Added | PASS | — |
| 58 | S001 link | "W7 #1 (13 Dec)" | PASS | (S001 notes.md header still lists W7 #4, #6, #7; not spoken) |
| 59 | S012 Bogle forward link | Swapped: S012 Markowitz Sat 26 Dec (ep 035); S033 Bogle Wed 20 Jan (W9 #5, 28 Dec). "after Pxx" chain still consistent; no teaser written yet for S011 | PASS | — |
| 60 | S031 euro crisis link | Swapped: S031 energy shock Mon 18 Jan (W8 #1, #4); S043 euro crisis Mon 1 Feb (W16 #4-#5 played 30 Jan) | PASS | — |
| 61 | S037 link | W8 #5-#7; W14 money markets | PASS | — |
| 62 | S044 link | FI-01; W12 corporate finance | PASS | — |
| 65 | Course-link drift rule | STORIES.md s.6 step 2 line added | PASS | — |
| 67 | S030 legends | Rule added to the row | PASS | — |
| 70 | S029 reported figures, accused people | Rule added to the row | PASS | — |
| 71 | Listed-company leader portraits | STORIES.md s.2 item 6 updated | PASS | — |
| 73 | "section 7" | "section 8" | PASS | — |
| 76 | Saturday 10:00 vs backup voices | Writer moved to Saturday 13:00 Berlin, outside 04:40-11:59 | PASS | — |
| 77 | Weekly writer load | Parallel line added. New gap: "the unfinished stories are written on Sunday" has no time, so a Sunday-morning push could fall in the 04:40-11:59 backup-voice window and reopen #76 | FIX | STORIES.md s.6 step 2: "...if the run ends early, the unfinished stories are written on Sunday after 12:00 Berlin." |
| 78 | First run before S004 | stories/STATUS.md "Next" line updated | PASS | — |
| 79 | Length header | "about 10 to 12 minutes: 1,600 to 1,850 spoken words at +12%, plus the 60-second pause" | PASS | — |
| 80 | Teasers after a swap | STORIES.md s.6 step 3 line added | PASS | — |

Round 2 overall: FIX (3)
