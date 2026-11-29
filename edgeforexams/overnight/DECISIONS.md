# DECISIONS (overnight run, 30 Nov 2026)

Every call made without the owner, with the reason. Newest at the bottom.

1. **Work on top of what exists.** edge4exams.com already has one landing page per exam, 11 free practice-question pages, a sitemap, robots.txt, llms.txt and a Markdown copy of each page. So the brief's "starter site" (step 3) is delivered as additions to the existing site (articles, a 10-question sample quiz, an email signup), not as a second site. Two sites would split search traffic.
2. **Branch:** `overnight-edge4exams`, pushed often, PR at the end. Nothing goes to `main`.
3. **Deliverables folder:** `edgeforexams/overnight/` (outside `site/`, so never deployed). Site changes live in `build_site.py`, `practice_data.py` and the new `articles_data.py`.
4. **Individual candidates only.** An earlier chat suggested contacting agency managers and bank trainers. That conflicts with the hard rule, so it is dropped and not drafted.
5. **No publishing.** Nothing posted, listed, messaged or signed into. Every outward-facing item is marked "ready for Sir to approve".
