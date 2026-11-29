# Ideas workshop (parked for later)

Ideas we've agreed are worth doing, parked until there are more credits or time. Newest first.

## 1. "See it on a PSLE-level question" pages (owner's idea, 26 Nov 2026): BUILT 29 Nov 2026

**Status:** live. https://edge4exams.com/remainder-concept/ and the hub https://edge4exams.com/try/. Built in `build_site.py` (not hand-built in `static/`): each method is one dict in `METHOD_PAGES` (question with `<mark>` clue words, steps, answer, forwards check, common mistake) plus a bar-model SVG function whose `<g data-step="n">` groups appear as the reader reaches step n. The build adds the `.md` copy, llms.txt entry, `_headers` line and sitemap entry automatically. Still open: whether the bio link moves to /try/ (owner's call), and one page per method as videos go out. The original plan is kept below.

**The idea:** our videos and Lemon8 slides teach each method on a deliberately simple question. The call to action then sends parents to a page where the same method cracks a question at real PSLE Paper 2 difficulty. Funnel: simple question → proof on a hard question → free sample → S$29 pack.

**Rules**
- Never use actual past PSLE questions (SEAB copyright; site rule: original questions only). Write original questions at PSLE Paper 2 standard and say so on the page: "An original question written to PSLE Paper 2 standard."
- Call to action wording: "See this method crack a PSLE-level question →"

**How to build it**
- One page per method on the website, e.g. edge4exams.com/remainder-concept/ (hand-built in `static/`, added to `EXTRA_PSLE` in `build_site.py` so it gets a `.md` copy, an llms.txt entry, a `_headers` canonical line and a sitemap entry).
- The page shows the question, highlights the clue words, then reveals the working one step at a time (a "Next step" button), with a bar model drawn in units. It ends with "That's 1 of 27 methods. Get 3 free" (free sample) and the full pack.
- A hub page, edge4exams.com/try/, that lists the latest "PSLE-level" pages plus the free sample and Math Island. TikTok, Instagram and Lemon8 only allow one bio link, so the bio could point to /try/.
- Videos and carousels would end with "See it on a PSLE-level question, link in bio."
- Start with the Remainder Concept (matches video 02 and the first Lemon8 post), then one page per method as each video goes out.

**Draft question for the first page (Remainder Concept, checked)**
> Mrs Tan had some money. She spent 2/5 of it on a toaster and 1/3 of the remainder on a kettle. She then spent $36 on groceries and had 1/4 of her money left. How much money did she have at first?

Working (20 units, because of fifths, quarters, and a remainder that splits into thirds):
1. Clue words: "of the remainder" → Remainder Concept; "1/4 of her money left" → compare with the whole amount.
2. Total = 20 units.
3. Toaster: 2/5 of 20 = 8 units. Remainder = 12 units.
4. Kettle: 1/3 of 12 = 4 units. Left = 8 units.
5. At the end she had 1/4 of 20 = 5 units, so groceries = 8 − 5 = 3 units = $36.
6. 1 unit = $12. At first: 20 × $12 = **$240**.
Check: $240 → toaster $96 → $144 left → kettle $48 → $96 left → groceries $36 → $60, which is 1/4 of $240. ✓

## 2. TikTok photo carousels on days without a video

Post the Lemon8 carousel to TikTok as a photo post on days with no video scheduled; TikTok often shows photo posts to different people. Don't share the carousel to TikTok on the same day as a video with the same question.

## 3. Bloopers ("Ollie gets it wrong"), on hold (KIV)

A weekly video where the otter confidently gives the most common wrong answer, gets a buzzer, then shows the right way. Each pack method already lists its common mistake, so there are 27 ready-made bloopers. Owner said KIV.
