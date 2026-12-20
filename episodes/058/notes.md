# Ep 058 notes (Sat 12 Dec 2026, slot C, OD-04 On the Desk: Choosing a broker, level 1)

Curriculum: CURRICULUM.md s10, OD-04 "Choosing a broker: costs, market access, custody, safety, regulation"; real example "BaFin's consumer guidance; German investor compensation scheme (EdW)". Saturday C rotation = SP (closed until W11) -> next open series in order FI, OD: FI-02 is a consultant's case (Tuesday only, series lessons in order) -> OD. OD this week (Mon 7 to Sun 13 Dec): OD-02 (Thu 10), OD-03 (Fri 11), OD-04 (today) = 3 of 3 (cap reached; no more OD until Mon 14 Dec). Gate: level 1 open. Style: three ideas, everyday picture + two round-number examples each, checkpoints, recap (Ehsan 6 Dec). No broker named or recommended (CURRICULUM s10: "never which one to pick"). No personal data. Link to A (ep 056) in the dated opening only.
fund-manager (tier 4): docs/curriculum.md and docs/plan.md have no broker-choice lesson (checked 12 Dec 2026); not used.
No forward links: payment for order flow (OD-06) and settlement (OD-08) deliberately not taught or named.

## Primer (all FULL earlier)
- Bid, ask, spread as the price of trading immediately: TAUGHT row 199 (ep 032 FULL; reviewed 048, 052).
- Same share on several venues with different prices: row 198 (ep 032 FULL; 050 lesson).
- Credit risk: row 31 (ep 003 FULL; 016 re-taught; 026 credit spread).
- Broker: defined today in one paragraph (firm that takes the order, sends it to a market, keeps the account) - LIGHT, not quizzed.

## Idea one: full cost
- BaFin, "The promises neo-brokers make – and the ones they keep" (BaFinJournal consumer article, 22 Jul 2021, https://www.bafin.de/ref/19619974, read 12 Dec 2026): "even these brokerage services are not free of charge"; customers pay indirectly through market makers' prices/spreads; neo-brokers often offer few trading venues and may lack limit and stop orders; tips: compare bid and ask across venues, use limit orders. Spoken: "trading there is not free of charge, because you pay through the prices you get." (Payment for order flow, also in that article, is not spoken: it is OD-06 and has been banned EU-wide from 30 Jun 2026, MiFIR Art. 39a, per CURRICULUM.md.)
- Four parts of the full cost (order fee, spread/venue, currency conversion margin, custody/account fee): standard cost categories; consistent with the MiFID II ex-ante cost disclosure (Delegated Regulation (EU) 2017/565, Art. 50 and Annex II: one-off charges, transaction costs, ongoing charges, incl. currency conversion costs).
- "Costs are certain, returns are not": TAUGHT row 44 (ep 004, LIGHT) - stated, not quizzed.
- Fees compound in reverse: TAUGHT row 56 (LIGHT, ep 006) -> today def + mechanism ("every euro paid in fees never grows again") + two examples -> FULL ep058.
- Example 1: 1 euro fee on 100 euros = 1% of each purchase (1/100). Illustrative. Some brokers offer fee-free savings plans: generally true in the German market as of Dec 2026 (no broker named).
- Example 2: 0.2% custody fee for 30 years: pot factor 0.998^30 = 0.9417 -> about 5.8% smaller -> spoken "about six percent smaller" (same gross return assumed; the fee taken each year from the whole pot). Calculation only here.

## Idea two: custody and protection (all "as of 12 Dec 2026")
- Custody definition: our plain wording (safekeeping and administration of securities for clients; German "Depotgeschäft", KWG § 1 (1) sentence 2 no. 5).
- BaFin consumer page "Einlagensicherung und Anlegerentschädigung" (https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/geldanlage/einlagensicherung-anlegerentschaedigung/einlagensicherung-anlegerentschaedigung_node.html, read 12 Dec 2026, page undated): securities "sind aber Eigentum der Kundinnen und Kunden und werden von der Bank oder dem Wertpapierhandelsunternehmen verwahrt"; in insolvency the customer can demand their return "sofern die Papiere nicht als Kreditsicherheit dienen" (-> spoken pledge warning); deposit guarantee "maximal 100.000 Euro pro Kundin bzw. Kunde", per bank, regardless of number of accounts; investor compensation "sichert 90 Prozent Ihrer Forderungen aus Wertpapiergeschäften, maximal jedoch 20.000 Euro" (funds in euro or an EU currency); "Verluste oder entgangene Gewinne durch eine fehlerhafte Anlagestrategie werden nicht ersetzt."
- Law, separation: WpHG § 84 (https://www.gesetze-im-internet.de/wphg/__84.html): client money "unverzüglich getrennt von den Geldern des Unternehmens ... auf Treuhandkonten" (Abs. 2); for financial instruments "geeignete Vorkehrungen ... um die Eigentumsrechte der Kunden an diesen Finanzinstrumenten zu schützen", incl. in insolvency (Abs. 4). Ownership in collective custody: Depotgesetz (DepotG) § 6 (co-ownership of the collective holding, https://www.gesetze-im-internet.de/depotg/__6.html); in insolvency the owner's right of separation: Insolvenzordnung § 47 (Aussonderung, https://www.gesetze-im-internet.de/inso_1999/__47.html). Spoken in plain words only ("German law requires firms to keep ... separate ... and to protect clients' ownership even if the firm becomes insolvent"; "not part of what its creditors share out").
- Waiting time, no cover for price falls while waiting: Hanseatic Bank explainer "Anlegerentschädigung: Was ist die EdW" (hanseaticbank.de/klarmacher, read 12 Dec 2026; tier 3 explainer, used only together with BaFin's "nicht ersetzt" line and AnlEntG § 4 scope "Verbindlichkeiten aus Wertpapiergeschäften").
- Deposit guarantee 100,000 euros: Einlagensicherungsgesetz (EinSiG) § 8 (1); BaFin page above.
- EdW: Entschädigungseinrichtung der Wertpapierhandelsunternehmen, the statutory investor compensation scheme for German securities firms (Wertpapierinstitute) not in a bank scheme. Anlegerentschädigungsgesetz (AnlEntG) § 4 (2) (https://www.gesetze-im-internet.de/eaeg/__4.html, read 12 Dec 2026): claim limited to "90 Prozent der Verbindlichkeiten aus Wertpapiergeschäften und den Gegenwert von 20 000 Euro"; § 4 (4): one cap per creditor per institution, regardless of number of accounts. Spoken "If such a firm cannot return the money or securities it owes you, the scheme pays ninety percent of your claim, up to twenty thousand euros."
- Cash at a securities firm held in trust accounts at banks: WpHG § 84 (2) above.
- Example 1: shares 50,000 + cash 5,000 at a bank broker: shares are property (BaFin page), cash a deposit within 100,000 (EinSiG § 8). Illustrative, made up.
- Example 2: shares fall 20% - not covered (BaFin page: strategy losses not replaced; AnlEntG covers only liabilities of the firm).

## Idea three: checks
- BaFin company database (Unternehmensdatenbank, https://portal.mvp.bafin.de/database/InstInfo/; BaFin page "Databases of institutions, prospectuses etc.", https://www.bafin.de/EN/verbraucherinnen-verbraucher/hilfe-kontakt/datenbanken-institute-prospekte/datenbanken-institute-prospekte_node_en.html, read 12 Dec 2026): shows "which banks, insurance companies and financial service providers hold authorisation" and firms that "have filed a notification or have established a representative office in Germany" (= EU firms passporting into Germany). Free.
- Home-country safety nets: Deposit Guarantee Schemes Directive 2014/49/EU Art. 14 (1) (depositors at branches covered by the home member state's scheme); Investor Compensation Schemes Directive 97/9/EC Art. 7 (1) (branches of investment firms covered by the home member state's scheme). BaFin page above: EEA states all protect deposits up to 100,000, "Da die Absicherungsregeln von den deutschen Vorgaben abweichen können" ask the relevant scheme. Spoken "usually come from the country where the firm or bank holding your money is licensed, and the rules can differ."
- Xetra = Deutsche Börse's electronic trading venue (ep 032). Limit order: plain definition today (LIGHT, not quizzed); BaFin article tip on limit orders.
- Taxes: German custodians/paying agents withhold the flat tax on capital income (Kapitalertragsteuer, EStG § 43 and § 44 (1) "auszahlende Stelle" = domestic institution); with a foreign broker the investor generally declares capital income in the tax return (EStG § 32d (3)). Spoken "usually ... often": LIGHT, not quizzed.
- Balance (branch banks vs app brokers): general description, no names; BaFin article on neo-brokers' limited venues and order types.
- Examples 1 and 2: illustrative, made up.

## Questions (CRITIC check 6)
| Question | Concepts | Grade |
|---|---|---|
| Interview: broker goes bust, shares and cash | custody/segregation (FULL today), deposit guarantee + EdW (FULL today), home-country scheme (FULL today, idea three: def + why + example 2) | FULL ep058 |
| Q1 zero order fee, two other costs | full cost of a broker (FULL today); spread row 199 FULL ep032, in primer | FULL |
| Q2 0.2% over 30 years | fees compound in reverse (FULL today; row 56 upgraded) | FULL ep058 |
| Q3 shares in custody when broker fails | custody/segregation (FULL today) | FULL ep058 |
| Q4 older: one venue costs more | venues and spread (rows 198, 199, FULL ep032; older than 4 eps -> one-sentence cue in the question; also today's primer and idea three example 1) | FULL |
Teaser: ep 059 = Saturday D review of the week (STATUS.md next episodes).

## Numbers per sentence
Checked: no spoken sentence has more than two numbers (the EdW limits and their "as of" date are split into two sentences).

## Critic round 1 response (12 Dec)
Both FIX accepted and applied (critic's exact text).
- WpHG § 84 Abs. 3a (gesetze-im-internet.de): Abs. 1 to 3 (incl. client money in trust accounts) do not apply to client money that firms with a deposit licence hold as deposits. So only securities are said to be kept separate; cash is covered at L47 (deposit = claim on the bank; deposit guarantee; EdW for securities firms).
- Fee drag: 1 − 0.998^30 = 5.83% for a sum invested once ("about six percent"). Monthly plan over 30 years: about 3 to 4 percent smaller (2.95% at 0% gross, 3.6% at 5%, 3.9% at 7%), not spoken.

## Changed lines for round 2
- L27: Second example. A custody fee of a fifth of a percent a year sounds tiny. On a sum invested once, over thirty years, it leaves the pot about six percent smaller than with no fee. Add currency margins, and the small numbers stack up.
- L43: Shares in a securities account work like the coat. Custody means a firm holds and keeps safe the securities that belong to its clients. In Germany, BaFin's consumer page on deposit protection says it plainly: securities in a custody account are the property of the customers, and the bank or securities firm only keeps them. German law requires firms to keep clients' securities separate from their own, and to protect clients' ownership even if the firm goes bust. So if a broker fails, your shares are not part of what its creditors share out. You can ask for them back, or have them moved to another broker.
- L85: Interview corner. A real question for operations, wealth management and client roles: "A client's broker goes bust. What happens to the client's shares and cash?"
- L107: Because costs compound in reverse: each euro paid in fees stops growing. On a sum invested once, the pot ends about six percent smaller.
