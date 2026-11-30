# 01 - Listing audit and diagnosis: traffic or conversion?

Written 30 Nov 2026 (overnight run). I only read public pages. I did not sign in, post, message anyone or buy anything. Competitor material is summarised, not copied.

**Limits of this audit (read first)**
- The search tool is **not Google**. It returns titles and URLs only, from its own index. "Who ranks" below means what that tool returned. It is a rough stand-in for Google, not a copy of it. Check the top queries by hand in a private Google window.
- I could not see any analytics (Gumroad views, Cloudflare visits, Search Console). The only way to measure conversion directly is the owner's Gumroad dashboard (Analytics: views vs sales per product). The verdict below is drawn from visibility evidence plus listing quality.
- **Blocked:** edge4exams.com (home, /cmfas-m9/, /sci-cgi/). The fetch permission request timed out, so I used the local repo copy in `site/` for context only. **All of Carousell** was blocked too: search pages and seller profiles either went unanswered or failed at the site. A direct fetch to Gumroad (curl) was refused by the proxy, but WebFetch reached every Gumroad page.

---

## Summary verdict

**The main bottleneck is TRAFFIC.** Conversion has real, fixable problems, but they are second to traffic right now.

1. **Nobody can find us.** We did not appear in any of 8 searches, including the brand searches "edge4exams" and "Edge 4 Exams CMFAS". Those returned McGraw Hill Edge, ExamEdge and EDGE Buildings, not us. The canonical domain is only 4 days old (bought 26 Nov 2026).
2. **The module searches are taken.** Free quiz sites hold them: ProProfs (one M9A mock has 7,399 attempts), OpenExamPrep (100 free questions, no sign-up), PracticeTestGeeks, Udemy mock courses, a "CmfasTutor" blogspot, and Carousell seller profiles.
3. **Both marketplace channels are restricted.** On Gumroad, Discover is not switched on (it needs a sale plus a risk review). On Carousell, M8 was removed as "counterfeit" and M9 as a duplicate, and the other listings are frozen (repo handoff notes).
4. **Conversion still loses buyers who do arrive.** None of the 21 listings shows a single preview page, review or rating. Five listings still give the old 48hourbuilds@proton.me address in the guarantee, and CAMS has no guarantee at all. The RES5 page and the Bank Starter page disagree on RES5's question count (40 vs 150). The store front showed only 9 of the 21+ products when I fetched it.

**In short:** with about 3 sales and almost no search presence, the page views are most likely too low for conversion to be the limit. Fix traffic first, and fix the cheap conversion leaks (email, previews, the RES5 mismatch) in the same pass, because they cost very little.

**Owner check that settles this in two minutes:** open Gumroad Analytics for the last 30 days.
- Under about 300 total product views: traffic is the bottleneck, as above.
- Over 1,000 views and still about 3 sales (under 0.3%): conversion is the bigger problem, and fixes 3 to 6 move up.

---

## Our listings audit (Gumroad, all fetched 30 Nov 2026)

**Common to every listing:**
- No ratings, reviews or sales counts.
- No preview or sample images. One cover image only, with empty alt text (checked on the BCP page).
- No table of contents. Contents are given as prose bullets.
- The author is unnamed ("former (financial) adviser with 9 years in the industry").
- No last-updated date. The only date is "(2026)" in the title.

The guarantee wording is the same everywhere it appears: "fail within 60 days of buying, email your result slip to … within 14 days of the exam … refund what you paid for that paper's study pack."

| Product (slug) | Price | What's inside (per listing) | Issues found |
|---|---|---|---|
| M9 Complete Pack (`m9`) | S$34 | 13-page notes (17 chapters), Calculation Decoder, ILP worked examples, 20-item Trap List, 100-Q mock, 1-page formula sheet | Delivery format (PDF) not stated; page counts missing for the extras; chapters not listed |
| M8 Complete Pack (`m8`) | S$34 | 11-page notes, 5 worked calculations, 20 traps, 50-Q mock, 1-page summary | Format not stated; meta description cut off mid-sentence |
| M8A Complete Pack (`m8a`) | S$29 | 10-page notes, Calculation Decoder, 20 traps, 50-Q mock, 1-page summary | Format not stated; description truncated |
| M9A Complete Pack (`m9a`) | S$24 | 8-page notes, Calculation Decoder, 15 traps, 50-Q mock, 1-page summary | **Guarantee email is 48hourbuilds@proton.me**; format not stated. The CM-LIP page says M9A has "9 pages" (this page says 8) |
| CM-CIS Bundle (`cmcis`) | S$49 | M8 + M8A (100 Qs) | No separate prices or saving shown (S$63 bought separately is not stated); doesn't explain what CM-CIS is; refund amount per paper unclear |
| CM-LIP Bundle (`cmlip`) | S$45 | M9 + M9A (150 Qs) | **48hourbuilds@ email**; says "save S$9" without the separate prices; description truncated ("a..."); format not stated |
| RES5 Exam Notes (`res5`) | S$39 | 21 pages, 6 chapters, 20 traps, **40 practice questions**, 1-page numbers sheet. No mock | **48hourbuilds@ email**; **contradicts the Bank Starter page, which says "RES5: notes + 150-question mock"**; the only listing without a full mock, yet the dearest single paper |
| HI Complete Bundle (`hibundle`) | S$25 | Part 1 (17 pp) + Part 2 (18 pp), 80 Qs, 2 cheat sheets, bonus Trap List | "S$40 of material" is never broken down; exam format not described |
| HI Part 1 (`hi1`) | S$16 | 17-page PDF, 40 Qs, cheat sheet | No link to Part 2 or the bundle; HI exam format not described |
| HI Part 2 (`hi2`) | S$16 | 18-page PDF, 40 Qs, cheat sheet | **48hourbuilds@ email**; bundle mentioned but its price not given |
| HI Trap List (`hitraps`) | S$8 | 2-page PDF, 25 traps | Odd line: "Read it once more outside the SCI exam room" |
| Trading Licence Bundle (`trading`) | S$59 (vs S$73) | RES1B (13 pp, 60-Q mock) + CM-EIP (14 pp, 90-Q mock) | Exam formats and pass marks not stated; "updated/original questions" is ambiguous |
| SCI CGI Bundle (`cgi`) | S$59 (vs S$72) | BCP + PGI + ComGI packs, 150 Qs | No page counts; "Updated for BCP 8th edition" covers BCP only |
| BCP (`bcp`) | S$24 | Shortcut notes, worked average/contribution sums, 20 traps, 1-page summary, 50-Q mock (states "10 more than the real paper") | **48hourbuilds@ email**; no page count; description truncated ("40 questions...") |
| PGI (`pgi`) | S$24 | Notes, 20 traps, 1-page summary, 50-Q mock | No page count; description truncated ("Most marks...") |
| ComGI (`comgi`) | S$24 | Notes, 20 traps, 1-page summary, 50-Q mock | No page count |
| CEA RES Bundle (`res-cea`) | S$49 (vs S$58) | P1 (11 pp) + P2 (12 pp), 160 Qs | Author line missing on this listing; "updated/original" is ambiguous |
| CEA RES Paper 1 (`res-p1`) | S$29 | 11-page notes (2027 syllabus), 20 traps, case-study method, 80-Q mock (60 + 20) | 11 pages for a whole law paper looks thin, with no sample to reassure |
| CEA RES Paper 2 (`res-p2`) | S$29 | 12-page notes (rates as at Nov 2026), 6 worked calculations, 20 traps, 80-Q mock | "60 of 100" pass mark vs an 80-Q mock is not explained (Section B counts double) |
| CAMS (`cams`) | S$59 | 12-page notes, 20 traps, acronym sheet, 100 Qs | **No guarantee or contact email at all**; CAMS exam format not described; 12 pages for CAMS looks thin |
| Bank Starter Pack (`bank-starter`) | S$99 ("over S$160" separately) | RES5, M8, M8A, M9, M9A, HI; "480 practice questions" | **RES5 "150-question mock" contradicts the RES5 listing (40 Qs)**, so 480 may be overstated by 110; format not stated |

**Store front** (https://edge4examsg.gumroad.com): the fetched page listed **only 9 products**. Three were PSLE/Math Island items, then Bank Starter, CM-CIS, M8A, M8, CGI and ComGI. It showed no prices. M9, RES5, HI, CEA, CAMS, Trading, BCP and PGI did not appear. This may be lazy loading (Gumroad loads more products with JS), so **check it in a browser**. If they really are hidden, a visitor to the store cannot find most of the catalogue. PSLE products sit above the licensing packs, which runs against the owner's rule to lead with licensing.

**Email mismatch:** the repo handoff says all 24 guarantee products were switched to info@edge4exams.com on 29 Nov. But the live pages for **m9a, cmlip, res5, hi2 and bcp** still show 48hourbuilds@proton.me. That address belongs to a separate business, and the brand rules say never to use it. Either the edit missed these five, or Gumroad is serving an older version. A brand-mismatched address in a refund promise reads as a scam signal.

**Could not open:** none of the 21 Gumroad slugs failed. Blocked: edge4exams.com (home, /cmfas-m9/, /sci-cgi/; permission timed out) and every Carousell page (our seller page and all searches: "CMFAS notes", "CMFAS M9", "RES5", "BCP PGI ComGI", "HI health insurance notes"). So I could not check Carousell prices, competitor sold counts, seller ratings, or how our Carousell listings rank in Carousell search.

---

## Competitor table

| Name | What | Free offer | Price | Traffic evidence |
|---|---|---|---|---|
| OpenExamPrep (open-exam-prep.com) | Free online practice for CMFAS modules (RES5/M5, CM-CIS, CM-LIP, BCP, ComGI and more) | **100 free questions per exam, "No registration", "No credit card"** | Free (an optional "AI credits" page exists) | Returned for "RES5 mock exam", "CMFAS M8 M8A practice questions", "CMFAS M9 mock exam questions", "SCI BCP PGI ComGI mock exam" (#1) and "Edge 4 Exams CMFAS" |
| ProProfs (proprofs.com) | User-made CMFAS quizzes (all M9A) | Free 50-Q quizzes; **7,399, 3,336 and 802 attempts**; last updated Jan to Feb 2025 | Free | #1 to #3 for "CMFAS M9 notes", "CMFAS M9 mock exam questions" and "Edge 4 Exams CMFAS" |
| PracticeTestGeeks | CMFAS and HI practice tests, cheat sheets | Free online tests | Free (ad-supported; page could not be fetched) | Returned for "CMFAS M9 mock exam questions" and "CMFAS HI health insurance notes mock" (two HI pages) |
| "CMFAS \| Edu" on Udemy (instructor "Alex") | 6 practice exams per module: RES5, RES1A, RES1B, RES2A/2B, RES3, CM-SIP, M8, M8A, M9, CGI | Udemy preview only | Not visible (the Udemy page failed; the review site calls it "paid") | **#1 for "RES5 mock exam"**; many Udemy slugs and mirror review sites (course.careers etc.) returned for module queries |
| CmfasTutor (cmfas-mock-papers.blogspot.com, sells via CmfasTutor.com) | PDF mock papers, 100 to 200 Qs each, nearly every RES/CM/SCI paper | "Free sample questions" page | Not listed on the blog | Returned for "CMFAS M9 mock exam questions" and "cmfastutor" queries. Entries are labelled "[date] - [Module] Exam Question", so their origin is unclear |
| testmocks.com | "Free" CMFAS and CEA RES mock tests, says it has previous years' questions | Free | None listed | #1 for "CEA RES exam mock questions paper 1 paper 2" |
| Carousell sellers (dlim09133, mr_cmi, examprep.sg, beexamsmart, prepgrid.exams, misterwallace and others) | CMFAS notes and mock papers | Unknown (blocked) | Unknown (blocked) | Their **seller profile pages are returned for "carousell CMFAS notes M9 RES5"**, so Carousell profiles get indexed by search engines |
| Scribd / pdfcoffee uploads | Old HI and M5 mock PDFs | Free to view (likely real or old papers) | n/a | Returned for "CMFAS HI health insurance notes mock" (top 2) and M9 queries |
| IBF / SCI (official) | Official study guide PDF in the IBF portal after registering | Comes with exam registration; access ends on the exam day | Exam fees, e.g. RES5 about S$185 to S$210 and BCP about S$35 (per OpenExamPrep) | n/a. IBF "does not produce nor sell hard copy study guides". The SCI site was blocked earlier (see 03-seo-plan.md) |

**What this means:**
- Free, no-signup practice is the norm in this market.
- Paid competitors win on **volume** (6 full mocks per module on Udemy; 100 to 200 Qs per PDF on CmfasTutor), not on notes.
- Our angle (original questions, Trap Lists, worked calculations, a guarantee) is different, but nothing on the listings **shows** it.

---

## Who ranks for key searches (search tool, not Google; top 5 relevant)

| Query | Top results | Us? |
|---|---|---|
| edge4exams | McGraw Hill Edge, Trustpilot ExamEdge (x2), OpenExamPrep "edge-expert" (x2) | **No** |
| Edge 4 Exams CMFAS | ProProfs M9A mock, ProProfs M9A mock 2, edgebuildings.com, Trustpilot ExamEdge (x2) | **No** |
| CMFAS M9 notes | ProProfs M9A study guide, MAS notice SFA 04-N09, then unrelated (slideshare, AMF) | **No** |
| CMFAS M9 mock exam questions | ProProfs (x6, including an "Axa" mock), expat.com forum, cmfas-mock-papers.blogspot, OpenExamPrep M9A | **No** |
| RES5 mock exam | Udemy "res-5-mock-exams-cmfas", unrelated (Springer, Packt, Edinburgh), Udemy RES1B, OpenExamPrep sg-sci-m5 | **No** |
| CMFAS M8 M8A practice questions | OpenExamPrep M8A, OpenExamPrep CMFAS, ProProfs (x3), course.careers M8A/M8 (Udemy) | **No** |
| SCI BCP PGI ComGI mock exam | OpenExamPrep ComGI, then unrelated Indian exam PDFs | **No** |
| CMFAS HI health insurance notes mock | pdfcoffee HI Mock 3, Scribd HI Mock 2, PracticeTestGeeks HI test 2, Scribd HI Paper A 2010, PracticeTestGeeks HI | **No** |
| CEA RES exam mock questions paper 1 paper 2 | testmocks.com RES, Scribd, unrelated | **No** |
| carousell CMFAS notes M9 RES5 | Carousell profiles dlim09133 (sg + my), buybye5566, examprep.sg, mr_cmi, carousell.sg/res-notes/q/ | **No** (our Carousell profile was not returned) |

**Takeaways:**
- The results are weak and old: 2025 ProProfs quizzes, 2010 Scribd PDFs, Indian exam PDFs that don't belong. So the field is winnable for a fresh, specific page.
- But we are not indexed yet, even for our own brand name.

---

## Ranked fixes (1 = biggest expected impact)

1. **Get indexed and put the free practice pages in front of searchers (traffic).**
   - Owner: in Google Search Console (the verification file is already live), submit `sitemap.xml`. Then use "Request indexing" on the home page and the 11 `/<code>-practice-questions/` pages.
   - Give those pages titles that name the old codes people still type, e.g. "CMFAS M9 Mock Exam Questions (Free, 2026)" and "RES5 (M5) Practice Questions". That plan is already in 03-seo-plan.md.
   - *Evidence:* we appear for 0 of 10 queries, brand included. The domain is 4 days old. The pages that rank are thin and dated (ProProfs 2025, Scribd 2010), and OpenExamPrep ranks with free questions alone.
2. **Give away a free sample PDF per paper and use it as the main call to action (traffic and conversion).**
   - Owner creates one Gumroad S$0 "Free CMFAS sample". It holds 2 or 3 real pages from each pack: one notes page, the Trap List top 5, and 5 mock questions with explanations.
   - Then set `FREE_CMFAS_SLUG` in `extras_data.py` so the site's signup slots switch on. Link the sample from every paid listing ("Try 3 pages free first").
   - *Evidence:* every ranking competitor leads with free practice (OpenExamPrep 100 free Qs with no signup; testmocks "free"; ProProfs thousands of attempts). Free products also collect buyer emails, and the S$0 product is the first step towards Gumroad workflows.
3. **Add 3 preview images to every Gumroad listing (conversion).**
   - Image 1: table of contents with page numbers. Image 2: one notes page. Image 3: one mock question with its explanation.
   - Add "PDF, N pages total, last updated <month 2026>" as the first line of each description.
   - *Evidence:* all 21 listings have one cover image, empty alt text, no TOC and no date. Several (BCP, PGI, ComGI, CGI) give no page count at all. Short notes (8 to 13 pages) look thin when nobody can see the density.
4. **Fix the trust leaks this week (conversion; about 30 minutes of edits).**
   - Replace 48hourbuilds@proton.me with info@edge4exams.com on **m9a, cmlip, res5, hi2 and bcp** (description and refund fine print).
   - Add the guarantee line to **CAMS**.
   - Fix the RES5 question count: either the RES5 pack has a 150-Q mock and its listing undersells it, or the Bank Starter text (and its "480 questions" total) is wrong. Only state what is true of the live file.
   - Finish the truncated descriptions (m8, m8a, cmlip, bcp, pgi, cams).
   - *Evidence:* the live pages quoted in the audit table; the brand rule in `docs/brand-and-rules.md` ("Never use 48hourbuilds@proton.me").
5. **Make every bundle show its maths (conversion and average order).**
   - State the separate prices and the saving on each bundle. CM-CIS: M8 S$34 + M8A S$29 = S$63, now S$49. CM-LIP: S$34 + S$24 = S$58, now S$45. HI: S$16 + S$16 + S$8 = S$40, now S$25.
   - On each single-paper page, add one line pointing to its bundle, e.g. "Taking M8A too? CM-CIS bundle S$49 (save S$14)".
   - *Evidence:* the CM-CIS, CM-LIP and HI listings claim savings without showing the separate prices. The real best sellers are bundles (CGI, CM-CIS), so anchoring works where buyers already are.
6. **Fix the store front order.**
   - Make sure all licensing products show on edge4examsg.gumroad.com, with licensing first and prices visible.
   - Move PSLE and Math Island below them, or into a separate section.
   - *Evidence:* the fetched store showed 9 products, PSLE first, no prices, and no M9, RES5, HI, CEA, CAMS, BCP or PGI. Verify in a browser first, since this may be lazy loading.
7. **Ask the 3 existing buyers for a Gumroad rating, and turn on Discover once eligible.**
   - Owner sends a short note through Gumroad's own buyer email. I have not contacted anyone.
   - *Evidence:* zero social proof on all 21 listings. Udemy and ProProfs show ratings and attempt counts, which buyers use to choose. The handoff notes that Discover needs a sale plus a risk review.
8. **Match the volume competitors sell on, where it's cheap to do.**
   - Name the mock count in every title: "100-Q mock" is already in M9's title, so do the same for BCP, PGI and ComGI.
   - Consider a second full mock for M9, RES5 and the CGI papers, so the packs compare with Udemy's 6 practice exams per module and CmfasTutor's 100 to 200 Qs.
   - *Evidence:* Udemy "CMFAS | Edu" sells 6 practice exams per module and CmfasTutor 100 to 200 Qs per paper. RES5 is our dearest single paper (S$39), yet it has only 40 questions and no full mock.
9. **Earn mentions where buyers already look (traffic, slower).**
   - Owner, by hand: a helpful, non-spam answer on the expat.com CMFAS thread and the HardwareZone threads (see 03-seo-plan.md), plus Lemon8 posts that link to the free practice pages.
   - *Evidence:* expat.com's CMFAS thread came up for "CMFAS M9 mock exam questions" and "carousell CMFAS notes M9 RES5". The site's standing rule says mentions on cited pages matter more than new pages.

---

## Sources

Our listings (all fetched 30 Nov 2026):
- https://edge4examsg.gumroad.com
- https://edge4examsg.gumroad.com/l/m8 , /l/m8a , /l/cmcis , /l/m9 , /l/m9a , /l/cmlip , /l/res5 , /l/hibundle , /l/hi1 , /l/hi2 , /l/hitraps , /l/trading , /l/cgi , /l/bcp , /l/pgi , /l/comgi , /l/res-cea , /l/res-p1 , /l/res-p2 , /l/cams , /l/bank-starter

Repo context (not web): `edgeforexams/README.md` (Carousell removals, Discover rule, info@ switch, best sellers) and `edgeforexams/docs/brand-and-rules.md` (48hourbuilds rule).

Competitors and official:
- https://open-exam-prep.com/practice/sg-cmfas
- https://open-exam-prep.com/practice/sg-sci-m5
- https://open-exam-prep.com/practice/sg-cmfas-m8a
- https://open-exam-prep.com/practice/sg-cmfas-m9a
- https://open-exam-prep.com/practice/sg-sci-comgi
- https://www.proprofs.com/quiz-school/topic/cmfas
- https://www.proprofs.com/quiz-school/studyguide/odmzmdi0kdrp
- https://practicetestgeeks.com/cmfas-practice-test (could not be fetched)
- https://practicetestgeeks.com/singapore-hi-health-insurance/exam-2
- https://www.udemy.com/course/res-5-mock-exams-cmfas/ (could not be fetched)
- https://course.careers/finance-courses/cmfas-edu-module-9-m9-mocks-6-practice-exams-course
- https://course.careers/finance-courses/cmfas-edu-res-5-mock-exams-6-practice-exams-course
- https://cmfas-mock-papers.blogspot.com
- https://testmocks.com/exams/ibf-cmfas/
- https://testmocks.com/exams/res-real-estate-salesperson-singapore
- https://www.ibf.org.sg/IBF_Exams_FAQ
- https://www.expat.com/forum/viewtopic.php?id=159617
- https://pdfcoffee.com/hi-mock-exam-3-pdf-free.html
- https://www.scribd.com/document/530600885/HI-Mock-Exam-2
- Carousell profiles returned by search (could not be opened): https://www.carousell.sg/u/dlim09133/ , https://www.carousell.sg/u/mr_cmi/ , https://www.carousell.com.my/u/examprep.sg/ , https://www.carousell.com.my/u/beexamsmart/ , https://www.carousell.com.my/u/prepgrid.exams/ , https://www.carousell.sg/u/misterwallace/ , https://www.carousell.sg/res-notes/q/

Blocked: https://edge4exams.com , https://edge4exams.com/cmfas-m9/ , https://edge4exams.com/sci-cgi/ , https://www.carousell.sg/search/cmfas%20notes (and all other Carousell pages).
