# Pack rebuild: making every exam pack match real-exam difficulty

Started 29 Nov 2026. Owner's decision: redo every exam pack, one at a time, at real-exam difficulty. The owner has sat every exam the packs cover and found the real RES5 "way tougher" than our original mock.

The paid PDFs and the scripts that build them are **never committed** (public repo). The owner keeps the finished PDFs on their own computer; the build scripts lived in a Claude session workspace and are not carried over. A new agent rebuilding a pack starts from the owner's uploaded PDFs, applies the rules below, and hands back new PDFs.

## Status
| Pack | Status | Notes |
| --- | --- | --- |
| RES5 mock (150 questions: 110 Part I + 40 Part II) | Done 30 Nov 2026 | All 40 Part II questions hardened so they can't be answered by elimination. Part I (Q1-110) is rebuilt but not yet hardened to the same level: next candidate. |
| RES5 notes | Done 30 Nov 2026 | 21 pages, 40 balanced practice questions. |
| RES5 Paper 2 add-on | Done 30 Nov 2026 | 5 pages: term vs whole life, group insurance, DPS, will vs CPF nomination, ACP vs AMD vs LPA, 10 questions. Added because a retaker reported Paper 2 questions on these topics that our pack didn't teach. |
| RES5 Paper 2 Rescue Set | Done 2 Dec 2026 | 20 pages: answering method for "BEST action" questions, 7 deep-dive chapters, summary of all 14 Paper 2 chapters, Part I refresher, 40 questions. Sold with the add-on. |
| RES1B notes | Done 30 Nov 2026 | 16 pages, 30 questions. RES1B 60-question mock still to rebuild. |
| Everything else | To do | Suggested order: CM-CIS (M8 + M8A, a best seller), SCI CGI bundle (BCP, PGI, ComGI, best sellers), then M9 / M9A / HI, then the rest. |

All RES5 updates are on Gumroad: the public RES5 product, the RES5 full pack and the bundles that include it (bundles reference products, so file updates flow through).

## Question-writing rules (learned on RES5)
- **No elimination giveaways.** The owner's test: if you can pick the answer by ruling out silly options, it's too easy. Every wrong option must be plausible: usually the "over-reaction" (sounds ethical but overrides the client's choice), the "half-right" (right idea, missing a step) and one that is true but doesn't answer the question asked.
- **Balanced answer letters.** Spread correct answers evenly across A-D; no runs longer than 2.
- **Even option lengths.** The correct answer must not usually be the longest option. Check this in code.
- **Combination (I-IV) questions:** vary which combination is right; don't reuse the same answer pattern.
- **Verify every rule and number** against MAS, SCI, CPF, IRAS, MOH or AIC sources before using it. Examples checked in this round: FAA-N16 selected client (2 of 3 criteria), CPD 6 core / 30 total hours, AML records 5 years, free-look 14 days, CIS cancellation 7 days from signing, FIDReC S$150k, DPS S$70,000 to 60 then S$55,000 to 65, Course Fees Relief ended from YA 2026.
- MAS's Basic Financial Planning Guide was renamed **"Your Financial Basics"** in Oct 2026. The rules of thumb are unchanged (emergency fund 3-6 months, 9x income death/TPD, 4x critical illness, premiums at most 15% of income).
- Never ask buyers to send recalled exam questions: candidates agree to keep exam content confidential. Ask for topics and question style instead, then write original questions.

## PDF look
Built as HTML and printed to A4 PDF with headless Chrome. Footer on every page: "<pack name> · Licensed to the purchaser. Sharing or reselling prohibited. · page X of Y". The RES5/RES1B interiors built in this round still use the old teal headings and tables; switch them to the Ledger palette (ink `#13233f`, accent `#1b3a8a`, paper `#f6f3ec`) at the next rebuild.
