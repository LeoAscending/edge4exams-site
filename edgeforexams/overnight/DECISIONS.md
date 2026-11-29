# DECISIONS (overnight run, 30 Nov 2026)

Every call made without the owner, with the reason. Newest at the bottom.

1. **Work on top of what exists.** edge4exams.com already has one landing page per exam, 11 free practice-question pages, a sitemap, robots.txt, llms.txt and a Markdown copy of each page. So the brief's "starter site" (step 3) is delivered as additions to the existing site (articles, a 10-question sample quiz, an email signup), not as a second site. Two sites would split search traffic.
2. **Branch:** `overnight-edge4exams`, pushed often, PR at the end. Nothing goes to `main`.
3. **Deliverables folder:** `edgeforexams/overnight/` (outside `site/`, so never deployed). Site changes live in `build_site.py`, `practice_data.py` and the new `articles_data.py`.
4. **Individual candidates only.** An earlier chat suggested contacting agency managers and bank trainers. That conflicts with the hard rule, so it is dropped and not drafted.
5. **No publishing.** Nothing posted, listed, messaged or signed into. Every outward-facing item is marked "ready for Sir to approve".
6. **Email signup = a Gumroad S$0 product, switched off until it exists.** The site is static (Cloudflare Pages) and has no form backend. Gumroad's free products already collect emails and deliver a file, and the PSLE side already works this way. A "Free CMFAS starter sample" product doesn't exist yet and only Sir may create it. So `FREE_CMFAS_SLUG = None` in `extras_data.py`: until it's set, every signup slot shows "Take the free 10-question quiz" instead, and no link can break. Once Sir creates the product, set the slug and rebuild. **Ready for Sir to approve.**
7. **The 10-question sample quiz is new material.** None of its questions repeat the 11 practice pages or the paid mocks (checked against the practice data). Calculations were checked in code, and the RES5 fact-find answer was checked against MAS Notice FAA-N16 paragraphs 14 and 32. Answers are spread A2/B3/C3/D2.
8. **The quiz scores in the browser with ~15 lines of plain JS.** Nothing is stored and nothing is sent anywhere. Without JS, each question still has a Show answer drop-down.
9. **Articles live at `/<slug>/`, with a `/guides/` index.** They're linked from the home page and the footer, and each one links to its practice pages and its packs. Rule-based claims cite MAS or GIA sources (FAA-N26, GIA Agents' Registration Regulations).
10. **The M5 → RES5 wording is kept soft** ("older notes say M5 for the paper that is now RES5") until an official SCI or IBF page is found that maps old codes to new ones.
