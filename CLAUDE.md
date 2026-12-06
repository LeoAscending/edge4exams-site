# Edge 4 Exams hub site (edge4exams.com, also served at edge4exams.pages.dev)

Read this before changing anything. More than one Claude agent works in this repo.

**Working on the wider Edge 4 Exams mission (products, social, videos, strategy)?** Start with `edgeforexams/README.md`. That folder holds the mission handoff: business state, the owner's standing decisions and the video generator. It sits outside `site/`, so it is never deployed.

## How it works
- **`site/` is the live site.** Whatever is committed in `site/` is deployed exactly as-is. Put finished HTML, CSS, images and other files there.
- Deploy: `.github/workflows/deploy.yml`. On a pull request it only checks that `index.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, the Google verification file and at least one `.md` copy exist in `site/`. On every push to `main` it runs the same check, then deploys `site/` to the existing Cloudflare Pages project `edge4exams` with Wrangler (a Direct Upload project, so Cloudflare's Git integration is not used). If the check fails, nothing is deployed. Secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` are set by the owner in GitHub.
- `build_site.py` is the generator that produced the original exam pages, the Markdown copies, `llms.txt`, `llms-full.txt` and `_headers` (`python3 build_site.py` writes into `site/`, standard library only, and copies `static/` in first if it exists). If you redesign pages by hand instead, make sure the files below still exist and that each `.md` copy and `llms.txt` match the new page content and prices. Do not run `build_site.py` over a hand-built `site/` without checking the diff, because it rewrites every page it knows about.

- **Domain:** the canonical address is https://edge4exams.com (bought 26 Nov 2026 in the same Cloudflare account and attached to the Pages project). Every canonical URL, sitemap entry, `llms.txt` link and `_headers` Link uses edge4exams.com. edge4exams.pages.dev should 301 to it via a Cloudflare Bulk Redirect set in the dashboard (not in this repo).

## Site structure
- **PSLE-level question pages** (`/remainder-concept/` etc.) and the `/try/` hub are generated from `METHOD_PAGES` in `build_site.py`, in the PSLE section. Each method's working must be checked in code before publishing (answer and a forwards check).
- **Find my pack (`/find/`, 4 Dec 2026):** a guided chat with tap-to-answer buttons (no AI, no API costs) that ends at the right pack with its Gumroad link. Data is `FIND_FLOW` and `FIND_RESULTS` in `build_site.py`; every route is also printed as a plain table under the chat (same content for bots). When a product or price changes, update `FIND_RESULTS` too. Visitors can also type: `FIND_TYPED` maps typed exam codes (M9, CM-CIS, RES 1B…) to the right question; anything unknown offers a prefilled email to info@edge4exams.com ("Don't see your exam? Type what you need"), since the site has no backend. A floating "Find my pack" chat bubble (bottom right, `widget()` in `build_site.py`, added through `foot()`) opens the same chat on every licensing page; it is off on `/find/` itself and on PSLE pages. Linked from the licensing nav and the home hero. The owner sends Carousell buyers here to pick a pack.
- **The home page leads with licensing exams** (owner, 29 Nov 2026: CMFAS/SCI packs are what sell). PSLE gets a small "Parent of a P6 child?" box near the bottom and a nav link.
- **PSLE pages stay a separate section** (owner's rule). PSLE pages (`PSLE_PATHS` in `build_site.py`) get their own header nav, cream hero, footer and About text, and never mention the former financial adviser. Keep PSLE out of the licensing exam picker and licensing popular packs.
- Images are in `static/img/`: product thumbnails are the real Gumroad thumbnails as WebP (`<name>-thumb.webp`), share images are `og-*.jpg` (1200 wide), plus the logo, favicon and the public teaser images. Every `<img>` needs `alt`, `width` and `height`.

## Working rules
- Work on a branch and open a pull request. The owner reviews and merges. Merging to `main` = live within about a minute.
- Before pushing, check that the required files below are still in `site/`.
- This repo is **public**. Never commit secrets, API keys, customer data, or paid study material (PDFs, mock exams). Only public page content belongs here.
- Do not put the owner's real name anywhere. The public brand is "Edge 4 Exams Singapore" (also "Edge4Exams").

## Files that must always be in `site/` (never remove)
- `google9b9b5686a32dca00.html`: Google Search Console verification. Deleting it breaks verification.
- `robots.txt`, `sitemap.xml`
- `llms.txt`, `llms-full.txt`, one `<page>.md` Markdown copy per exam page, and `_headers` (marks the HTML page as canonical for each `.md` copy)

## Brand ("University press" look, owner's choice 29 Nov 2026; teal and gold are retired)
- Paper `#f6f3ec` background, ink `#13233f` text and covers, accent blue `#1b3a8a` for buttons, links and bundle covers. White `#fff` cards, lines `#d8d1c2`.
- Type: Source Serif 4 for headings, Inter for body text (Google Fonts, loaded in `head()`).
- **Logo: "The Ledger"** (owner's pick, 29 Nov 2026): an E made of three ruled bars cut on the right edge, middle bar in the accent colour, with the wordmark "Edge 4 Exams" in Inter 800. Inline as `MARK_SVG` in `build_site.py` (middle bar follows `--accent`, so it turns rust on PSLE pages). Files: `static/img/logo.svg` (mark), `favicon.svg`, `favicon-32.png`, `logo-64.png`, `apple-touch-icon.png`, `logo-512.png` (square ink icon). Never put teal or gold back.
- PSLE section keeps its own warmer variant: cream `#fbf6e9` with rust `#9a4320` (set by `.psle` in the CSS).
- Product covers on the site are typographic CSS covers (`cover()` in `build_site.py`, text from `LABELS`). The `*-thumb.webp` files (used in Product JSON-LD) were redrawn in the Ledger style on 29 Nov 2026 to match the new 1200px Gumroad thumbnails: all ink in the "CAMS format" the owner liked (small label on top, one short code set large, "Bundle" tag on bundles), rust for the two PSLE products.
- Share images `og-*.jpg` were redrawn in the new look (paper, logo, serif title, ink cover). `og-bank.jpg` is unused and still old.
- Still teal, to be replaced: the two teaser images and Math Island's own styles. Gumroad thumbnails were redrawn 29 Nov 2026; the owner uploads them on Gumroad.
- Home page: search bar in the hero (`SEARCH_ALIASES` maps typed codes like M9, BCP, CM-CIS to pages; `/?q=` works too), featured CGI bundle, "Most bought" (CM-CIS, ComGI: the real sellers), then all licensing exams.
- Prices on the site are written `S$34`. Store: https://edge4examsg.gumroad.com (product links `/l/<slug>`).

## Content rules
- Every question is original. Never use leaked or real exam questions, or copied textbook content.
- Only state facts about a pack that are true of the live Gumroad listing.
- Independent study aids: not affiliated with SCI, IBF, MAS, CEA or ACAMS.

## AI visibility (owner's standing rule)
- Humans and bots see the same content. Never cloak or hide content that only crawlers can see.
- Every exam page gets a plain Markdown copy (`site/<page>.md`) and an entry in `llms.txt`. `build_site.py` does this automatically for pages in `PAGES`; hand-built pages need them added too.
- Getting mentioned on pages AI already cites (forums, Lemon8, blogs) matters more than adding more pages here.

## Copy check (owner's standing rule, 6 Dec 2026)
Run it on every headline, label, title, button and caption before shipping, including product covers.
- Read it cold, at a glance, as a stranger with no context. It must say one clear thing.
- Check every other meaning of each word ("order", "cover", "pass", "plan", "free"). If any reading is wrong or odd, rewrite it. ("Buying order" read as placing a purchase order; it became "What to buy first".)
- It must be a phrase a person would say out loud, naming the reader's task or benefit, not an internal label or a noun stack.
- Plain words, no slogans or hype.
- Write three options and pick the clearest, not the cleverest.
