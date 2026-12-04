# Edge 4 Exams SG: mission handoff

**Read this first, then `CLAUDE.md`, then everything in `docs/`.** This folder lives at `edgeforexams/` in the public `LeoAscending/edge4exams-site` repo, outside `site/`, so it is not deployed to the website. Because the repo is public, never add anything private here (secrets, customer data, paid material, the owner's real name or links to the owner's other accounts). This folder is how a new Claude agent picks up the Edge 4 Exams mission without the earlier chats.

Last updated: 2 Dec 2026

## The mission
Create and sell digital study products on Gumroad and Carousell under the **Edge 4 Exams SG** brand, aiming for **S$1,000,000** in sales. Current focus: cornering the academic market for primary (PSLE) and tertiary/professional (CMFAS, SCI, CEA, CAMS) exams, selling to **individual buyers only**.

## Where things live
| What | Where |
| --- | --- |
| Store | https://edge4examsg.gumroad.com (product links `/l/<slug>`) |
| Carousell | account "Edge 4 Exams SG" |
| Website | https://edge4exams.com (also edge4exams.pages.dev). Source: GitHub `LeoAscending/edge4exams-site` (public). Read that repo's `CLAUDE.md` before touching it. |
| Math Island (free PSLE math game) | https://edge4exams.com/math-island/ (in the site repo) |
| TikTok | @edge4exams (PSLE only for now) |
| Instagram | @edge4exams (PSLE as a whole) |
| Lemon8 | edge4exams2 (edge4exams was taken) |
| KiasuParents | owner has an account for sharing Math Island |
| Brand email | edge4exams@proton.me (brand-only; keep separate from the owner's other businesses) |
| claude.ai Project | "Gumroad and Carousell products" holds the same docs and scripts as this repo |

## What's in this repo
```
README.md                  this file: mission, state, next steps
CLAUDE.md                  working rules for agents (short)
docs/
  brand-and-rules.md       brand, voice, audience, owner's standing decisions
  product-catalog.md       live products, prices, offers, delivery, social schedule
  ideas-workshop.md        parked ideas ("the workshop"), waiting for credits/time
  pack-rebuild.md          pack-by-pack rebuild to real-exam difficulty: status, question-writing rules
  history/
    site-upgrade-2026-11-25.md   already applied; kept for reference only
video-generator/           Python (Pillow + ffmpeg) generator for 1080x1920 short videos
  render.py                renderer: JSON video specs -> mp4
  make_specs.py            batch 1 specs (P6 methods + CPF planner) + pacing pass
  make_specs2.py           batch 2 specs
  make_specs3.py           PSLE results-day batch (videos 01-03)
  voice01-03.py            voiced versions: ElevenLabs clips + otter + bell
  otter.py                 draws the "Ollie" otter mascot as SVG (wave/think/point/cheer)
lemon8/
  make_l8.py               helpers for 1080x1440 Lemon8 carousel slides
```

## Status check (3 Dec 2026, 12:00)
- **Site:** PRs #28 to #34 are all merged; the last deploy succeeded; the required files are in `site/`; the sitemap has 35 URLs; running `build_site.py` on `main` gives no diff. Live: /guides/ (7 guides plus the quiz), /cmfas-sample-quiz/ and llms.txt (7 guides, 11 practice pages plus the quiz).
- **Social (Buffer):** Instagram 1 and 2 Dec sent, no errors. Queued with no errors: Instagram 3 to 12 Dec (10 posts, so the free plan's 10-per-channel limit is reached) and TikTok 7 to 12 Dec via Buffer. TikTok 30 Nov to 5 Dec went through TikTok Studio, which was not rechecked today. Instagram runs one day behind TikTok until 6 Dec (owner's choice: leave it). Every slot runs out after 12 Dec, so batch 3 is needed before then.
- **Scheduled check-in:** 7 Dec, 9pm SGT: are the hashtags on the first Buffer-posted TikTok real tags? (In TikTok Studio, typed or pasted hashtags stay plain text.) If not, fix the 8 to 12 Dec TikTok posts.
- **Open items:**
  1. The website doesn't mention the new **RES5 Paper 2 Rescue Set** (S$25). Add it to the RES5 page products and `LABELS` once its guarantee line and Ledger cover are settled (see above).
  2. The **free CMFAS Starter Sample** Gumroad product (S$0) doesn't exist yet. The PDF is ready at `edgeforexams/overnight/free-sample/`. When it's created, set `FREE_CMFAS_SLUG` in `extras_data.py` and rebuild to switch the signup slots on.
  3. **Outreach drafts** (`overnight/04-outreach-plan.md`) aren't posted yet; Sir posts them himself.
  4. **Lemon8** stays manual (Buffer doesn't support it).

## Current state (2 Dec 2026)
- **Brand focus (2 Dec 2026, owner leaning):** CMFAS/SCI licensing exams are the main brand. PSLE is a crowded market (MOE, schools, tuition centres, tutors), so keep PSLE to niche, gamified things like Math Island rather than more teaching content. Confirm with the owner before starting new PSLE teaching products.
- **Pack rebuild (started 29 Nov 2026):** every exam pack is being redone at real-exam difficulty. RES5 (mock, notes, Paper 2 add-on) and RES1B notes are done and live on Gumroad. Status, order and question-writing rules: `docs/pack-rebuild.md`.
- **New product (2 Dec 2026): CMFAS RES5 Paper 2 Rescue Set,** S$25, https://edge4examsg.gumroad.com/l/res5-paper-2-rescue. Two PDFs (Rescue Set + Paper 2 add-on), for candidates who pass Part I and fail Part II. Gumroad only (no new Carousell listings). Open items: its description has no money-back guarantee line yet (CMFAS packs carry it; ask the owner), and its cover/thumbnail are navy but not in the Ledger "CAMS format" template the other products use; redo them to match.
- **Find my pack (4 Dec 2026):** https://edge4exams.com/find/ is a guided chat (no AI) that asks which exam, then first attempt or retake, and ends with the right pack and a "Get it on Gumroad" button. The RES5 Rescue Set is now also on the RES5 exam page. A free-form AI helper and an AI "study buddy" quiz were discussed and set aside for now (cost and wrong-answer risk).
- **Free CMFAS starter sample live (4 Dec 2026):** https://edge4examsg.gumroad.com/l/free-cmfas-starter-sample (S$0+, product id xwpcpz, the 7-page PDF from `overnight/free-sample/`). `FREE_CMFAS_SLUG` is set, so the email signup now shows across the site. Buyers' emails land in Gumroad's customer list.
- **Cloudflare AI crawler check (4 Dec 2026):** Security > Settings > AI Crawler and Agent access policies are all "Allow" (search, training, agents); Bot fight mode and AI Labyrinth are off; live robots.txt allows everything. Nothing blocks AI tools from reading the site.
- **Gumroad checkout upsells (4 Dec 2026):** six "upgrade" offers, all "replace the selected products with another product", no extra discount (the bundle price is the deal): M9/M9A → CM-LIP S$45; M8/M8A → CM-CIS S$49; BCP/PGI/ComGI → CGI S$59; HI Part 1/Part 2/Trap List → HI bundle S$25; CEA RES Paper 1/2 → CEA RES bundle S$49; RES5 → New Adviser Complete Set S$79. Gumroad > Checkout > Upsells.
- **New Adviser Complete Set** (RES5 + M9 + M9A + HI, S$79, slug `newadviser`) already existed on Gumroad; the overnight "Life Agent Starter" proposal is the same thing, so no new bundle was made. It is now on the RES5 page, the home page, llms.txt and Find my pack.
- **New guide (4 Dec 2026):** /cmfas-exam-formats-pass-marks/ (one table of questions, time and pass mark per paper). The CEA RES 2027 guide gained "What changed in the 2027 syllabus" and "Resitting a paper in 2027" from CEA's own FAQ PDF.
- **Rescue sets are the next product idea:** one per module for retakers, built from each rebuilt pack's hardest material.
- **One-off custom products:** for a single buyer, a hidden Gumroad product capped at 1 sale works well (create, send link, archive after they've downloaded). Archiving takes the product page offline; remind the buyer to use their receipt email or gumroad.com/library.
- **CPF planner (1 Dec 2026):** added a self-employed mode and a "Tax reliefs" helper tab; new file and description on Gumroad. Details in `docs/product-catalog.md`.
- **Gumroad checkout:** Gumroad adds 9% GST for Singapore buyers (it is merchant of record; can't be switched off). Code PASS10 = 10% off everything until 11 Dec 2026.

## Earlier state (30 Nov 2026)
- **Social automation (30 Nov 2026): Buffer** (free plan, account edge4exams@proton.me) is connected to Instagram @edge4exams (Business) and TikTok @edge4exams. Free plan limits: 3 channels and 10 scheduled posts per channel at a time. Lemon8 isn't supported, so it stays manual. Fox carousels are scheduled at 8:30pm SGT: batch 1 (CGI, M8, M9, HI, RES5, RES1B) on TikTok via TikTok Studio to 5 Dec and on Instagram via Buffer 1 to 6 Dec; batch 2 (M8A, M9A, PGI, ComGI, CM-EIP, CEA RES) on TikTok via Buffer 7 to 12 Dec and on Instagram via Buffer 7 to 10 Dec. Instagram 11 and 12 Dec are added on 2 Dec, when the queue has room. Images are served from the site: `static/social/fox/` (batch 1, 1080x1350) and `static/social/fox2/ig|tt/` (batch 2), because `build_site.py` wipes `site/`. Post data and the generator are in `edgeforexams/lemon8/fox/` (batch2/, captions.md). New fox poses come from ChatGPT: always check their colours in code. They drift to grey-black ink and an electric blue, and get corrected to navy ink `#13233f` and blue ≈ `#2d4987`.
- **Search Console (30 Nov 2026):** all 7 guides, /guides/ and /cmfas-sample-quiz/ are indexed or requested. The quiz's Practice Problems structured data was fixed (suggestedAnswer, PR #30) and passes the live test.
- **Overnight run (30 Nov 2026), branch `overnight-edge4exams`:** research and plans are in `edgeforexams/overnight/` (01 diagnosis: traffic is the bottleneck; 02 market sizing: S$1M is not reachable from Singapore packs alone; 03 SEO plan; 04 outreach drafts; 05 listing upgrades; 06 RES5 mock-pack proposal; DECISIONS.md). Site additions: `/cmfas-sample-quiz/` (free 10-question quiz), `/guides/` with 7 articles (`articles_data.py`), old module names in titles, and a free-sample signup that stays off until `FREE_CMFAS_SLUG` in `extras_data.py` is set to a Gumroad S$0 product. (Corrected 30 Nov evening: the audit's claims that m9a, cmlip, res5, hi2 and bcp still showed 48hourbuilds@proton.me, and that the RES5 listing had no mock, were wrong. Rechecked live: all five show only info@edge4exams.com, and RES5 lists the 150-question mock, 110 Part I + 40 Part II.)
- **Live products:** P6 PSLE Math Heuristics Pack (S$29, Gumroad + Carousell); free PSLE sample (lead magnet, Gumroad); Math Island early-access list (free, Gumroad); SG CPF/SRS/Tax Planner 2026 (S$29, off-brand, not promoted). Professional packs (CMFAS, SCI, CEA, CAMS) are listed on Gumroad and the site. Details: `docs/product-catalog.md`.
- **Website:** deploys from GitHub (merge to `main` = live in about a minute). Canonical domain edge4exams.com since 26 Nov 2026. Rebranded 29 Nov 2026 to the "University press" look (see `docs/brand-and-rules.md`); home page leads with an exam search and the real best sellers (SCI CGI bundle, CM-CIS bundle, ComGI). PSLE has its own section.
- **Gumroad and Carousell visuals (29 Nov 2026):** all 26 exam/PSLE Gumroad products have Ledger-style thumbnails (`gumroad-thumbnails/`) and covers (`gumroad-covers/`, 1280x720); store avatar is the Ledger icon and the bio links edge4exams.com. 14 Carousell exam listings use the same thumbnails (CGI also has its cover plus BCP/PGI/ComGI; CAMS keeps its "What's inside" image; HI keeps its trap-list preview). Left as-is on purpose: the P6 PSLE pack's 5-image navy carousel (Gumroad + Carousell), the CPF planner, Math Island early access, the photocard tracker. Carousell profile picture is still the old logo.
- **info@edge4exams.com is live (29 Nov 2026):** Cloudflare Email Routing forwards it to edge4exams@proton.me (receive only; replies go out from edge4exams@proton.me). Switched everywhere: the website, all 24 guarantee products on Gumroad (description and refund fine print; M8, M8A, CM-CIS and Bank Starter also gained the fine-print exception they were missing). Carousell: switched on HI, RES5, CM-LIP, New Adviser and CM-EIP. **Not yet switched on Carousell:** CGI, both ComGI listings, Bank Starter, both CM-CIS listings (still 48hourbuilds@ or no address). Editing a Carousell listing re-runs its duplicate check: M9 was removed as a duplicate of the New Adviser set right after an edit, and M8 is removed with an appeal pending. Settle duplicates/appeals with the owner before editing more Carousell listings.
- **Carousell outcome (29 Nov 2026):** both appeals were declined. M8 was flagged as counterfeit and M9 as a duplicate. **Do not relist M8 or M9 on Carousell**: a third removal could put the account and the listings that sell at risk. M9 is still sold on Carousell through the CM-LIP bundle. **Carousell freeze stays:** no edits to the CGI, CM-CIS or ComGI listings, because every edit re-runs moderation. Send M8/M9 buyers to Gumroad and edge4exams.com.
- **Socials switched to CMFAS (29 Nov 2026, owner's call):** Instagram name is "Edge 4 Exams | CMFAS" (Meta allows only 2 name changes per 14 days), the bio is CMFAS-focused with info@edge4exams.com, and the profile picture is the Ledger logo. TikTok must be updated in the app, because web edits don't save. The bio link should be https://edge4exams.com, not Math Island or /try/ (both PSLE). The TikTok @edge4exams login email is 48hourbuilds@proton.me; the owner chose to keep it.
- **Free practice-question pages:** `practice_data.py` holds one entry per paper (8 original questions, a one-line takeaway each, calculations checked in code, rules sourced). The page is built at `/<code>-practice-questions/` and linked from the exam page. Done: all 11 (M8, M8A, M9, M9A, RES5, HI, RES1B, CM-EIP, BCP, PGI, ComGI). Next: CEA RES and CAMS if wanted, and refresh rules (e.g. FIDReC limit, IP riders) when they change.
- **Best sellers (owner, 29 Nov 2026):** CGI bundle, CM-CIS bundle, ComGI. CMFAS/SCI is where the money is; build on that.
- **Content accuracy:** the paid pack PDFs have not been fact-checked line by line. Offer the owner an accuracy pass (mock answer keys first) when they upload the PDFs; never commit them.
- **PSLE-level question pages (workshop #1):** live since 29 Nov 2026. First page: https://edge4exams.com/remainder-concept/ (original Paper 2 standard question, "Next step" reveal, bar model that builds per step, CTA to the free sample then the pack). Hub: https://edge4exams.com/try/ lists them plus Math Island, the free sample and the pack. Pages are data in `METHOD_PAGES` in the site repo's `build_site.py`; add one dict per method.
- **Math Island:** free first version is live; IG/TikTok bio link points straight to it. Promoted with the "comment SCORE" keyword. No promises yet about paid worlds.
- **Social:** PSLE results-day videos 01-03 went out 25-27 Nov, 8pm, on TikTok and Instagram.
- **Blocked until milestones:** Gumroad email workflow "Free PSLE sample follow-up" (3 emails, day 0/3/6) needs US$100 total earnings + one payout to publish. Gumroad Discover needs one sale + a risk review.

## Suggested next steps
0. **Pack rebuild:** next is CM-CIS (M8 + M8A), then the SCI CGI bundle; also harden RES5 Part I and rebuild the RES1B mock. See `docs/pack-rebuild.md`.
1. **Owner decision needed:** switch the IG/TikTok/Lemon8 bio link from Math Island to https://edge4exams.com/try/ (which links to Math Island too)? Until then, videos should not say "link in bio" for the PSLE-level pages; the page can be shared directly instead.
2. Add the next PSLE-level page as each method video goes out (Before-After: Constant Total for video 01, Constant Difference for video 03), each with its own bar-model SVG.
3. Keep pairing method videos with Math Island gameplay posts; follow the posting times in `docs/brand-and-rules.md`.
4. Post Lemon8 carousels as TikTok photo posts on non-video days (workshop #2).
5. Get the first paid sale to unlock the Gumroad workflow and Discover.
6. January: update the CPF planner's Rates tab; consider a separate CMFAS TikTok in the new year.

## Running the generators
Needs Python 3 with Pillow, ffmpeg/ffprobe, and the Inter font at `/usr/share/fonts/opentype/inter/`.
```
cd video-generator
python3 otter.py            # writes otter-*.svg; convert to PNG (otter-wave.png etc., plus a mirrored otter-point-l.png) before rendering voiced videos
python3 make_specs3.py      # writes videos3.json (imports make_specs, which also writes videos.json)
python3 render.py videos3.json out          # silent videos
python3 voice01.py --check  # layout stills only; drop --check to render with voice
```
Voice scripts read the owner's ElevenLabs clips from `/mnt/user-data/uploads/*-<tag>.mp3` (tags like `01-a`, `02-b`); the newest upload for a tag wins. Audio clips and rendered videos are not stored in this repo. `lemon8/make_l8.py` expects otter PNGs at `/home/claude/videogen/`; adjust the path.
