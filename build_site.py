#!/usr/bin/env python3
"""Builds the Edge 4 Exams hub site (edge4exams.com) into ./site/.

Run: python3 build_site.py   (standard library only, no installs needed)
Everything in ./static/ is copied into the site as-is (images, extra files).
The GitHub Action runs this on every push to main and deploys ./site/ to Cloudflare Pages.
"""
import re, json, os, shutil, html

BASE = "https://edge4exams.com"
STORE = "https://edge4examsg.gumroad.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")
STATIC = os.path.join(HERE, "static")
TODAY = "2026-12-04"

def g(slug):
    return f"{STORE}/l/{slug}"

# Each exam page. Only facts already stated in the live listings are used.
PAGES = [
    dict(
        path="psle-math", short="PSLE Math", common_faq=False, topics_label="Methods covered", faq_label="PSLE Math questions parents ask",
        title="PSLE Math Heuristics Pack for P6: 27 Methods with Bar Models",
        desc="P6 PSLE Math heuristics pack: 27 problem-solving methods, each with a worked example, bar model diagrams, common mistakes, practice questions and a full answer key. Instant PDF download.",
        h1="PSLE Math heuristics pack for P6 (27 methods)",
        intro="Most PSLE Math word problems can be solved with one of 27 methods. This pack teaches each one with a fully worked example and a bar model drawn to the exact numbers, then gives your child a practice question to try alone.",
        topics=["Models and before-after: part-whole, comparison, constant total, constant difference, constant part",
                "Fractions, ratio and percentage: equal fractions, remainder concept, repeated identity, equal stage, percentage change",
                "Number methods: excess and shortage, supposition, grouping, guess and check, working backwards",
                "Patterns, geometry and speed: systematic listing, patterns, overlapping areas, meeting and catching up, averages",
                "Advanced PSLE methods: units and parts, percentage transfer, simultaneous concept, number \u00d7 value, supposition with a penalty, work rate, gap and difference"],
        inside=["27 problem-solving heuristics, each with a fully worked PSLE-style example",
                "14 bar models and diagrams, drawn to the exact numbers in each question",
                "\"Spot it when\" clue words, so your child knows which method to use",
                "The most common mistake for each method",
                "27 practice questions with a full answer key"],
        products=[("P6 Math Heuristics Pack: 27 Methods with Bar Models", "S$29", "p6-math-heuristics", None)],
        maker=("Why I made this", "I'm a parent, not a teacher. I noticed you can get through every exam by spotting which method a question needs. This pack teaches your child to do the same. Each method comes with the clue words that tell you when to use it, so they're never staring at a question with no idea where to start."),
        how=("How it works", "At first, every word problem feels new, and kids freeze. With practice, they start to recognise the type of question, and the right method comes to mind on its own, like an experienced driver who no longer thinks about changing gears. That's what this pack trains: spot the clue words, pick the method, and know the one mistake to avoid."),
        free=("Free sample: 3 PSLE Math methods with bar models", "free-psle-math-sample", "Not sure yet? Try 3 of the 27 methods first, each with a worked example, bar model and practice question. Free 4-page PDF."),
        faq=[("Are these real PSLE questions?", "No. Every question is original and uses the problem-solving heuristics taught in Singapore primary schools. We never use real or copied exam papers."),
             ("Who is it for?", "P6 students preparing for PSLE Math, and P5 students who are starting on word-problem heuristics."),
             ("How should my child use it?", "One method a day for about four weeks: read the worked example together, cover the solution, let your child redo it alone, then try the practice question."),
             ("How do I get the file?", "Checkout is on Gumroad. You get an instant PDF download you can print or use on a tablet.")],
        related=[],
    ),
    dict(
        path="cmfas-m8", short="CMFAS M8",
        title="CMFAS M8 Notes and 50-Question Mock Exam (2026)",
        desc="CMFAS M8 (collective investment schemes) study notes, fund calculation guide, a 20-item trap list and a 50-question original mock exam. Instant PDF from Edge 4 Exams.",
        h1="CMFAS M8 exam notes and mock exam (2026)",
        intro="M8 is the paper you need to advise on unit trusts and other collective investment schemes: 50 questions in 1 hour, and you need 70%. Fund parties, authorised vs recognised schemes and sales-charge sums catch out a lot of candidates.",
        topics=["Investment basics, unit trusts and VCCs", "Fund manager vs trustee, and fund types", "ETFs and REITs", "The SFA and the Code on CIS", "Pricing, charges, CPFIS and advising clients"],
        inside=["11 pages of shortcut notes", "Calculation Decoder with 5 worked examples: NAV, sales charges, total return, dollar-cost averaging and the Sharpe ratio", "M8 Trap List: 20 wrong answers that look right", "Full 50-question mock exam in the real format, with answers and explanations", "One-page summary sheet"],
        products=[("CMFAS M8 Complete Pack", "S$34", "m8", "m8-thumb.png"), ("CM-CIS Bundle: M8 + M8A", "S$49", "cmcis", "cmcis-bundle-thumb.png")],
        faq=[("How many questions are in the CMFAS M8 exam?", "M8 has 50 multiple-choice questions in 1 hour, and the pass mark is 70%."),
             ("What is CM-CIS?", "CM-CIS combines M8 and M8A. The CM-CIS Bundle gives you both complete packs, 100 practice questions in total, for less than buying them separately.")],
        related=["cmfas-m8a", "cmfas-m9", "cmfas-res5"],
    ),
    dict(
        path="cmfas-m8a", short="CMFAS M8A",
        title="CMFAS M8A Notes and 50-Question Mock Exam (2026)",
        desc="CMFAS M8A notes on derivatives, structured funds and CPPI, with worked payoffs, a 20-item trap list and a 50-question original mock exam. Instant PDF from Edge 4 Exams.",
        h1="CMFAS M8A exam notes and mock exam (2026)",
        intro="M8A is the paper for funds that use derivatives and structured payoffs: 50 questions in 1 hour, and you need 70%. Options, CPPI and leveraged ETFs are where most marks are lost.",
        topics=["Structured funds, capital protection vs capital guarantee", "Forwards, futures, options, swaps and CDS", "Code on CIS derivative limits", "CPPI vs OBPI and hedge-fund strategies", "Leveraged, inverse and synthetic products, and suitability"],
        inside=["10 pages of shortcut notes", "Calculation Decoder with worked payoffs: calls, puts, time value, capped participation, CPPI exposure and daily-reset decay", "M8A Trap List: 20 wrong answers that look right", "Full 50-question mock exam in the real format, with answers and explanations", "One-page summary sheet"],
        products=[("CMFAS M8A Complete Pack", "S$29", "m8a", "m8a-thumb.png"), ("CM-CIS Bundle: M8 + M8A", "S$49", "cmcis", "cmcis-bundle-thumb.png")],
        faq=[("How many questions are in the CMFAS M8A exam?", "M8A has 50 multiple-choice questions in 1 hour, and the pass mark is 70%."),
             ("Do I need M8 before M8A?", "Many candidates take them together as CM-CIS. The CM-CIS Bundle covers both papers with 100 practice questions.")],
        related=["cmfas-m8", "cmfas-m9a", "cmfas-res5"],
    ),
    dict(
        path="cmfas-m9", short="CMFAS M9",
        title="CMFAS M9 Notes and 100-Question Mock Exam (2026)",
        desc="CMFAS M9 study notes, ILP calculation guide, exam trap list and a 100-question original mock exam. Instant PDF download from Edge 4 Exams Singapore.",
        h1="CMFAS M9 exam notes and mock exam (2026)",
        intro="M9 (Life Insurance and Investment-Linked Policies) is the paper every life insurance adviser in Singapore must pass: 100 questions in 2 hours, and you need 70%. The ILP calculations chapter is where many candidates lose marks.",
        topics=["Term, whole life and endowment policies", "Participating policies and bonuses", "Investment-linked policies (ILPs) and ILP calculations", "Underwriting and policy services", "Contract law, agency and nominations"],
        inside=["12 pages of shortcut notes covering all 17 chapters", "ILP calculations worked step by step, plus a Calculation Decoder", "M9 Trap List: 20 wrong answers that look right", "Full 100-question mock exam in the real format, with answers and explanations", "One-page formula and numbers sheet"],
        products=[("CMFAS M9 Complete Pack", "S$34", "m9", "m9-thumb.png"), ("CM-LIP Bundle: M9 + M9A", "S$45", "cmlip", "cmlip-bundle-thumb-v2.png")],
        faq=[("How many questions are in the CMFAS M9 exam?", "M9 has 100 multiple-choice questions in 2 hours, and the pass mark is 70%."),],
        related=["cmfas-m9a", "cmfas-res5", "cmfas-hi"],
    ),
    dict(
        path="cmfas-m9a", short="CMFAS M9A",
        title="CMFAS M9A Notes and 50-Question Mock Exam (2026)",
        desc="CMFAS M9A notes on structured ILPs, options and futures, with worked payoffs, a trap list and a 50-question original mock exam. Instant PDF from Edge 4 Exams.",
        h1="CMFAS M9A exam notes and mock exam (2026)",
        intro="M9A is the paper you need to advise on structured investment-linked policies: 50 questions in 1 hour, and you need 70%. Options, futures and \"capital protected vs capital guaranteed\" catch out a lot of candidates.",
        topics=["Structured products and their risks", "Forwards, futures and swaps", "Calls and puts with worked payoffs", "Structured ILPs", "Suitability and case-study questions"],
        inside=["8 pages of shortcut notes", "Calculation Decoder for derivatives questions", "M9A Trap List: 15 wrong answers that look right", "Full 50-question mock exam in the real format, with answers and explanations", "One-page summary sheet"],
        products=[("CMFAS M9A Complete Pack", "S$24", "m9a", "m9a-thumb-v2.png"), ("CM-LIP Bundle: M9 + M9A", "S$45", "cmlip", "cmlip-bundle-thumb-v2.png")],
        faq=[("How many questions are in the CMFAS M9A exam?", "M9A has 50 multiple-choice questions in 1 hour, and the pass mark is 70%."),
             ("What is CM-LIP?", "CM-LIP combines M9 and M9A in one sitting. The CM-LIP Bundle gives you both complete packs, 150 practice questions in total, at a lower price than buying them separately.")],
        related=["cmfas-m9", "cmfas-res5", "cmfas-hi"],
    ),
    dict(
        path="cmfas-res5", short="CMFAS RES5",
        title="CMFAS RES5 (formerly M5) Notes and 150-Q Mock Exam (2026)",
        desc="CMFAS RES5 study notes on the FAA, fair dealing, FIDReC and ethics, a 20-item trap list and a 150-question original mock exam (Part I and Part II).",
        h1="CMFAS RES5 (formerly M5) exam notes and mock exam (2026)",
        intro="RES5 (Rules and Regulations for Financial Advisory Services) is one of the toughest CMFAS papers. You need 75% on Part I and 80% on Part II in the same sitting, or you resit everything. There are no calculation questions.",
        topics=["The Financial Advisers Act (FAA) framework", "Representative rules, disclosure and recommendations", "Balanced scorecard and fair dealing", "FIDReC, AML/CFT and PDPA", "Market misconduct, ethics and skills"],
        inside=["21 pages of shortcut notes in 6 chapters", "RES5 Trap List: 20 wrong answers that look right", "Full 150-question mock exam: 110 Part I and 40 Part II questions, with answers and explanations", "40 extra practice questions inside the notes", "One-page numbers sheet"],
        products=[("CMFAS RES5 Exam Notes and Mock", "S$39", "res5", "res5-thumb.png"), ("RES5 Paper 2 Rescue Set (for Part II retakers)", "S$25", "res5-paper-2-rescue", "res5-rescue-thumb.png"), ("New Adviser Complete Set: RES5 + M9 + M9A + HI", "S$79", "newadviser", "newadviser-thumb.png")],
        faq=[("What is the pass mark for CMFAS RES5?", "You need 75% on Part I and 80% on Part II, both in the same sitting."),
             ("Do I need a calculator for RES5?", "No. RES5 has no calculation questions."),
             ("I passed Part I but failed Part II. What should I get?", "The RES5 Paper 2 Rescue Set (S$25): a method for the \"BEST action\" questions, notes on all 14 Paper 2 chapters, a Part I refresher and 50 practice questions. Part I has to be passed again in the same sitting, so revise it too.")],
        related=["cmfas-m9", "cmfas-hi", "cmfas-res1b-cm-eip"],
    ),
    dict(
        path="cmfas-hi", short="CMFAS HI",
        title="CMFAS HI Health Insurance Exam Notes and Questions (2026)",
        desc="CMFAS HI (Health Insurance) notes in two parts: critical illness, disability income, long-term care, MediShield Life and Integrated Shield Plans, with 80 practice questions and a trap list.",
        h1="CMFAS HI (Health Insurance) exam notes (2026)",
        intro="The HI paper covers health insurance in Singapore. These notes were written by a former adviser who specialised in critical illness planning for 9 years, and are split into two parts so you can study one topic block at a time.",
        topics=["Critical illness insurance (LIA CI Framework 2024)", "Disability income insurance", "Long-term care and CareShield Life", "Healthcare financing, MediShield Life and MediSave", "Integrated Shield Plans, riders and group medical"],
        inside=["Part 1 (17 pages): critical illness, disability income and long-term care, with 40 practice questions", "Part 2 (18 pages): healthcare financing, MediShield Life, Integrated Shield Plans and group medical, with 40 practice questions", "HI Trap List: 25 wrong answers that look right", "Every answer explained"],
        products=[("HI Complete Bundle: Parts 1 and 2 + Trap List", "S$25", "hibundle", "hi-bundle-thumb.png"), ("HI Exam Notes Part 1", "S$16", "hi1", "hi-part1-thumb.png"), ("HI Exam Notes Part 2", "S$16", "hi2", "hi-part2-thumb.png"), ("HI Exam Trap List", "S$8", "hitraps", "hi-traps-thumb.png")],
        faq=[("Are the HI notes updated for 2026?", "Yes. They reflect the LIA Critical Illness Framework 2024 and the Integrated Shield Plan rider rules that apply from 1 April 2026.")],
        related=["cmfas-m9", "cmfas-res5", "sci-cgi"],
    ),
    dict(
        path="cmfas-res1b-cm-eip", short="CMFAS RES1B and CM-EIP",
        title="CMFAS RES1B and CM-EIP (formerly M1B, M6) Notes and Mocks",
        desc="Trading licence prep: CMFAS RES1B and CM-EIP shortcut notes, trap lists, formula sheet and 150 original mock exam questions. Instant PDF from Edge 4 Exams.",
        h1="CMFAS RES1B and CM-EIP (formerly M1B and M6) exam notes and mock exams",
        intro="To deal in securities at a non-exchange member firm you need RES1B and CM-EIP. RES1B is 60 questions and needs 75%, so you can miss only 15. CM-EIP is 90 questions in 2.5 hours, and you need 63 right.",
        topics=["RES1B: regulators, CMS licensing and representatives", "RES1B: accredited investors, CKA and CAR, best execution, client money", "RES1B: market misconduct offences, ethics and AML/CFT", "CM-EIP: equities, bonds and portfolio management", "CM-EIP: unit trusts, ETFs, REITs and FX, with calculations"],
        inside=["RES1B: 13 pages of notes, 20-item trap list, one-page rules summary and a 60-question mock", "CM-EIP: 14 pages of notes, 20-item trap list, Calculation Decoder, formula sheet and a 90-question mock", "Answers and explanations for every question"],
        products=[("Trading Licence Bundle: RES1B + CM-EIP", "S$59", "trading", "trading-bundle-thumb.png")],
        faq=[("What is the pass mark for RES1B?", "75%. You can miss at most 15 of the 60 questions."),
             ("How many questions are in CM-EIP?", "90 questions in 2.5 hours. You need 63 correct to pass.")],
        related=["cmfas-res5", "cmfas-m9", "cams-exam"],
    ),
    dict(
        path="sci-cgi", short="SCI BCP, PGI and ComGI",
        title="SCI BCP, PGI and ComGI Notes and Mock Exams (2026)",
        desc="Certificate in General Insurance (CGI) prep: SCI BCP, PGI and ComGI shortcut notes with a 50-question original mock exam for each paper. Instant PDF download.",
        h1="SCI CGI exam notes and mock exams: BCP, PGI and ComGI (2026)",
        intro="The SCI Certificate in General Insurance (CGI) is made up of three papers: BCP (Basic Insurance Concepts and Principles), PGI (Personal General Insurance) and ComGI (Commercial General Insurance). BCP is 40 questions in 45 minutes, closed book.",
        topics=["BCP: risk, insurance principles and the insurance contract", "BCP: utmost good faith, insurable interest, indemnity and proximate cause", "PGI: motor, home, travel, personal accident and other personal covers", "ComGI: property, liability, marine, engineering and other commercial covers", "Claims, underwriting and the regulatory framework"],
        inside=["Shortcut notes for each paper", "A 50-question original mock exam for each paper, with answers and explanations", "Buy one paper, or all three in the CGI Complete Bundle"],
        products=[("CGI Complete Bundle: BCP + PGI + ComGI", "S$59", "cgi", "cgi-bundle-thumb.png"), ("SCI BCP Notes + 50-Question Mock", "S$24", "bcp", "bcp-thumb.png"), ("SCI PGI Notes + 50-Question Mock", "S$24", "pgi", "pgi-thumb.png"), ("SCI ComGI Notes + 50-Question Mock", "S$24", "comgi", "comgi-thumb.png")],
        faq=[("How many questions are in the SCI BCP exam?", "BCP is 40 multiple-choice questions in 45 minutes, closed book. The mock gives you 50 questions to practise at the same pace."),],
        related=["cmfas-hi", "cmfas-res5", "cea-res-exam"],
    ),
    dict(
        path="cea-res-exam", short="CEA RES exam",
        title="CEA RES Exam Notes and Mock Exams, Paper 1 and Paper 2 (2027 Syllabus)",
        desc="Real Estate Salesperson (RES) exam prep for Singapore: Paper 1 and Paper 2 shortcut notes, trap lists and 160 original mock questions including case studies. 2027 syllabus.",
        h1="CEA RES exam notes and mock exams: Paper 1 and Paper 2",
        intro="The Real Estate Salesperson (RES) exam has two papers. Paper 1 is the law paper and Paper 2 is the practical paper. Each mock follows the real format: 60 Section A questions plus 2 case studies with 20 double-mark questions, and you need 60 out of 100.",
        topics=["Paper 1: land, estates, easements and Torrens title", "Paper 1: contract and the OTP, agency, landlord and tenant, property torts", "Paper 1: mortgages, wills and intestacy, co-ownership and planning", "Paper 2: CEA rules, AML/CFT and marketing", "Paper 2: HDB resale and renting, BSD, ABSD, SSD and loan limits"],
        inside=["Paper 1: 11 pages of notes updated for the 2027 syllabus, 20-item trap list and an 80-question mock", "Paper 2: 12 pages of notes with current rates, a Calculation Decoder with 6 worked examples, 20-item trap list and an 80-question mock", "Answers and explanations for every question"],
        products=[("CEA RES Complete Bundle: Paper 1 + 2", "S$49", "res-cea", "cea-bundle-thumb.png"), ("CEA RES Paper 1 Notes + 80-Question Mock", "S$29", "res-p1", "cea-p1-thumb.png"), ("CEA RES Paper 2 Notes + 80-Question Mock", "S$29", "res-p2", "cea-p2-thumb.png")],
        faq=[("What is the pass mark for the CEA RES exam?", "Each paper is marked out of 100 and you need 60 to pass."),
             ("Are these updated for the 2027 syllabus?", "Yes. Paper 1 includes the new topics such as Land Betterment Charge, property torts and the Residential Property Act.")],
        related=["sci-cgi", "cams-exam", "cmfas-res5"],
    ),
    dict(
        path="cams-exam", short="CAMS",
        title="CAMS Exam Notes and 100-Question Practice Exam (2026)",
        desc="CAMS (Certified Anti-Money Laundering Specialist) exam notes, trap list, acronym sheet and 100 original practice questions with explanations. Instant PDF download.",
        h1="CAMS exam notes and practice exam (2026)",
        intro="CAMS is the anti-money laundering certification awarded by ACAMS. This pack condenses the material into short notes and gives you 100 original exam-style questions to practise on.",
        topics=["Money laundering, terrorist financing and proliferation financing", "Typologies and red flags", "FATF and global standard setters", "US, EU and UK AML laws and sanctions", "Compliance programmes, CDD, EDD, PEPs, monitoring, investigations and SARs"],
        inside=["12 pages of shortcut notes", "20-item trap list and acronym sheet", "100 original exam-style questions with answers and explanations"],
        products=[("CAMS Exam Notes + 100-Question Practice Exam", "S$59", "cams", "cams-thumb.png")],
        faq=[("Is this affiliated with ACAMS?", "No. It is an independent study aid. CAMS is a certification of ACAMS.")],
        related=["cmfas-res1b-cm-eip", "cmfas-res5", "cea-res-exam"],
    ),
]
BY = {p["path"]: p for p in PAGES}

COMMON_FAQ = [
    ("Are these real exam questions?", "No. Every question is original and written in the style of the real exam. We never use leaked or copied exam content. Always read the official study text as well."),
    ("How do I get the files?", "Checkout is on Gumroad. You get an instant PDF download that works on your phone, tablet or laptop."),
    ("Who writes the material?", "A former financial adviser with 9 years in the Singapore industry."),
]

# ---------------------------------------------------------------------------
# Site sections. PSLE is kept separate from the professional licensing exams:
# its own look (cream hero), its own nav, footer and About text.
PSLE_PATHS = {"psle-math"}
# Hand-built PSLE pages kept in static/ (copied into site/ as-is). Listed here so llms.txt, _headers and sitemap.xml include them.
EXTRA_PSLE = [("math-island", "Math Island: free daily PSLE problem-sum game", "free browser game, 15 minutes a day of bar-model training (P5 and P6), no sign-up")]
def is_psle(path): return path in PSLE_PATHS

PRO_GROUPS = [("CMFAS insurance and financial advisory", ["cmfas-m8", "cmfas-m8a", "cmfas-m9", "cmfas-m9a", "cmfas-res5", "cmfas-hi"]),
              ("CMFAS trading licence", ["cmfas-res1b-cm-eip"]),
              ("SCI general insurance", ["sci-cgi"]),
              ("Property and compliance", ["cea-res-exam", "cams-exam"])]

# Images live in static/img (copied to /img/). Product thumbnails are the real Gumroad thumbnails.
SLUG_IMG = {"p6-math-heuristics": "psle-math-thumb.webp", "newadviser": "newadviser-thumb.webp", "res5-paper-2-rescue": "res5-rescue-thumb.webp"}
def img_for(slug, img):
    return "/img/" + (SLUG_IMG.get(slug) or (img or "").replace(".png", ".webp"))

OG = {"cmfas-m8": "og-m8.jpg", "cmfas-m8a": "og-m8a.jpg", "cmfas-m9": "og-m9.jpg", "cmfas-m9a": "og-m9a.jpg",
      "cmfas-res5": "og-res5.jpg", "cmfas-hi": "og-hi.jpg", "cmfas-res1b-cm-eip": "og-res1b.jpg", "sci-cgi": "og-cgi.jpg",
      "cea-res-exam": "og-cea.jpg", "cams-exam": "og-cams.jpg", "psle-math": "og-psle.jpg"}
OG_SIZE = {"og-home.jpg": (1200, 630), "og-psle.jpg": (1200, 675)}

# Public marketing images already used on Carousell/Instagram (never paid pages).
TEASER = {"cmfas-hi": ("/img/teaser-hi-traps.webp", "CMFAS HI exam traps: four wrong answers that look right, with the correct answer beside each", "A peek at the HI Trap List: the wrong answers that look right, and the truth beside each one."),
          "cmfas-m9a": ("/img/teaser-m9a-calls-puts.webp", "CMFAS M9A trick: cAll points up, pUt points down", "One of the shortcuts in the M9A pack: never mix up calls and puts again.")}

CSS = """
:root{--bg:#f6f3ec;--card:#fff;--ink:#13233f;--muted:#4a5466;--line:#d8d1c2;--tint:#efe9dc;--cream:#fbf6e9;--accent:#1b3a8a;--accent-dark:#13233f;--accent-ink:#fff;--teal:#1b3a8a;--teal-text:#1b3a8a;--gold:#1b3a8a;--gold-ink:#fff;--cover:#13233f;--cover-2:#1b3a8a;--shadow:0 10px 30px rgba(19,35,63,.10);--serif:"Source Serif 4",Georgia,"Times New Roman",serif;color-scheme:light}
.psle{--bg:#fbf6e9;--tint:#f4ead3;--accent:#9a4320;--accent-dark:#7a3215;--teal:#9a4320;--teal-text:#8a3b1b;--gold:#9a4320;--cover:#9a4320;--cover-2:#7a3215}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:var(--accent)}
a:hover{color:var(--accent-dark)}
.wrap,main{max-width:1120px;margin:0 auto;padding:0 24px}
h1,h2,h3{font-family:var(--serif)}
h1{font-size:clamp(32px,4.6vw,50px);font-weight:600;line-height:1.08;margin:0 0 14px;letter-spacing:-.015em}
h2{font-size:clamp(25px,3vw,34px);font-weight:700;line-height:1.15;margin:60px 0 8px}
h3{font-weight:700}
.sub{color:var(--muted);margin:0 0 22px}
.lead{font-size:18px;color:var(--muted);max-width:720px}.hero .tag{font-family:"Source Serif 4",Georgia,serif;font-style:italic;font-size:21px;margin:-4px 0 12px;color:var(--ink)}
.note{font-size:14px;color:var(--muted)}
.eyebrow{margin:0 0 12px;font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
/* header */
.site-head{background:var(--bg);border-bottom:1px solid var(--line)}
.site-head .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px 24px;flex-wrap:wrap;padding-top:18px;padding-bottom:18px}
.brand{display:flex;align-items:center;gap:11px;font-family:Inter,system-ui,sans-serif;font-weight:800;font-size:23px;color:var(--ink);text-decoration:none;letter-spacing:-.02em}
.brand .mark{flex:none}
.brand:hover{color:var(--ink)}
.brand .chip{font-family:Inter,system-ui,sans-serif;font-size:12px;font-weight:700;letter-spacing:.12em;color:var(--accent);border:1.5px solid var(--accent);padding:1px 8px;border-radius:999px}
nav{display:flex;gap:8px 24px;flex-wrap:wrap}
nav a{color:var(--ink);font-size:15px;font-weight:600;text-decoration:none}
nav a:hover{color:var(--accent);text-decoration:underline;text-underline-offset:4px}
/* buttons */
.btn{display:inline-block;background:var(--accent);color:var(--accent-ink);text-decoration:none;font-weight:600;padding:13px 22px;border-radius:8px;text-align:center;border:0;font-size:16px;cursor:pointer}
.btn:hover{background:var(--accent-dark);color:var(--accent-ink)}
.btn-gold{background:var(--accent);color:var(--accent-ink)}
.btn-outline{background:transparent;color:var(--accent);border:1.5px solid var(--accent)}
.btn-outline:hover{background:var(--accent);color:var(--accent-ink)}
.btn-ghost{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}
/* home hero + search */
.hero{padding:72px 0 56px;text-align:center}
.hero .wrap{max-width:900px}
.hero h1{font-weight:500;font-size:clamp(40px,6vw,74px);line-height:1.04;letter-spacing:-.02em;margin:0 0 20px}
.hero .lead{margin:0 auto 32px;max-width:660px;font-size:19px;line-height:1.55}
.search{display:flex;align-items:center;background:#fff;border:1.5px solid var(--ink);border-radius:999px;padding:6px;max-width:720px;margin:0 auto}
.search svg{margin-left:16px;flex:none}
.search input{flex:1;min-width:0;border:0;padding:14px;font:500 18px Inter,system-ui,sans-serif;outline:none;background:transparent;color:var(--ink)}
.search input::placeholder{color:#5f6675}
.search button{border-radius:999px;min-height:52px;padding:0 28px}
.search:focus-within{box-shadow:0 0 0 4px rgba(27,58,138,.18)}
.popular{margin:16px 0 0;font-size:15px;color:var(--muted)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.miss{margin:12px 0 0;font-size:15px;color:var(--ink)}
/* featured */
.feature{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center;padding:8px 0 24px}
.feature h2{margin:0 0 14px;font-size:clamp(30px,3.6vw,42px)}
.feature p{font-size:18px;line-height:1.6;color:var(--muted);margin:0 0 22px}
.feature .row{display:flex;flex-wrap:wrap;align-items:center;gap:18px}
.stack{position:relative;height:340px;max-width:460px;width:100%;margin:0 auto}
.stack .cover{position:absolute;width:58%}
.stack .s1{left:0;top:40px;transform:rotate(-6deg)}
.stack .s2{left:21%;top:0;z-index:2}
.stack .s3{left:42%;top:48px;transform:rotate(5deg);z-index:3}
/* band (white full-width section) */
.band{background:var(--card);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:56px}
.band .wrap{padding-top:8px;padding-bottom:56px}
/* typographic covers (replace the old teal thumbnails) */
.cover{aspect-ratio:1;container-type:inline-size;background:var(--cover);color:#f6f3ec;border-radius:6px;padding:9%;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 14px 32px rgba(19,35,63,.22);text-align:left}
.cover.bundle{background:var(--cover-2)}
.cover .k{font-size:11px;font-size:4.4cqw;font-weight:600;letter-spacing:.2em;text-transform:uppercase;opacity:.8}
.cover .x{display:block;font-size:13px;font-size:6cqw;font-weight:600;letter-spacing:.14em;text-transform:uppercase;margin-bottom:2cqw}
.cover .c{display:block;font-family:var(--serif);font-weight:700;font-size:44px;font-size:17cqw;line-height:.98;letter-spacing:-.01em}
.cover.long .c{font-size:32px;font-size:12.5cqw}
.cover .s{font-size:12px;font-size:5.4cqw;border-top:1px solid rgba(246,243,236,.4);padding-top:4cqw}
.cover.mini{width:68px;height:68px;flex:none;padding:8px;border-radius:5px;box-shadow:none;justify-content:center}
.cover.mini .k,.cover.mini .s,.cover.mini .x{display:none}
.exam .cover.mini .c{display:block;color:#f6f3ec;font-size:16px;line-height:1.1;font-weight:700}
.exam .cover.mini.long .c{font-size:10px}
.feature .eyebrow{font-size:13px;margin:0 0 12px}
.book{width:100%}
/* exam list */
.group{margin:28px 0 10px;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.exams{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.exam{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px;text-decoration:none;color:var(--ink);transition:border-color .15s,box-shadow .15s}
.exam:hover{border-color:var(--ink);box-shadow:var(--shadow);color:var(--ink)}
.exam b{display:block;font-family:var(--serif);font-size:19px;line-height:1.2}
.exam span{display:block;font-size:14px;color:var(--muted)}
.exam em{font-style:normal;font-size:14px;font-weight:700;color:var(--accent)}
/* picks (home) */
.picks{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:28px;margin-top:22px}
.pick{display:block;text-decoration:none;color:var(--ink)}
.pick:hover{color:var(--ink)}
.pick:hover .t{text-decoration:underline;text-underline-offset:4px}
.pick .cover{aspect-ratio:16/10}
.pick .m{margin:14px 0 4px;font-size:13px;font-weight:600;color:var(--muted)}
.pick .t{margin:0 0 6px;font-family:var(--serif);font-weight:700;font-size:23px;line-height:1.2}
.pick .d{margin:0;font-size:15px;color:var(--muted)}
.pick .d strong{color:var(--ink)}
/* product cards */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:18px;margin:18px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 18px 16px;display:flex;flex-direction:column}
.card .cover{margin:0 0 16px}
.card h3{font-size:18px;margin:0 0 6px;line-height:1.3}
.price{color:var(--ink);font-weight:700;font-size:18px;margin:0 0 14px}
.card .btn{margin-top:auto}
/* three-up facts */
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px;margin:56px 0 0}
.three b{display:block;font-family:var(--serif);font-size:22px;margin-bottom:6px}
.three p{margin:0;color:var(--muted);line-height:1.55}
/* doors / small PSLE strip */
.bookart{display:block;width:100%;max-width:300px;height:auto;margin:0 auto;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px rgba(19,35,63,.28)}
.bookcover{aspect-ratio:2/3;max-width:300px;margin:0 auto;background:#13233f;color:#f6f3ec;border-radius:4px 10px 10px 4px;padding:28px 26px;display:flex;flex-direction:column;box-shadow:0 18px 40px rgba(19,35,63,.28);border-left:10px solid #0c1830}
.bookcover .bk{font-size:11px;letter-spacing:.2em;text-transform:uppercase;opacity:.8}
.bookcover .bt{font-family:var(--serif);font-weight:700;font-size:44px;line-height:1;margin:auto 0 14px}
.bookcover .bs{font-size:14px;line-height:1.35;opacity:.9;border-top:1px solid rgba(246,243,236,.35);padding-top:12px}
.bookcover .ba{margin-top:18px;font-weight:800;letter-spacing:.06em}
.aside{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px 24px;border:1px solid var(--line);border-radius:8px;background:var(--cream);padding:20px 24px;margin-top:56px}
.aside p{margin:0;font-size:17px}
.aside b{font-family:var(--serif);font-size:21px}
/* look inside */
.peek{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,400px));gap:20px;margin:18px 0}
figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden}
figure img{width:100%;aspect-ratio:1;object-fit:cover}
figcaption{padding:14px 16px;font-size:15px;color:var(--muted)}
.peek-one{max-width:420px}
/* steps */
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;list-style:none;padding:0;margin:18px 0;counter-reset:s}
.steps li{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:20px;counter-increment:s}
.steps li::before{content:counter(s);display:block;font-family:var(--serif);font-size:30px;font-weight:700;color:var(--accent);margin-bottom:4px}
.steps b{display:block;font-size:17px;margin-bottom:4px}
.steps span{color:var(--muted);font-size:15px}
.why{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;list-style:none;padding:0;margin:18px 0}
.why li{border-top:2px solid var(--ink);padding:14px 0 0;font-weight:600}
.free{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 20px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:8px;padding:16px 20px;margin:28px 0 0}
.free p{margin:0;max-width:620px}
/* exam page */
.crumbs{font-size:14px;color:var(--muted);margin:0 0 14px}
.crumbs a{color:var(--muted)}
.phero{border-bottom:1px solid var(--line);padding:44px 0 52px}
.phero .wrap{display:grid;grid-template-columns:1.35fr .65fr;gap:44px;align-items:center}
.phero .cover{width:min(300px,100%);margin:0 auto}
.buy{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:22px}
.buy .amount{font-family:var(--serif);font-size:32px;font-weight:700}
.buy small{display:block;width:100%;color:var(--muted);font-size:14px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:32px}
.ticks{list-style:none;padding:0;margin:14px 0}
.ticks li{position:relative;padding:10px 0 10px 30px;border-bottom:1px solid var(--line)}
.ticks li::before{content:"";position:absolute;left:2px;top:17px;width:12px;height:7px;border-left:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(-45deg)}
details{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;margin:8px 0}
summary{font-weight:600;cursor:pointer}
/* PSLE section */
.psle .phero{background:var(--cream)}
.bar-fig{background:#fff;border:1px solid var(--line);border-radius:8px;padding:22px;max-width:560px}
.qcard{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--teal);border-radius:8px;padding:18px 20px;margin:18px 0;font-size:18px;max-width:720px}
.qcard .tag{display:block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--teal-text);margin-bottom:6px}
.qcard mark{background:#fbe7a6;color:#1f1a05;padding:0 3px;border-radius:4px}
.tryfirst{background:var(--tint);border-radius:8px;padding:12px 16px;max-width:720px}
[hidden]{display:none!important}
.bar-live{background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px;max-width:440px;margin:18px 0}
.walk{list-style:none;padding:0;margin:0;max-width:720px;counter-reset:w}
.walk li{counter-increment:w;position:relative;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px 12px 54px;margin:10px 0}
.walk li::before{content:counter(w);position:absolute;left:14px;top:12px;width:28px;height:28px;border-radius:50%;background:var(--teal);color:#fff;font-weight:700;text-align:center;line-height:28px}
.walk li b{display:block}
.walk li.ans{border:2px solid var(--accent)}
.ctrl{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
.tiles{list-style:none;padding:0;margin:18px 0;display:grid;gap:12px;max-width:720px}
.tiles a{display:block;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px 18px;text-decoration:none;color:var(--ink)}
.tiles a:hover{border-color:var(--ink)}
.tiles b{display:block;font-family:var(--serif);font-size:20px;color:var(--ink)}
.tiles .new{display:inline-block;font-family:Inter,system-ui,sans-serif;font-size:12px;font-weight:700;background:var(--accent);color:#fff;border-radius:999px;padding:1px 9px;margin-left:8px;vertical-align:3px}
/* practice pages */
.facts{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:0 0 8px}
.facts div{background:var(--card);padding:12px 14px}
.facts dt{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.facts dd{margin:2px 0 0;font-family:var(--serif);font-weight:700;font-size:19px}
.nightbefore{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:8px;padding:4px 22px 20px;margin:36px 0;max-width:900px}
.nightbefore ol{padding-left:22px}.nightbefore li{margin:6px 0}
.quiz{list-style:none;padding:0;margin:18px 0;counter-reset:q;max-width:780px}
.quiz>li{counter-increment:q;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 20px;margin:14px 0;scroll-margin-top:20px}
.quiz .stem{margin:0 0 10px;font-size:17px}
.quiz .stem::before{content:"Q" counter(q) ". ";font-family:var(--serif);font-weight:700;color:var(--accent)}
.opts{list-style:none;padding:0;margin:0 0 10px;display:grid;gap:6px}
.opts li{border:1px solid var(--line);border-radius:6px;padding:8px 12px}
.opts b{display:inline-block;width:22px;color:var(--accent)}
.quiz details{margin:0;border:0;padding:0;background:transparent}
.quiz summary{color:var(--accent);font-weight:600}
/* footer */
.site-foot{margin-top:80px;border-top:1px solid var(--line)}
.site-foot .wrap{padding-top:36px;padding-bottom:44px}
.fcols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px}
.fcols h4,h3.fh{margin:0 0 8px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-family:Inter,system-ui,sans-serif;font-weight:700}
.fcols ul{list-style:none;padding:0;margin:0}
.fcols li{margin:4px 0;font-size:15px}
.fcols a{color:var(--ink)}
@media (max-width:860px){
 .feature,.phero .wrap,.cols,.fcols{grid-template-columns:1fr}
 .feature{gap:24px}
 .stack{height:280px;max-width:360px}
 .phero .cover{width:220px}
 .hero{padding:48px 0 40px}
}
@media (max-width:560px){
 .wrap,main{padding:0 18px}
 .search input{font-size:16px;padding:12px 8px}
 .hero .eyebrow{font-size:12px;letter-spacing:.12em}
 .search svg{margin-left:10px}
 .search button{padding:0 18px;min-height:48px}
 .grid{grid-template-columns:repeat(2,1fr);gap:12px}
 .card{padding:12px}
 .stack{height:230px;max-width:300px}
}
.opts label{display:block;cursor:pointer}
.opts input{margin-right:8px;accent-color:var(--accent)}
.opts li.right{border-color:#2e7d32;background:#eef7ee}
.opts li.wrong{border-color:#b3261e;background:#fbeeee}
.score{margin:18px 0;display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;background:var(--ink);color:#fff;border-radius:8px;padding:14px 18px;max-width:780px}
.score .btn{background:#fff;color:var(--ink)}
#result{font-weight:600}
.tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.06em;color:var(--accent);border:1px solid var(--line);border-radius:4px;padding:1px 6px;margin-bottom:6px}
.article{max-width:760px}
.article h2{margin-top:34px}
.article p,.article li{font-size:17px;line-height:1.65}
.article table{border-collapse:collapse;width:100%;margin:14px 0;font-size:15px;background:var(--card)}
.article th,.article td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
.article th{background:#efeadf}
.byline{color:#5a6478;font-size:14px}

"""

def esc(s): return html.escape(s, quote=True)

def head(title, desc, canonical, jsonld, md=None, og="og-home.jpg", psle=False, hero=""):
    alt = f'\n<link rel="alternate" type="text/markdown" href="{md}">' if md else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in jsonld)
    w, h = OG_SIZE.get(og, (1200, 675))
    if psle:
        nav = f'<a href="/psle-math/">PSLE Math</a><a href="/psle-math/#inside">What\'s inside</a><a href="/math-island/">Free game</a><a href="{g("p6-math-heuristics")}">Buy the pack</a>'
        chip = '<span class="chip">PSLE</span>'
    else:
        nav = f'<a href="/#exams">Licensing exams</a><a href="/find/">Find my pack</a><a href="/#how">How it works</a><a href="/psle-math/">PSLE Math</a><a href="{STORE}">Store</a>'
        chip = ""
    return f"""<!doctype html><html lang="en-SG"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">{alt}
<meta name="theme-color" content="#f6f3ec">
<meta property="og:type" content="website"><meta property="og:site_name" content="Edge 4 Exams Singapore"><meta property="og:locale" content="en_SG">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{BASE}/img/{og}"><meta property="og:image:width" content="{w}"><meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/img/{og}">
<link rel="icon" type="image/svg+xml" href="/img/favicon.svg"><link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700&display=swap">
<link rel="stylesheet" href="/style.css">{ld}</head><body{' class="psle"' if psle else ''}>
<header class="site-head"><div class="wrap"><a class="brand" href="{'/psle-math/' if psle else '/'}">{MARK_SVG}Edge 4 Exams{chip}</a><nav>{nav}</nav></div></header>{hero}<main>"""

def foot(psle=False, chat=True):
    if psle:
        return f"""</main><footer class="site-foot"><div class="wrap"><div class="fcols">
<div><h3 class="fh">Edge 4 Exams · PSLE</h3><p class="note">Clear, worked methods for PSLE Math, drawn as bar models and diagrams. Checkout and instant PDF download on Gumroad.</p></div>
<div><h3 class="fh">PSLE</h3><ul><li><a href="/psle-math/">PSLE Math heuristics (P6)</a></li><li><a href="{g('p6-math-heuristics')}">Buy the pack</a></li><li><a href="/try/">Try a PSLE-level question</a></li></ul></div>
<div><h3 class="fh">Follow</h3><ul><li><a href="https://www.tiktok.com/@edge4exams">TikTok @edge4exams</a></li><li><a href="https://www.instagram.com/edge4exams/">Instagram @edge4exams</a></li><li><a href="/math-island/">Math Island: free game</a></li></ul></div>
<div><h3 class="fh">More</h3><ul><li><a href="/">Edge 4 Exams home</a></li><li><a href="/llms.txt">Plain-text index (llms.txt)</a></li></ul></div></div>
<p class="note">Questions? Email <a href="mailto:info@edge4exams.com">info@edge4exams.com</a></p>
<p class="note">Independent study aid. Not affiliated with MOE or SEAB. Original questions, not real exam questions.</p></div></footer></body></html>"""
    exam_links = "".join(f'<li><a href="/{p}/">{esc(BY[p]["short"])}</a></li>' for _, ps in PRO_GROUPS for p in ps)
    w = widget() if chat else ""
    return w + f"""</main><footer class="site-foot"><div class="wrap"><div class="fcols">
<div><h3 class="fh">Edge 4 Exams Singapore</h3><p class="note"><strong>Edge 4 Exams</strong> (also written Edge4Exams) makes short notes, trap lists and full-length original mock exams for Singapore licensing exams. Written by a former financial adviser with 9 years in the industry. Checkout and downloads are on our <a href="{STORE}">Gumroad store</a>.</p></div>
<div><h3 class="fh">Exams</h3><ul>{exam_links}</ul></div>
<div><h3 class="fh">More</h3><ul><li><a href="{STORE}">Store</a></li><li><a href="/guides/">Free guides</a></li><li><a href="/spread-before-you-stack/">Book: Spread Before You Stack</a></li><li><a href="/cmfas-sample-quiz/">Free sample quiz</a></li><li><a href="/llms.txt">Plain-text index (llms.txt)</a></li><li><a href="/psle-math/">Primary school: PSLE Math</a></li></ul></div></div>
<p class="note">Questions? Email <a href="mailto:info@edge4exams.com">info@edge4exams.com</a></p>
<p class="note">Independent study aids. Not affiliated with SCI, IBF, MAS, CEA, ACAMS or any exam body. Original questions, not real exam questions.</p></div></footer></body></html>"""

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Edge 4 Exams Singapore",
       "alternateName": ["Edge4Exams", "Edge 4 Exams", "Edge for Exams"], "url": BASE + "/",
       "logo": BASE + "/img/logo-512.png", "sameAs": [STORE + "/", "https://www.tiktok.com/@edge4exams", "https://www.instagram.com/edge4exams/"]}

BUNDLES = {"newadviser", "cmcis", "bank-starter", "cmlip", "hibundle", "trading", "cgi", "res-cea"}
LABELS = {"m8":("CMFAS","M8","Notes + 50-Q mock"),"m8a":("CMFAS","M8A","Notes + 50-Q mock"),"cmcis":("CM-CIS","M8 + M8A","Bundle, 100 Qs"),"bank-starter":("BANK STARTER","6 papers","480 Qs"),
 "m9":("CMFAS","M9","Notes + 100-Q mock"),"m9a":("CMFAS","M9A","Notes + 50-Q mock"),"cmlip":("CM-LIP","M9 + M9A","Bundle, 150 Qs"),
 "res5":("CMFAS","RES5","Notes + 150-Q mock"),"res5-paper-2-rescue":("CMFAS RES5","Paper 2","Rescue set, 50 Qs"),"newadviser":("NEW ADVISER","4 papers","RES5 M9 M9A HI"),"all-exams":("ALL EXAMS","14 papers","CMFAS SCI CEA CAMS"),"hibundle":("CMFAS","HI","Notes + 80 Qs + traps"),"hi1":("CMFAS HI","Part 1","Notes + 40 Qs"),"hi2":("CMFAS HI","Part 2","Notes + 40 Qs"),
 "hitraps":("CMFAS HI","Traps","25 trap answers"),"trading":("CMFAS","RES1B + EIP","Bundle, 150 Qs"),"cgi":("SCI CGI","BCP PGI ComGI","Bundle, 150 Qs"),
 "bcp":("SCI","BCP","Notes + 50-Q mock"),"pgi":("SCI","PGI","Notes + 50-Q mock"),"comgi":("SCI","ComGI","Notes + 50-Q mock"),
 "res-cea":("CEA RES","P1 + P2","Bundle, 160 Qs"),"res-p1":("CEA RES","Paper 1","Notes + 80-Q mock"),"res-p2":("CEA RES","Paper 2","Notes + 80-Q mock"),"cams":("ACAMS","CAMS","Notes + 100 Qs"),
 "p6-math-heuristics":("PSLE","P6 Math","27 methods, bar models"),
 "spread-checklist":("FREE","What to buy first","1-page insurance checklist")}

MARK_SVG = ('<svg class="mark" viewBox="0 0 120 120" width="30" height="30" aria-hidden="true">'
            '<path d="M8 10H112L100 32H8Z" fill="currentColor"/><path d="M8 49H86L74 71H8Z" style="fill:var(--accent)"/>'
            '<path d="M8 88H112L100 110H8Z" fill="currentColor"/></svg>')

def cover(slug, label=None, cls="", mini=False):
    """Typographic cover in the brand palette (replaces the old teal Gumroad thumbnails on the site)."""
    fam, code, sub = LABELS[slug]
    kind = " bundle" if slug in BUNDLES else ""
    long_ = " long" if len(code) > 7 else ""
    extra = (" " + cls) if cls else ""
    aria = f' role="img" aria-label="{esc(label)}"' if label else ' aria-hidden="true"'
    if mini:
        return f'<div class="cover mini{kind}{long_}"{aria}><span class="c">{esc(code)}</span></div>'
    return (f'<div class="cover{kind}{long_}{extra}"{aria}><span class="k">Edge 4 Exams</span>'
            f'<span><span class="x">{esc(fam)}</span><span class="c">{esc(code)}</span></span><span class="s">{esc(sub)}</span></div>')

def book(slug, img, alt, eager=False, cls=""):
    return cover(slug, alt, cls)

def cards(products):
    out = ['<div class="grid">']
    for name, price, slug, img in products:
        out.append(f'<div class="card">{book(slug, img, name + " cover")}'
                   f'<h3>{esc(name)}</h3><p class="price">{price}</p><a class="btn" href="{g(slug)}">View on Gumroad</a></div>')
    out.append("</div>")
    return "".join(out)

def exam_card(path):
    p = BY[path]; name, price, slug, img = p["products"][0]
    low = min(int(x[1].replace("S$", "")) for x in p["products"])
    sub = LABELS[slug][2]
    first = int(price.replace("S$", ""))
    if low < first:  # several packs at different prices: don't pair the bundle's label with the cheapest price
        sub = f"Notes + mocks · {len(p['products'])} packs"
    return (f'<a class="exam" href="/{path}/">{cover(slug, mini=True)}'
            f'<div><b>{esc(p["short"])}</b><span>{esc(sub)}</span><em>from S${low}</em></div></a>')

def product_ld(p):
    items = []
    for name, price, slug, img in p["products"]:
        items.append({"@context": "https://schema.org", "@type": "Product", "name": name,
                      "description": p["desc"], "image": BASE + img_for(slug, img),
                      "brand": {"@type": "Brand", "name": "Edge 4 Exams"},
                      "offers": {"@type": "Offer", "price": price.replace("S$", ""), "priceCurrency": "SGD",
                                 "availability": "https://schema.org/InStock", "url": g(slug)}})
    return items

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ---- Plain Markdown copies for AI assistants (same content humans see; never hidden) ----
ABOUT_PRO = ("Edge 4 Exams Singapore (also written Edge4Exams) makes short notes, trap lists and full-length original mock exams "
             "for Singapore licensing exams: CMFAS, SCI, CEA RES and CAMS. Written by a former financial adviser with 9 years in the "
             "Singapore industry. Checkout and instant PDF downloads are on Gumroad: " + STORE + "/ . "
             "Independent study aids, not affiliated with SCI, IBF, MAS, CEA or ACAMS. Every question is original; no leaked or real exam questions.")
ABOUT_PSLE = ("Edge 4 Exams also makes PSLE Math material for Primary 6: problem-solving methods with worked examples and bar models. "
              "Checkout and instant PDF download on Gumroad. Independent study aid, not affiliated with MOE or SEAB. Every question is original.")
ABOUT_MD = ABOUT_PRO  # kept for compatibility

def page_faqs(p):
    return p["faq"] + (COMMON_FAQ if p.get("common_faq", True) else [])

def md_page(p):
    url = f"{BASE}/{p['path']}/"
    L = [f"# {p['h1']}", "", f"Web page: {url}", "", p["intro"], "", "## Packs and prices", ""]
    for name, price, slug, img in p["products"]:
        L.append(f"- **{name}**: {price}, instant PDF. Buy: {g(slug)}")
    if p.get("free"):
        L += ["", f"**{p['free'][0]}** (free, S$0+): {p['free'][2]} Download: {g(p['free'][1])}"]
    L += ["", "## What's in the pack", ""] + [f"- {x}" for x in p["inside"]]
    for key in ("maker", "how"):
        if p.get(key):
            L += ["", f"## {p[key][0]}", "", p[key][1]]
    L += ["", f"## {p.get('topics_label', 'Topics covered')}", ""] + [f"- {x}" for x in p["topics"]]
    L += ["", f"## {p.get('faq_label', p['short'] + ' questions people ask')}", ""]
    for q, a in page_faqs(p):
        L += [f"**{q}**", "", a, ""]
    if p["related"]:
        L += ["## Other exams", ""] + [f"- [{BY[r]['title']}]({BASE}/{r}.md)" for r in p["related"]] + [""]
    L += ["## About", "", ABOUT_PSLE if is_psle(p["path"]) else ABOUT_PRO, ""]
    return "\n".join(L)

def llms_txt():
    L = ["# Edge 4 Exams Singapore", "", "> " + ABOUT_PRO, "",
         "Each page has a plain Markdown copy (same content as the web page).", "", "## Professional licensing exams", ""]
    for p in PAGES:
        if is_psle(p["path"]): continue
        prices = ", ".join(f"{n} {pr}" for n, pr, s, i in p["products"])
        if p.get("free"): prices += f"; {p['free'][0]} free (S$0+), {g(p['free'][1])}"
        L.append(f"- [{p['title']}]({BASE}/{p['path']}.md): {prices}")
    L += ["", f"- New Adviser Complete Set (RES5, M9, M9A, HI): S$79, {g('newadviser')}", f"- Bank Starter Pack (RES5, M8, M8A, M9, M9A, HI): S$99, {g('bank-starter')}", "", "## Free practice questions (original, with worked answers)", ""]
    L += [f"- [{pr['h1']}]({BASE}/{pr['path']}.md)" for pr in PRACTICE]
    L += [f"- [{qb['h1']}]({BASE}/{qb['path']}.md): 10 exam-level questions and a night-before list" for qb in QBANK]
    L += [f"- [Book: {BOOK['h1']}]({BASE}/{BOOK['path']}.md): how to buy insurance in Singapore in the right order, by {BOOK['author']}; free one-page checklist"]
    L += [f"- [{SAMPLE_QUIZ['h1']}]({BASE}/{SAMPLE_QUIZ['path']}.md): 10 questions across M8, M9, M9A, HI, CM-EIP, RES5 and BCP"]
    L += ["", "## Find the right pack", "", f"- [Find my pack]({BASE}/find.md): which pack to buy for each exam, first attempt or retake"]
    if ARTICLES:
        L += ["", "## Free guides", ""] + [f"- [{a['h1']}]({BASE}/{a['path']}.md): {a['desc']}" for a in ARTICLES]
    L += ["", "## PSLE (primary school)", "", ABOUT_PSLE, ""]
    for p in PAGES:
        if not is_psle(p["path"]): continue
        prices = ", ".join(f"{n} {pr}" for n, pr, s, i in p["products"])
        if p.get("free"): prices += f"; {p['free'][0]} free (S$0+), {g(p['free'][1])}"
        L.append(f"- [{p['title']}]({BASE}/{p['path']}.md): {prices}")
    for path, title, blurb in EXTRA_PSLE + GEN_PSLE:
        L.append(f"- [{title}]({BASE}/{path}.md): {blurb}")
    L += ["", "## Store", "", f"- [Edge 4 Exams on Gumroad]({STORE}/): all packs, instant PDF download", "- Contact: info@edge4exams.com", ""]
    return "\n".join(L)

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f: f.write(text)

def exam_page(p):
    path = p["path"]; psle = is_psle(path)
    url = f"{BASE}/{path}/"
    faqs = page_faqs(p)
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["short"], "item": url}]}
    name, price, slug, img = p["products"][0]
    home_href = "/psle-math/" if psle else "/"
    crumb = '' if psle else f'<p class="crumbs"><a href="{home_href}">Edge 4 Exams</a> / {esc(p["short"])}</p>'
    phero = (f'<section class="phero"><div class="wrap"><div>{crumb}'
             f'<h1>{esc(p["h1"])}</h1><p class="lead">{esc(p["intro"])}</p>'
             f'<div class="buy"><span class="amount">{price}</span><a class="btn btn-gold" href="{g(slug)}">Get the {esc(LABELS[slug][1])} pack</a>'
             f'<small>{esc(name)} · instant PDF download on Gumroad</small></div></div>'
             f'<div>{book(slug, img, name + " cover", eager=True)}</div></div></section>')
    body = [head(p["title"] + " | Edge 4 Exams", p["desc"], url, [ORG, crumbs, faq_ld(faqs)] + product_ld(p),
                 md=f"/{path}.md", og=OG.get(path, "og-home.jpg"), psle=psle, hero=phero)]
    for pr in PRACTICE_BY_EXAM.get(path, []):
        body.append(f'<div class="free"><p><strong>Free: {len(pr["questions"])} {esc(pr["short"])} practice questions</strong><br>Original questions with worked answers. Try them before you buy.</p><a class="btn btn-outline" href="/{pr["path"]}/">Try the questions</a></div>')
        qb = QBANK_BY_PRACTICE.get(pr["path"])
        if qb:
            body.append(f'<div class="free"><p><strong>Exam tomorrow? 10 exam-level {esc(qb["short"])} questions</strong><br>Written as hard as the real paper, plus a one-minute list to read the night before.</p><a class="btn btn-outline" href="/{qb["path"]}/">Practise tonight</a></div>')
    if not psle:
        body.append(signup_block())
    if p.get("free"):
        fname, fslug, fblurb = p["free"]
        body.append(f'<div class="free"><p><strong>{esc(fname)}</strong><br>{esc(fblurb)}</p><a class="btn btn-outline" href="{g(fslug)}">Get the free sample</a></div>')
    if len(p["products"]) > 1:
        body += ['<h2>Choose your pack</h2><p class="sub">Buy the full set or a single part.</p>', cards(p["products"])]
    body.append(f'<div class="cols" id="inside"><div><h2>What\'s in the pack</h2><ul class="ticks">' + "".join(f"<li>{esc(x)}</li>" for x in p["inside"]) + "</ul></div>"
                f'<div><h2>{esc(p.get("topics_label", "Topics covered"))}</h2><ul class="ticks">' + "".join(f"<li>{esc(x)}</li>" for x in p["topics"]) + "</ul></div></div>")
    if psle:
        body.append('<h2>See how a method looks</h2><p class="sub">Every method comes with a bar model drawn to the exact numbers, like this one.</p>'
                    '<div class="bar-fig"><img src="/img/psle-bar-model.svg" alt="Bar model: Ali has 3 units, Ben has 1 unit plus 24 dollars, together 360 dollars. How much does Ben have?" width="520" height="250" loading="lazy"></div>'
                    + '<p><a href="/remainder-concept/">See a method crack a PSLE-level question →</a></p>')
    for key in ("maker", "how"):
        if p.get(key):
            body.append(f'<h2>{esc(p[key][0])}</h2><p class="lead">{esc(p[key][1])}</p>')
    if path in TEASER:
        src, alt, cap = TEASER[path]
        body.append(f'<h2>Look inside</h2><figure class="peek-one"><img src="{src}" alt="{esc(alt)}" width="720" height="720" loading="lazy" decoding="async"><figcaption>{esc(cap)}</figcaption></figure>')
    body.append(f"<h2>{esc(p.get('faq_label', p['short'] + ' questions people ask'))}</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs))
    if p["related"]:
        body.append('<h2>Other exams</h2><div class="exams" style="margin-top:16px">' + "".join(exam_card(r) for r in p["related"]) + "</div>")
    body.append(f'<p class="note" style="margin-top:36px">Plain-text version of this page: <a href="/{path}.md">{path}.md</a></p>')
    body.append(foot(psle))
    return "\n".join(body)

# Search on the home page: each licensing page with the codes people type. Compact = lower case, letters and digits only.
SEARCH_ALIASES = {
    "cmfas-m8": ["m8", "cmcis", "cmcisbundle", "collectiveinvestmentschemes", "unittrusts"],
    "cmfas-m8a": ["m8a"],
    "cmfas-m9": ["m9", "cmlip", "lifeinsurance", "ilp"],
    "cmfas-m9a": ["m9a", "structuredilp"],
    "cmfas-res5": ["res5", "rulesandregulations"],
    "cmfas-hi": ["hi", "healthinsurance"],
    "cmfas-res1b-cm-eip": ["res1b", "cmeip", "eip", "m6", "tradinglicence", "tradinglicense"],
    "sci-cgi": ["cgi", "bcp", "pgi", "comgi", "sci", "generalinsurance"],
    "cea-res-exam": ["cea", "res", "ceares", "realestate", "propertyagent"],
    "cams-exam": ["cams", "acams", "aml", "antimoneylaundering"],
    "psle-math": ["psle", "psleMath".lower(), "p6", "p6math"],
}
def _compact(x): return re.sub(r"[^a-z0-9]", "", x.lower())

def search_index():
    out = []
    for p in PAGES:
        al = set(SEARCH_ALIASES.get(p["path"], [])) | {_compact(p["short"])}
        out.append({"u": f"/{p['path']}/", "n": p["short"], "a": sorted(al)})
    return out

SEARCH_JS = """<script>
(function(){var f=document.getElementById('exam-search');if(!f)return;var ix=JSON.parse(document.getElementById('search-ix').textContent),
q=document.getElementById('q'),miss=document.getElementById('miss');
function c(x){return (x||'').toLowerCase().replace(/[^a-z0-9]/g,'')}
function find(v){var k=c(v),i,j;if(!k)return null;
for(i=0;i<ix.length;i++)for(j=0;j<ix[i].a.length;j++)if(ix[i].a[j]===k)return ix[i];
var t=(v||'').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
for(var n=0;n<t.length;n++)for(i=0;i<ix.length;i++)for(j=0;j<ix[i].a.length;j++)if(ix[i].a[j]===t[n])return ix[i];
if(k.length>=3)for(i=0;i<ix.length;i++)for(j=0;j<ix[i].a.length;j++)if(ix[i].a[j].indexOf(k)===0)return ix[i];
return null}
function go(v){var h=find(v);if(h){location.href=h.u;return}
miss.hidden=false;miss.textContent=v?'No pack for \\u201c'+v+'\\u201d yet. Here are all the exams we cover.':'Type an exam code, like M9 or BCP.';
if(v)document.getElementById('exams').scrollIntoView({behavior:'smooth'})}
f.addEventListener('submit',function(e){e.preventDefault();go(q.value)});
var p=new URLSearchParams(location.search).get('q');if(p){q.value=p;go(p)}})();
</script>"""

def home_page():
    home_desc = ("Short CMFAS, SCI, CEA and CAMS study packs: notes and original mock exams, written by a former financial adviser. "
                 "Instant PDF. Free practice questions.")
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Edge 4 Exams Singapore", "alternateName": "Edge4Exams", "url": BASE + "/",
               "potentialAction": {"@type": "SearchAction", "target": BASE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    options = "".join(f'<option value="{esc(p["short"])}"></option>' for p in PAGES)
    hero = ('<section class="hero"><div class="wrap">'
            '<p class="eyebrow">Study packs for Singapore licensing exams</p>'
            '<h1>CMFAS study notes and mock exams, made short</h1><p class="tag">Read less. Pass the paper on your first sitting.</p>'
            '<p class="lead">Short notes, trap lists and full-length original mock exams for CMFAS, SCI, CEA and CAMS, written by a former financial adviser with 9 years in the industry.</p>'
            '<form class="search" id="exam-search" role="search" action="/" method="get">'
            '<label class="sr" for="q">Search your exam</label>'
            '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
            f'<input id="q" name="q" type="search" list="exam-list" autocomplete="off" placeholder="Search your exam: M9, RES5, BCP…"><datalist id="exam-list">{options}</datalist>'
            '<button class="btn" type="submit">Search</button></form>'
            '<p class="miss" id="miss" role="status" hidden></p>'
            '<p class="popular">Popular: <a href="/sci-cgi/">CGI bundle</a> · <a href="/cmfas-m8/">CM-CIS (M8 + M8A)</a> · <a href="/sci-cgi/#inside">ComGI</a> · <a href="/cmfas-res5/">RES5</a></p>'
            '<p class="popular">Not sure which pack? <a href="/find/"><b>Find my pack in 2 taps →</b></a></p>'
            '</div></section>')
    body = [head("CMFAS Study Notes & Mock Exams Singapore | Edge 4 Exams", home_desc, BASE + "/", [ORG, site_ld], og="og-home.jpg", hero=hero)]
    body.append('<section class="feature"><div>'
                '<p class="eyebrow" style="color:var(--accent)">Featured · SCI general insurance</p>'
                '<h2>The CGI Complete Bundle</h2>'
                '<p>BCP, PGI and ComGI in one download: shortcut notes for each paper and a 50-question original mock for each, with answers and explanations.</p>'
                f'<div class="row"><a class="btn" href="{g("cgi")}">Get the bundle · S$59</a><a href="/sci-cgi/">See what\'s inside</a></div></div>'
                '<div class="stack">' + cover("bcp", cls="s1") + cover("pgi", cls="s2") + cover("comgi", "SCI BCP, PGI and ComGI packs", cls="s3") + '</div></section>')
    body.append('</main><section class="band"><div class="wrap"><h2>Most bought</h2><div class="picks">'
                '<a class="pick" href="/cmfas-m8/">' + cover("cmcis") + '<p class="m">CMFAS · M8 + M8A</p><p class="t">CM-CIS Bundle</p><p class="d">Both complete packs, 100 practice questions · <strong>S$49</strong></p></a>'
                '<a class="pick" href="/sci-cgi/">' + cover("comgi") + '<p class="m">SCI · ComGI</p><p class="t">Commercial General Insurance</p><p class="d">Notes and a 50-question mock · <strong>S$24</strong></p></a>'
                '<a class="pick" href="#exams">' + cover("all-exams") + '<p class="m">All exams</p><p class="t">Sitting a different paper?</p><p class="d">See all 14 papers we cover, from M8 to CAMS</p></a>'
                '</div></div></section><main>')
    body.append('<h2 id="exams">All licensing exams</h2><p class="sub">Pick your paper to see what\'s inside each pack.</p>')
    for gname, paths in PRO_GROUPS:
        body.append(f'<p class="group">{esc(gname)}</p><div class="exams">' + "".join(exam_card(x) for x in paths) + "</div>")
    body.append('<h2 id="free">Free practice questions</h2><p class="sub">Eight original questions per paper, each with the working. No sign-up.</p><ul class="ticks">'
                + "".join(f'<li><a href="/{pr["path"]}/">{esc(pr["short"])} practice questions</a></li>' for pr in PRACTICE)
                + '<li><a href="/cmfas-sample-quiz/">10-question CMFAS sample quiz, scored</a></li></ul>')
    body.append(signup_block())
    body.append('<p class="note" style="margin-top:14px">New to CMFAS? Read <a href="/guides/">the free guides</a>: which modules you need, exam formats and study plans.</p>')
    body.append(f'<p class="note" style="margin-top:18px">New life insurance adviser? The <a href="{g("newadviser")}">New Adviser Complete Set</a> covers RES5, M9, M9A and HI for S$79. Taking six papers for a bank role? The <a href="{g("bank-starter")}">Bank Starter Pack</a> covers RES5, M8, M8A, M9, M9A and HI for S$99.</p>')
    body.append('<h2 id="how">How it works</h2><ol class="steps">'
                '<li><b>Pick your paper</b><span>Each pack covers one exam, or get a bundle for several.</span></li>'
                '<li><b>Download instantly</b><span>Checkout on Gumroad and get the PDF straight away, on your phone, tablet or laptop.</span></li>'
                '<li><b>Study, then test yourself</b><span>Read the shortcut notes and trap list, then sit the full mock exam with every answer explained.</span></li></ol>')
    body.append('<div class="three">'
                '<div><b>Original questions</b><p>Written for these packs. Never leaked or copied exam content.</p></div>'
                '<div><b>Every answer explained</b><p>Every mock question comes with the answer and an explanation.</p></div>'
                '<div><b>Instant PDF</b><p>Checkout on Gumroad and start studying the same evening.</p></div></div>')
    body.append('<div class="aside"><p><b>Buying insurance for yourself?</b><br>Our book <i>Spread Before You Stack</i> shows the order to buy it in. Start with the free one-page checklist.</p>'
                '<a class="btn btn-outline" href="/spread-before-you-stack/">See the book</a></div>')
    body.append('<div class="aside"><p><b>Parent of a P6 child?</b><br>PSLE Math has its own section: 27 methods with bar models, a free sample and a free game.</p>'
                '<a class="btn btn-outline" href="/psle-math/">Go to PSLE Math</a></div>')
    body.append(f'<script type="application/json" id="search-ix">{json.dumps(search_index())}</script>' + SEARCH_JS)
    body.append(foot(False))
    return "\n".join(body)


# ---------------------------------------------------------------------------
# "See it on a PSLE-level question" pages (workshop idea #1). One entry per method.
# Each page: an original question written to PSLE Paper 2 standard, clue words marked,
# working revealed one step at a time with a bar model that builds as you go.
# Every step is in the HTML (bots and people see the same content); JavaScript only hides
# later steps until the reader taps "Next step". Add a method by adding a dict here.
def _remainder_svg():
    x0, w = 20, 16
    cells = "".join(f'<rect x="{x0 + i*w}" y="60" width="{w}" height="44" fill="none" stroke="#0f2a2a" stroke-width="1.2"/>' for i in range(20))
    T = 'font-family="system-ui,sans-serif"'
    C = T + ' text-anchor="middle"'
    def seg(start, n, fill, ink):
        cs = "".join(f'<rect x="{x0 + (start+i)*w}" y="60" width="{w}" height="44" fill="{fill}" stroke="#0f2a2a" stroke-width="1.2"/>' for i in range(n))
        cx = x0 + (start + n/2) * w
        return cs + f'<rect x="{cx-11}" y="70" width="22" height="24" rx="5" fill="{fill}"/><text x="{cx}" y="88" {C} font-size="18" font-weight="800" fill="{ink}">{n}</text>'
    def key(y, fill, text, stroke=""):
        st = f' stroke="{stroke}"' if stroke else ""
        return f'<rect x="20" y="{y-13}" width="16" height="16" rx="3" fill="{fill}"{st}/><text x="44" y="{y}" {T} font-size="15" fill="#0f2a2a">{text}</text>'
    return f'''<svg id="barfig" viewBox="0 0 360 290" width="360" height="290" role="img" aria-labelledby="bar-t bar-d" style="width:100%;height:auto;display:block">
<title id="bar-t">Bar model for the Remainder Concept question</title>
<desc id="bar-d">One bar of 20 equal units for all of Mrs Tan's money. Toaster 8 units, kettle 4 units, groceries 3 units worth $36, and 5 units left, which is a quarter of the 20 units. 1 unit is $12, so she had $240 at first.</desc>
<g data-step="2">{cells}
<path d="M20 112 v8 H340 v-8" fill="none" stroke="#0f2a2a" stroke-width="2"/>
<text x="180" y="140" {C} font-size="15" fill="#0f2a2a">20 units = all her money at first</text></g>
<g data-step="3">{seg(0, 8, "#0f6e6e", "#fff")}
<path d="M148 50 v-8 H340 v8" fill="none" stroke="#0f6e6e" stroke-width="2"/>
<text x="244" y="32" {C} font-size="15" font-weight="700" fill="#0f6e6e">Remainder = 12 units</text>
{key(170, "#0f6e6e", "Toaster, 2/5 of all: 8 units")}</g>
<g data-step="4">{seg(8, 4, "#f5c542", "#1f1a05")}
{key(194, "#f5c542", "Kettle, 1/3 of 12 units: 4 units")}</g>
<g data-step="5">{seg(12, 3, "#f08a24", "#1f1a05")}{seg(15, 5, "#fbe7a6", "#1f1a05")}
{key(218, "#f08a24", "Groceries: 3 units = $36")}
{key(242, "#fbe7a6", "Left at the end, 1/4 of 20: 5 units", "#c99a1a")}</g>

<g data-step="6"><text x="180" y="278" {C} font-size="17" font-weight="800" fill="#0f6e6e">1 unit = $12, so 20 units = $240</text></g>
</svg>'''

METHOD_PAGES = [dict(
    path="remainder-concept",
    method="Remainder Concept",
    title="Remainder Concept on a PSLE-level question (P6 Math, with bar model)",
    h1="Remainder Concept: see it crack a PSLE-level question",
    desc=("An original P6 Math question written to PSLE Paper 2 standard, solved step by step with the Remainder Concept "
          "and a bar model in units. Try it with your child first, then reveal one step at a time."),
    blurb="original Paper 2 standard question solved step by step with the Remainder Concept and a 20-unit bar model",
    intro=("In our video, Mei spent half her money and then half of the rest. That one was simple on purpose. "
           "Here is the same method on a harder question, the kind your child meets in Paper 2."),
    question=('Mrs Tan had some money. She spent <mark>2/5 of it</mark> on a toaster and <mark>1/3 of the remainder</mark> on a kettle. '
              'She then spent $36 on groceries and had <mark>1/4 of her money left</mark>. How much money did she have at first?'),
    spot="Spot it when a fraction is taken “of the remainder”, “of the rest” or “of what was left”, not of the whole amount.",
    steps=[
        ("Spot the clue words.", "“1/3 of the remainder” tells you this is a Remainder Concept question: the kettle is a fraction of what was left after the toaster, not of all her money. “1/4 of her money left” compares the end amount with the amount at first."),
        ("Choose the number of units.", "Her money is cut into fifths (2/5) and the end amount is a quarter (1/4) of it, so use a number that both 5 and 4 go into: 20 units for all her money at first. Quick check: after the toaster, 12 units are left, and 12 splits into thirds."),
        ("Toaster.", "2/5 of 20 units = 8 units. The remainder is 20 − 8 = 12 units."),
        ("Kettle.", "1/3 of the remainder = 1/3 of 12 units = 4 units. Now 12 − 4 = 8 units are left."),
        ("Groceries.", "At the end she had 1/4 of 20 units = 5 units. So the groceries took 8 − 5 = 3 units, and those 3 units are the $36."),
        ("Find 1 unit, then the whole.", "3 units = $36, so 1 unit = $36 ÷ 3 = $12. At first she had 20 × $12 = $240."),
    ],
    answer="$240",
    check="$240 → toaster $96 → $144 left → kettle $48 → $96 left → groceries $36 → $60 left. $60 is 1/4 of $240. ✓",
    mistake=("The usual slip is taking 1/3 of all her money for the kettle instead of 1/3 of the remainder. "
             "That slip leads to an answer of $2,160, and the working forwards check fails. If the check fails, ask “1/3 of what?”"),
)]

TRY_PAGE = ("try", "Try a PSLE Math method: free questions, game and sample",
            "free PSLE Math things to try: step-by-step PSLE-level questions, the Math Island game and a free 3-method sample")
GEN_PSLE = [(m["path"], m["title"], m["blurb"]) for m in METHOD_PAGES] + [TRY_PAGE]

ORIGINAL_NOTE = "An original question written to PSLE Paper 2 standard. Not a real PSLE question."
METHOD_FAQ = [("Is this a real PSLE question?", "No. It is an original question written to PSLE Paper 2 standard. We never use real or copied PSLE papers."),
              ("Where are the other methods?", "This is 1 of the 27 methods in the P6 PSLE Math Heuristics Pack (S$29). The free sample has 3 of them.")]

WALK_JS = """<script>
(function(){var w=document.getElementById('walk');if(!w)return;
var st=[].slice.call(w.querySelectorAll('li')),fig=[].slice.call(document.querySelectorAll('#barfig [data-step]')),
nx=document.getElementById('next'),al=document.getElementById('all'),bx=document.getElementById('barbox'),n=1;
function show(){st.forEach(function(s,i){s.hidden=i>=n});
fig.forEach(function(g){g.style.visibility=(+g.getAttribute('data-step')<=n)?'visible':'hidden'});
if(bx)bx.hidden=n<2;nx.textContent=n<st.length?'Next step ('+(n+1)+' of '+st.length+')':'Start again';al.hidden=n>=st.length}
document.getElementById('ctrl').hidden=false;show();
nx.onclick=function(){n=n<st.length?n+1:1;show()};al.onclick=function(){n=st.length;show()}})();
</script>"""

def psle_crumbs(name, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "PSLE Math", "item": BASE + "/psle-math/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}

def method_page(m):
    url = f"{BASE}/{m['path']}/"
    hero = (f'<section class="phero"><div class="wrap"><div><h1>{esc(m["h1"])}</h1><p class="lead">{esc(m["intro"])}</p></div></div></section>')
    body = [head(m["title"] + " | Edge 4 Exams", m["desc"], url, [ORG, psle_crumbs(m["method"], url), faq_ld(METHOD_FAQ)],
                 md=f"/{m['path']}.md", og="og-psle.jpg", psle=True, hero=hero)]
    body.append(f'<div class="qcard"><span class="tag">The question</span>{m["question"]}</div>'
                f'<p class="note">{esc(ORIGINAL_NOTE)} The highlighted words are the clues.</p>')
    body.append('<p class="tryfirst"><strong>Try it first.</strong> Give your child a few minutes with paper and a pencil, then go through the working together, one step at a time.</p>')
    body.append(f'<h2>The working</h2><p class="sub">{esc(m["spot"])}</p>')
    body.append(f'<div class="bar-live" id="barbox">{_remainder_svg() if m["path"] == "remainder-concept" else ""}</div>')
    lis = "".join(f'<li><b>{esc(t)}</b>{esc(x)}</li>' for t, x in m["steps"])
    lis += f'<li class="ans"><b>Answer: {esc(m["answer"])}</b>Check by working forwards: {esc(m["check"])}</li>'
    body.append(f'<ol class="walk" id="walk" aria-live="polite">{lis}</ol>'
                '<div class="ctrl" id="ctrl" hidden><button class="btn" id="next" type="button">Next step</button>'
                '<button class="btn btn-outline" id="all" type="button">Show all steps</button></div>')
    body.append(f'<h2>The common mistake</h2><p>{esc(m["mistake"])}</p>')
    body.append(f'<div class="free"><p><strong>That\'s 1 of 27 methods. Get 3 free.</strong><br>The free sample has 3 methods, each with a worked example, a bar model and a practice question. Free 4-page PDF.</p>'
                f'<a class="btn btn-gold" href="{g("free-psle-math-sample")}">Get 3 methods free</a></div>')
    body.append(f'<p>Want all 27? The <a href="/psle-math/">P6 PSLE Math Heuristics Pack</a> (S$29) teaches the {esc(m["method"])} and 26 more methods, '
                f'each with a worked example, a bar model drawn to the exact numbers and a practice question. '
                f'<a href="{g("p6-math-heuristics")}">Get the pack on Gumroad</a>.</p>')
    body.append('<p>For daily practice, <a href="/math-island/">Math Island</a> is our free 15-minute bar-model game.</p>')
    body.append("<h2>Questions parents ask</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in METHOD_FAQ))
    body.append(f'<p class="note" style="margin-top:36px">More PSLE-level questions: <a href="/try/">edge4exams.com/try</a> · Plain-text version: <a href="/{m["path"]}.md">{m["path"]}.md</a></p>')
    body.append(WALK_JS)
    body.append(foot(True))
    return "\n".join(body)

def method_md(m):
    L = [f"# {m['h1']}", "", f"Web page: {BASE}/{m['path']}/", "", m["intro"], "", "## The question", "",
         re.sub(r"</?mark>", "**", m["question"]), "", ORIGINAL_NOTE + " The bold words are the clues.", "",
         "## The working", "", m["spot"], ""]
    L += [f"{i}. **{t}** {x}" for i, (t, x) in enumerate(m["steps"], 1)]
    L += ["", f"**Answer: {m['answer']}**", "", f"Check by working forwards: {m['check']}", "",
          "## The common mistake", "", m["mistake"], "", "## More", "",
          f"- Free sample, 3 of the 27 methods (free, S$0+): {g('free-psle-math-sample')}",
          f"- P6 PSLE Math Heuristics Pack, 27 methods (S$29): {g('p6-math-heuristics')}",
          f"- Math Island, free daily bar-model game: {BASE}/math-island/", f"- More PSLE-level questions: {BASE}/try/", "",
          "## Questions parents ask", ""]
    for q, a in METHOD_FAQ: L += [f"**{q}**", "", a, ""]
    L += ["## About", "", ABOUT_PSLE, ""]
    return "\n".join(L)

def try_items():
    items = [(f"/{m['path']}/", f"{m['method']}: a PSLE-level question", "Solved one step at a time, with a bar model that builds as you go.", i == len(METHOD_PAGES) - 1)
             for i, m in enumerate(METHOD_PAGES)][::-1]
    return items, [
        ("/math-island/", "Math Island: free daily game", "15 minutes a day of bar-model practice for P5 and P6. Plays in the browser, no sign-up."),
        (g("free-psle-math-sample"), "Free sample: 3 methods", "3 of our 27 methods, each with a worked example, bar model and practice question. Free 4-page PDF."),
        ("/psle-math/", "The full pack: 27 methods, S$29", "Every method with a worked example, a bar model drawn to the exact numbers and a practice question.")]

def try_page():
    url = f"{BASE}/try/"
    qs, more = try_items()
    hero = ('<section class="phero"><div class="wrap"><div><h1>Try a PSLE Math method</h1>'
            '<p class="lead">Free things to try with your child. Our videos teach each method on a simple question; '
            'these pages show the same method on a harder, PSLE-level one.</p></div></div></section>')
    body = [head("Try a PSLE Math method: free questions, game and sample | Edge 4 Exams",
                 "Free PSLE Math practice from Edge 4 Exams: original PSLE-level questions solved step by step with bar models, the Math Island game and a free 3-method sample.",
                 url, [ORG, psle_crumbs("Try a method", url)], md="/try.md", og="og-psle.jpg", psle=True, hero=hero)]
    body.append('<h2>See it on a PSLE-level question</h2><ul class="tiles">' + "".join(
        f'<li><a href="{h}"><b>{esc(t)}{"<span class=\"new\">New</span>" if new else ""}</b>{esc(d)}</a></li>' for h, t, d, new in qs) + "</ul>"
        '<p class="note">Every question is original, written to PSLE Paper 2 standard. Not real PSLE questions. New methods are added as each video goes out.</p>')
    body.append('<h2>More free things to try</h2><ul class="tiles">' + "".join(
        f'<li><a href="{h}"><b>{esc(t)}</b>{esc(d)}</a></li>' for h, t, d in more) + "</ul>")
    body.append('<p class="note" style="margin-top:36px">Plain-text version: <a href="/try.md">try.md</a></p>')
    body.append(foot(True))
    return "\n".join(body)

def try_md():
    qs, more = try_items()
    full = lambda h: h if h.startswith("http") else BASE + h
    L = ["# Try a PSLE Math method", "", f"Web page: {BASE}/try/", "",
         "Free PSLE Math things to try with your child. Our videos teach each method on a simple question; these pages show the same method on a harder, PSLE-level one.", "",
         "## See it on a PSLE-level question", ""]
    L += [f"- [{t}]({full(h)}): {d}" for h, t, d, _ in qs]
    L += ["", "Every question is original, written to PSLE Paper 2 standard. Not real PSLE questions.", "", "## More free things to try", ""]
    L += [f"- [{t}]({full(h)}): {d}" for h, t, d in more]
    L += ["", "## About", "", ABOUT_PSLE, ""]
    return "\n".join(L)

# ---------------------------------------------------------------------------
# Free practice-question pages (CMFAS focus). Data lives in practice_data.py.
from practice_data import PRACTICE
PRACTICE_BY_EXAM = {}
for _pr in PRACTICE: PRACTICE_BY_EXAM.setdefault(_pr["exam_path"], []).append(_pr)
LETTERS = "ABCD"

def practice_ld(pr, url):
    qs = []
    for stem, opts, ok, expl in pr["questions"]:
        qs.append({"@type": "Question", "eduQuestionType": "Multiple choice", "text": stem,
                   "suggestedAnswer": [{"@type": "Answer", "text": o, "position": i} for i, o in enumerate(opts) if i != ok],
                   "acceptedAnswer": {"@type": "Answer", "text": opts[ok], "position": ok, "answerExplanation": {"@type": "Comment", "text": expl}}})
    return {"@context": "https://schema.org", "@type": "Quiz", "name": pr["h1"], "about": pr["short"], "url": url,
            "educationalLevel": "Professional licensing exam", "isAccessibleForFree": True,
            "provider": {"@type": "Organization", "name": "Edge 4 Exams Singapore", "url": BASE + "/"}, "hasPart": qs}

def practice_faqs(pr):
    f = dict(pr["facts"])
    return [("Are these real " + pr["short"] + " exam questions?", "No. Every question here is original, written for this page in the style of the exam. We never use real or leaked exam questions."),
            ("What is the " + pr["short"] + " exam format?", f"{f.get('Questions', '')} questions, {f.get('Time', '').lower()}, pass mark {f.get('Pass mark', '')}. {pr['facts_note']}"),
            (pr.get("cta_q", "Where can I get a full " + pr["short"] + " mock exam?"), "The " + pr["short"] + " pack on this site includes " + pr.get("pack_line", "shortcut notes, a trap list and a full-length original mock, every answer explained") + ".")]

def practice_page(pr):
    url = f"{BASE}/{pr['path']}/"; ex = BY[pr["exam_path"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": ex["short"], "item": f"{BASE}/{ex['path']}/"},
        {"@type": "ListItem", "position": 3, "name": "Practice questions", "item": url}]}
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in pr["facts"])
    hero = (f'<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / <a href="/{ex["path"]}/">{esc(ex["short"])}</a> / Practice questions</p>'
            f'<h1>{esc(pr["h1"])}</h1><p class="lead">{esc(pr["intro"])}</p>'
            f'<p><a class="btn" href="#q1">Start the questions</a> <a class="btn btn-outline" href="/{ex["path"]}/">See the full {esc(pr["short"])} pack</a></p></div>'
            f'<div><dl class="facts">{facts}</dl><p class="note">{esc(pr["facts_note"])}</p></div></div></section>')
    faqs = practice_faqs(pr)
    body = [head(pr["title"] + " | Edge 4 Exams", pr["desc"], url, [ORG, crumbs, practice_ld(pr, url), faq_ld(faqs)], md=f"/{pr['path']}.md",
                 og=OG.get(pr["exam_path"], "og-home.jpg"), hero=hero)]
    body.append(f'<h2>{len(pr["questions"])} practice questions</h2><p class="sub">Original questions. Pick an answer, then open it to check your working.</p><ol class="quiz">')
    for n, (stem, opts, ok, expl) in enumerate(pr["questions"], 1):
        li = "".join(f"<li><b>{LETTERS[i]}</b> {esc(o)}</li>" for i, o in enumerate(opts))
        body.append(f'<li id="q{n}"><p class="stem">{esc(stem)}</p><ul class="opts">{li}</ul>'
                    f'<details><summary>Show answer</summary><p><strong>Answer: {LETTERS[ok]}. {esc(opts[ok])}</strong></p><p>{esc(expl)}</p></details></li>')
    body.append("</ol>")
    prods = [x for x in ex["products"] if x[2] in pr["products"]]
    body.append(f'<h2>{esc(pr.get("cta_h", "Want the full " + pr["short"] + " mock?"))}</h2><p class="sub">These {len(pr["questions"])} are a taster. The pack has {esc(pr.get("pack_line", "the full-length original mock, shortcut notes and a trap list, every answer explained"))}.</p>' + cards(prods))
    body.append(night_before_html(pr, pr["questions"]))
    body.append(f'<h2>A simple {esc(pr["short"])} study plan</h2><ol class="steps">' + "".join(f"<li><span>{esc(s)}</span></li>" for s in pr["plan"]) + "</ol>")
    body.append(f"<h2>{esc(pr['short'])} practice: questions people ask</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs))
    if pr["sources"]:
        body.append('<h2>Sources for the rules in these questions</h2><ul class="ticks">' + "".join(f'<li><a href="{u}" rel="nofollow">{esc(t)}</a></li>' for t, u in pr["sources"]) + "</ul>")
    body.append(f'<p class="note" style="margin-top:36px">Independent study aid, not affiliated with SCI, IBF or MAS. Plain-text version: <a href="/{pr["path"]}.md">{pr["path"]}.md</a></p>')
    body.append(foot(False))
    return "\n".join(body)

def practice_md(pr):
    ex = BY[pr["exam_path"]]
    L = [f"# {pr['h1']}", "", f"Web page: {BASE}/{pr['path']}/", "", pr["intro"], "", "## Exam at a glance", ""]
    L += [f"- {k}: {v}" for k, v in pr["facts"]] + ["", pr["facts_note"], "", "## Practice questions", ""]
    for n, (stem, opts, ok, expl) in enumerate(pr["questions"], 1):
        L += [f"{n}. {stem}", ""] + [f"   - {LETTERS[i]}. {o}" for i, o in enumerate(opts)] + ["", f"   Answer: {LETTERS[ok]}. {opts[ok]}. {expl}", ""]
    L += night_before_md(pr, pr["questions"])
    qb = QBANK_BY_PRACTICE.get(pr["path"])
    if qb: L += [f"More exam-level questions: {BASE}/{qb['path']}/", ""]
    L += ["## Full pack", ""] + [f"- {n} ({pr_}): {g(s)}" for n, pr_, s, i in ex["products"] if s in pr["products"]]
    L += ["", "## Study plan", ""] + [f"- {s}" for s in pr["plan"]] + (["", "## Sources", ""] + [f"- {t}: {u}" for t, u in pr["sources"]] if pr["sources"] else [])
    L += ["", "Every question is original. Independent study aid, not affiliated with SCI, IBF or MAS.", "", "## About", "", ABOUT_PRO, ""]
    return "\n".join(L)

# ---------------------------------------------------------------------------
# The owner's Kindle book, written under the pen name Jesse Lin. Never put the owner's real name here.
BOOK = dict(
    path="spread-before-you-stack",
    title="Spread Before You Stack: How to Buy Insurance in the Right Order (Kindle Book, Singapore)",
    h1="Spread Before You Stack",
    subtitle="How to Buy Insurance in the Right Order, and Retire on What It Builds",
    author="Jesse Lin",
    amazon="https://www.amazon.com/dp/B0HTYCLNCL",
    asin="B0HTYCLNCL",
    price="US$5.99 on Kindle",
    checklist="spread-checklist",
    desc=("A plain-English book on buying insurance in Singapore in the right order: protect yourself, then the people who depend on you, "
          "then retire on what you built. By Jesse Lin, a former insurance planner. Free one-page checklist."),
    intro=("A plain guide for anyone in Singapore buying insurance for the first time, or trying to fix a plan they were sold. "
           "Most people buy insurance the way they were sold it: one big policy, whatever the agent pushed first, and a vague hope that it covers the right things. "
           "This book shows a better way: get every kind of cover in place, even at a modest level, before you raise any one of them. Then follow three stages, in order."),
    stages=[("Stage 1: protect yourself", "Critical illness (including early-stage cover), a hospital plan on top of MediShield Life, personal accident and income protection. Why critical illness comes first: its price rises fastest with age."),
            ("Stage 2: protect the people who depend on you", "Cover half of each liability (the home loan, the car, each child), because your spouse carries the other half."),
            ("Stage 3: retire on what you built", "As each debt is paid off, the cover you bought for it becomes part of your retirement.")],
    inside=["A table of eleven bad days, from a cancer diagnosis to a dog bite, showing which policy pays for each one",
            "Real premium tables you can check yourself on compareFIRST",
            "An honest look at “buy term and invest the rest”, with the numbers that make it win on paper and the two questions that decide whether it will work for you",
            "True stories from nine years across the table from clients, including the claims that went right and the advice the author wishes they had given",
            "Why the sage stayed away from investment-linked policies (ILPs), and how CareShield Life and disability income cover protect against different things",
            "Ten questions to ask any agent before you sign",
            "For anyone thinking of becoming an agent: what nobody tells you in your first year"],
    faq=[("Who is this book for?", "Anyone in Singapore buying insurance for themselves or their family, from a first policy to a review after marriage, a child or a new home. It includes notes for readers outside Singapore."),
         ("Is this book only for Singapore?", "It is written for Singapore, with MediShield Life, CPF and local premium tables you can check on compareFIRST. The three stage order works anywhere, and there are notes for readers elsewhere."),
         ("Who is it not for?", "Proven, automatic investors who may do better buying term and investing the rest; people who already have more than enough money; and anyone who wants someone else to pick a policy for them."),
         ("What does it cover?", "Critical illness, hospital plans and MediShield Life, personal accident, income protection and CareShield Life, term and whole life cover for a home loan and children, buy term and invest the rest, and turning paid-off cover into retirement money."),
         ("Does the book recommend an insurer or a product?", "No. It is general education, not financial advice, and it does not recommend any insurer or product."),
         ("Is there a free sample?", "Yes. The one-page checklist of what to buy first is free, and Amazon lets you read the opening of the book before you buy."),
         ("Is it the same as the CMFAS study packs?", "No. The book is for people buying insurance. The Edge 4 Exams packs are for people sitting the licensing exams to sell it. If you are studying for M9 or HI, the book is a useful look at the client's side of the table.")],
)

def book_cover_html():
    return ('<img class="bookart" src="/img/spread-before-you-stack.webp" width="600" height="960" '
            'alt="Cover of Spread Before You Stack by Jesse Lin: a stuntman falls past a tall, wobbly stack of mattresses towards a wide, even spread of them">')

def book_ld():
    url = f"{BASE}/{BOOK['path']}/"
    return {"@context": "https://schema.org", "@type": "Book", "name": f"{BOOK['h1']}: {BOOK['subtitle']}", "url": url,
            "author": {"@type": "Person", "name": BOOK["author"]}, "inLanguage": "en", "bookFormat": "https://schema.org/EBook",
            "description": BOOK["desc"], "sameAs": BOOK["amazon"], "image": BASE + "/img/spread-before-you-stack.webp",
            "workExample": {"@type": "Book", "bookFormat": "https://schema.org/EBook", "url": BOOK["amazon"], "identifier": BOOK["asin"]}}

def book_page():
    b = BOOK; url = f"{BASE}/{b['path']}/"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": b["h1"], "item": url}]}
    hero = (f'<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / Book</p>'
            f'<h1>{esc(b["h1"])}</h1><p class="lead"><strong>{esc(b["subtitle"])}</strong></p><p class="lead">{esc(b["intro"])}</p>'
            f'<p><a class="btn" href="{b["amazon"]}">Get it on Amazon Kindle</a> <a class="btn btn-outline" href="{g(b["checklist"])}">Free one-page checklist</a></p>'
            f'<small>By {esc(b["author"])} · {esc(b["price"])}</small></div>'
            f'<div>{book_cover_html()}</div></div></section>')
    body = [head(b["title"] + " | Edge 4 Exams", b["desc"], url, [ORG, crumbs, book_ld(), faq_ld(b["faq"])], md=f"/{b['path']}.md", og="og-book.jpg", hero=hero)]
    body.append('<h2>The three stages, in order</h2><div class="three">' + "".join(f"<div><b>{esc(h)}</b><p>{esc(t)}</p></div>" for h, t in b["stages"]) + "</div>")
    body.append('<h2>Inside the book</h2><ul class="ticks">' + "".join(f"<li>{esc(x)}</li>" for x in b["inside"]) + "</ul>")
    body.append('<p>Written for readers in Singapore, with notes for readers everywhere else. This is general education, not financial advice, and it does not recommend any insurer or product.</p>')
    body.append('<h2>Start with the free checklist</h2><p class="sub">One page: what you have, what is missing and what to buy next. Instant PDF on Gumroad.</p>'
                + cards([("Free Insurance Checklist: What to Buy First (Singapore)", "Free", b["checklist"], "")]))
    body.append(f'<h2>About the author</h2><p>{esc(b["author"])} is a former insurance planner in Singapore and the author of <i>Spread Before You Stack</i>. Jesse spent nine years as an insurance planner, sitting across the table from clients through their policies and their claims. '
                'Jesse also writes the Edge 4 Exams study packs for the Singapore licensing exams.</p>')
    body.append('<div class="aside"><p><b>Studying for M9 or HI instead?</b><br>The book shows the client\'s side of the table. For the exam itself, start with the free practice questions.</p>'
                '<a class="btn btn-outline" href="/cmfas-m9-practice-questions/">Free M9 questions</a></div>')
    body.append("<h2>Questions people ask</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in b["faq"]))
    body.append(f'<p class="note" style="margin-top:36px">General education, not financial advice. Plain-text version: <a href="/{b["path"]}.md">{b["path"]}.md</a></p>')
    body.append(foot(False))
    return "\n".join(body)

def book_md():
    b = BOOK
    L = [f"# {b['h1']}: {b['subtitle']}", "", f"Web page: {BASE}/{b['path']}/", f"By {b['author']}. {b['price']}: {b['amazon']}", "", b["intro"], "", "## The three stages, in order", ""]
    L += [f"- **{h}.** {t}" for h, t in b["stages"]] + ["", "## Inside the book", ""] + [f"- {x}" for x in b["inside"]]
    L += ["", "Written for readers in Singapore, with notes for readers everywhere else. General education, not financial advice; it does not recommend any insurer or product.", "",
          f"## Free checklist", "", f"One-page checklist of what insurance to buy first (free PDF): {g(b['checklist'])}", "",
          "## About the author", "", f"{b['author']} is a former insurance planner in Singapore and the author of Spread Before You Stack. Jesse spent nine years as an insurance planner. Jesse also writes the Edge 4 Exams study packs for the Singapore licensing exams.", "",
          "## Questions people ask", ""]
    for q, a in b["faq"]: L += [f"**{q}**", "", a, ""]
    return "\n".join(L)

# ---------------------------------------------------------------------------
# Night-before help. (1) "Question bank" pages (qbank_data.py) for the search people make the night before.
# (2) A "night before" block on every practice page, built from each question's "The takeaway:" line.
from qbank_data import QBANK
PRACTICE_BY_PATH = {pr["path"]: pr for pr in PRACTICE}
QBANK_BY_PRACTICE = {qb["practice"]: qb for qb in QBANK}

def takeaways(questions):
    out = []
    for q in questions:
        t = q[3].split("The takeaway:", 1)
        if len(t) == 2:
            t = t[1].strip(); i = next((k for k, c in enumerate(t) if c.isalpha()), 0); out.append(t[:i] + t[i].upper() + t[i + 1:])
    return out

def night_before_html(pr, qs, link_more=True):
    ex = BY[pr["exam_path"]]
    qb = QBANK_BY_PRACTICE.get(pr["path"])
    more = ""
    if link_more and qb:
        more = f'<p>Want more? <a href="/{qb["path"]}/">10 more {esc(pr["short"])} questions at exam level</a>.</p>'
    prods = [x for x in ex["products"] if x[2] in pr["products"]]
    return (f'<div class="nightbefore"><h2>The night before your {esc(pr["short"])} paper</h2>'
            f'<p class="sub">Everything on this page in one minute. Read it once tonight and once on the way in.</p>'
            '<ol>' + "".join(f"<li>{esc(t)}</li>" for t in takeaways(qs)) + '</ol>' + more +
            f'<p><strong>Want a full-length {esc(pr["short"])} mock tonight?</strong> Every pack is an instant PDF download from Gumroad, so you can start in a few minutes.</p>'
            + cards(prods) + '</div>')

def night_before_md(pr, qs):
    L = ["## The night before", ""] + [f"{i}. {t}" for i, t in enumerate(takeaways(qs), 1)]
    return L + ["", "Every pack is an instant PDF download from Gumroad.", ""]

def qbank_faqs(qb, pr):
    s = qb["short"]
    return [(f"Is there a real {s} question bank?", "Not one you can legitimately get. The real papers aren't published, and anything sold as the actual questions is either recalled from memory, which is often wrong, or made up."),
            (f"Are these the real {s} exam questions?", "No. Every question here is original, written to the same standard and in the same style as the exam. We never use real or leaked exam questions."),
            (f"What should I do the night before my {s} paper?", "Do a set of exam-level questions under time pressure, read the explanation for every one you got wrong, then read the one-line takeaways once. Then sleep.")]

def qbank_page(qb):
    pr = PRACTICE_BY_PATH[qb["practice"]]; ex = BY[pr["exam_path"]]
    url = f"{BASE}/{qb['path']}/"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": ex["short"], "item": f"{BASE}/{ex['path']}/"},
        {"@type": "ListItem", "position": 3, "name": "Question bank", "item": url}]}
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in pr["facts"])
    lead = ("Short answer: no, not one you can legitimately get. The real papers aren't published, and anything sold as the actual questions is either recalled from memory, "
            "which is often wrong, or made up. What actually helps tonight is practising questions at the same level as the real paper. Here are 10.")
    hero = (f'<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / <a href="/{ex["path"]}/">{esc(ex["short"])}</a> / Question bank</p>'
            f'<h1>{esc(qb["h1"])}</h1><p class="lead">{esc(lead)}</p>'
            f'<p><a class="btn" href="#q1">Start the 10 questions</a> <a class="btn btn-outline" href="#tonight">Skip to the night-before list</a></p></div>'
            f'<div><dl class="facts">{facts}</dl><p class="note">{esc(pr["facts_note"])}</p></div></div></section>')
    faqs = qbank_faqs(qb, pr)
    ld_src = dict(pr, h1=qb["h1"], questions=qb["questions"])
    body = [head(qb["title"] + " | Edge 4 Exams", qb["desc"], url, [ORG, crumbs, practice_ld(ld_src, url), faq_ld(faqs)], md=f"/{qb['path']}.md",
                 og=OG.get(pr["exam_path"], "og-home.jpg"), hero=hero)]
    body.append(f'<h2>What the {esc(qb["short"])} paper really tests</h2><ul class="ticks">' + "".join(f"<li>{esc(t)}</li>" for t in qb["tests"]) + "</ul>")
    body.append('<h2>10 exam-level questions</h2><p class="sub">Original questions, written as hard as the real paper. Give yourself about a minute each, then open the answer.</p><ol class="quiz">')
    for n, (stem, opts, ok, expl) in enumerate(qb["questions"], 1):
        li = "".join(f"<li><b>{LETTERS[i]}</b> {esc(o)}</li>" for i, o in enumerate(opts))
        body.append(f'<li id="q{n}"><p class="stem">{esc(stem)}</p><ul class="opts">{li}</ul>'
                    f'<details><summary>Show answer</summary><p><strong>Answer: {LETTERS[ok]}. {esc(opts[ok])}</strong></p><p>{esc(expl)}</p></details></li>')
    body.append("</ol>")
    body.append(f'<div id="tonight">{night_before_html(pr, qb["questions"], link_more=False)}</div>')
    body.append(f'<p>More free questions: <a href="/{pr["path"]}/">8 {esc(pr["short"])} practice questions with answers</a>.</p>')
    body.append(f"<h2>{esc(qb['short'])} question bank: questions people ask</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs))
    if qb["sources"]:
        body.append('<h2>Sources for the rules in these questions</h2><ul class="ticks">' + "".join(f'<li><a href="{u}" rel="nofollow">{esc(t)}</a></li>' for t, u in qb["sources"]) + "</ul>")
    body.append(f'<p class="note" style="margin-top:36px">Every question is original, not a real exam question. Independent study aid, not affiliated with SCI, IBF or MAS. Plain-text version: <a href="/{qb["path"]}.md">{qb["path"]}.md</a></p>')
    body.append(foot(False))
    return "\n".join(body)

def qbank_md(qb):
    pr = PRACTICE_BY_PATH[qb["practice"]]; ex = BY[pr["exam_path"]]
    L = [f"# {qb['h1']}", "", f"Web page: {BASE}/{qb['path']}/", "",
         "Short answer: no, not one you can legitimately get. The real papers aren't published, and anything sold as the actual questions is either recalled from memory, "
         "which is often wrong, or made up. What actually helps tonight is practising questions at the same level as the real paper. Here are 10.", "",
         "## Exam at a glance", ""] + [f"- {k}: {v}" for k, v in pr["facts"]] + ["", pr["facts_note"], "", f"## What the {qb['short']} paper really tests", ""]
    L += [f"- {t}" for t in qb["tests"]] + ["", "## 10 exam-level questions", ""]
    for n, (stem, opts, ok, expl) in enumerate(qb["questions"], 1):
        L += [f"{n}. {stem}", ""] + [f"   - {LETTERS[i]}. {o}" for i, o in enumerate(opts)] + ["", f"   Answer: {LETTERS[ok]}. {opts[ok]}. {expl}", ""]
    L += night_before_md(pr, qb["questions"])
    L += ["## Full pack", ""] + [f"- {n} ({p_}): {g(s)}" for n, p_, s, i in ex["products"] if s in pr["products"]]
    L += ["", f"More free questions: {BASE}/{pr['path']}/", "", "## Questions people ask", ""]
    for q, a in qbank_faqs(qb, pr): L += [f"**{q}**", "", a, ""]
    if qb["sources"]: L += ["## Sources", ""] + [f"- {t}: {u}" for t, u in qb["sources"]] + [""]
    L += ["Every question is original. Independent study aid, not affiliated with SCI, IBF or MAS.", "", "## About", "", ABOUT_PRO, ""]
    return "\n".join(L)

# ---------------------------------------------------------------------------
# Overnight additions: free 10-question sample quiz, free-sample signup, free articles. Data in extras_data.py.
from extras_data import SAMPLE_QUIZ, FREE_CMFAS_SLUG
try:
    from articles_data import ARTICLES
except ImportError:
    ARTICLES = []

def signup_block():
    """Free CMFAS sample signup. Shown only once Sir has created the Gumroad S$0 product (FREE_CMFAS_SLUG)."""
    if not FREE_CMFAS_SLUG:
        return ('<div class="free"><p><strong>Free: 10-question CMFAS sample quiz</strong><br>Scored instantly, with the working for every answer. '
                'Find out which paper to start with.</p><a class="btn btn-outline" href="/cmfas-sample-quiz/">Take the free quiz</a></div>')
    return (f'<div class="free"><p><strong>Free CMFAS starter sample, by email</strong><br>Enter your email on Gumroad (S$0) and get the sample PDF straight away, '
            f'plus a note when new free questions go up. Unsubscribe any time.</p><a class="btn btn-outline" href="{g(FREE_CMFAS_SLUG)}">Email me the free sample</a></div>')

QUIZ_JS = """<script>
document.getElementById('check').addEventListener('click',function(){
 var qs=document.querySelectorAll('.quiz>li'),n=0,done=0;
 qs.forEach(function(li){var ok=li.dataset.ok,pick=li.querySelector('input:checked');
  li.querySelectorAll('.opts li').forEach(function(o,i){o.classList.remove('right','wrong');if(String(i)===ok)o.classList.add('right');});
  if(pick){done++;if(pick.value===ok)n++;else pick.closest('li').classList.add('wrong');}
  li.querySelector('details').open=true;});
 var r=document.getElementById('result');
 r.textContent='You scored '+n+' out of '+qs.length+(done<qs.length?' ('+(qs.length-done)+' left blank)':'')+'. The pass mark on most papers is 70%, so 7 of 10.';
});
</script>"""

def quiz_page(qz):
    url = f"{BASE}/{qz['path']}/"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Free sample quiz", "item": url}]}
    ld = {"@context": "https://schema.org", "@type": "Quiz", "name": qz["h1"], "url": url, "educationalLevel": "Professional licensing exam",
          "isAccessibleForFree": True, "provider": {"@type": "Organization", "name": "Edge 4 Exams Singapore", "url": BASE + "/"},
          "hasPart": [{"@type": "Question", "eduQuestionType": "Multiple choice", "text": stem,
                       "suggestedAnswer": [{"@type": "Answer", "text": o, "position": i} for i, o in enumerate(opts) if i != ok],
                       "acceptedAnswer": {"@type": "Answer", "text": opts[ok], "position": ok, "answerExplanation": {"@type": "Comment", "text": expl}}}
                      for tag, ep, stem, opts, ok, expl in qz["questions"]]}
    hero = (f'<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / Free sample quiz</p>'
            f'<h1>{esc(qz["h1"])}</h1><p class="lead">{esc(qz["intro"])}</p><p><a class="btn" href="#q1">Start the quiz</a></p></div>'
            f'<div><dl class="facts"><div><dt>Questions</dt><dd>10 multiple-choice</dd></div><div><dt>Time</dt><dd>About 10 minutes</dd></div>'
            f'<div><dt>Papers</dt><dd>M8, M9, M9A, HI, CM-EIP, RES5, BCP</dd></div><div><dt>Cost</dt><dd>Free, no sign-up</dd></div></dl></div></div></section>')
    body = [head(qz["title"] + " | Edge 4 Exams", qz["desc"], url, [ORG, crumbs, ld], md=f"/{qz['path']}.md", hero=hero)]
    body.append('<h2>10 questions</h2><p class="sub">Original questions. Pick one answer each, then press Check my score at the bottom.</p><ol class="quiz">')
    for n, (tag, ep, stem, opts, ok, expl) in enumerate(qz["questions"], 1):
        li = "".join(f'<li><label><input type="radio" name="q{n}" value="{i}"><b>{LETTERS[i]}</b> {esc(o)}</label></li>' for i, o in enumerate(opts))
        body.append(f'<li id="q{n}" data-ok="{ok}"><span class="tag">{esc(tag)}</span><p class="stem">{esc(stem)}</p><ul class="opts">{li}</ul>'
                    f'<details><summary>Show answer</summary><p><strong>Answer: {LETTERS[ok]}. {esc(opts[ok])}</strong></p><p>{esc(expl)}</p>'
                    f'<p><a href="/{ep}/">See the {esc(BY[ep]["short"])} pack →</a></p></details></li>')
    body.append('</ol><div class="score"><button class="btn" id="check" type="button">Check my score</button><span id="result" aria-live="polite"></span></div>')
    body.append('<h2>What your score means</h2><p class="lead">Each question is tagged with its paper. If you got a paper\'s question wrong, that is a good place to start. '
                'Each paper has its own free practice page with 8 more questions, and a full pack with shortcut notes and a full-length original mock.</p>')
    body.append('<div class="exams" style="margin-top:16px">' + "".join(exam_card(p) for p in ["cmfas-res5", "cmfas-m9", "cmfas-m9a", "cmfas-hi", "cmfas-m8", "sci-cgi"]) + "</div>")
    body.append('<h2>More free practice questions</h2><ul class="ticks">' + "".join(f'<li><a href="/{pr["path"]}/">{esc(pr["h1"])}</a></li>' for pr in PRACTICE) + "</ul>")
    if FREE_CMFAS_SLUG: body.append(signup_block())
    body.append('<h2>Source for the rule in question 9</h2><ul class="ticks">' + "".join(f'<li><a href="{u}" rel="nofollow">{esc(t)}</a></li>' for t, u in qz["sources"]) + "</ul>")
    body.append(f'<p class="note" style="margin-top:36px">Every question is original, not a real exam question. Independent study aid, not affiliated with SCI, IBF or MAS. Plain-text version: <a href="/{qz["path"]}.md">{qz["path"]}.md</a></p>')
    body.append(QUIZ_JS)
    body.append(foot(False))
    return "\n".join(body)

def quiz_md(qz):
    L = [f"# {qz['h1']}", "", f"Web page: {BASE}/{qz['path']}/", "", qz["intro"], "", "## Questions", ""]
    for n, (tag, ep, stem, opts, ok, expl) in enumerate(qz["questions"], 1):
        L += [f"{n}. [{tag}] {stem}", ""] + [f"   - {LETTERS[i]}. {o}" for i, o in enumerate(opts)] + ["", f"   Answer: {LETTERS[ok]}. {opts[ok]}. {expl} Pack: {BASE}/{ep}/", ""]
    L += ["## Sources", ""] + [f"- {t}: {u}" for t, u in qz["sources"]]
    L += ["", "Every question is original. Independent study aid, not affiliated with SCI, IBF or MAS.", "", "## About", "", ABOUT_PRO, ""]
    return "\n".join(L)

def _block_html(b):
    if isinstance(b, str): return f"<p>{esc(b)}</p>"
    kind, data = b
    if kind == "ul": return '<ul class="ticks">' + "".join(f"<li>{esc(x)}</li>" for x in data) + "</ul>"
    if kind == "ol": return '<ol>' + "".join(f"<li>{esc(x)}</li>" for x in data) + "</ol>"
    if kind == "table":
        hdr, rows = data
        return ("<table><thead><tr>" + "".join(f"<th>{esc(h)}</th>" for h in hdr) + "</tr></thead><tbody>" +
                "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")
    raise ValueError(kind)

def _block_md(b):
    if isinstance(b, str): return [b, ""]
    kind, data = b
    if kind == "ul": return [f"- {x}" for x in data] + [""]
    if kind == "ol": return [f"{i}. {x}" for i, x in enumerate(data, 1)] + [""]
    hdr, rows = data
    return ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)] + ["| " + " | ".join(r) + " |" for r in rows] + [""]

def article_page(a):
    url = f"{BASE}/{a['path']}/"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Edge 4 Exams", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]}
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "url": url,
           "datePublished": a["date"], "dateModified": a.get("updated", a["date"]), "inLanguage": "en-SG",
           "author": {"@type": "Organization", "name": "Edge 4 Exams Singapore", "url": BASE + "/"},
           "publisher": {"@type": "Organization", "name": "Edge 4 Exams Singapore", "logo": {"@type": "ImageObject", "url": BASE + "/img/logo-512.png"}}}
    ld = [ORG, crumbs, art] + ([faq_ld(a["faq"])] if a.get("faq") else [])
    hero = (f'<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / <a href="/guides/">Guides</a></p>'
            f'<h1>{esc(a["h1"])}</h1><p class="lead">{esc(a["intro"])}</p><p class="byline">Edge 4 Exams · updated {esc(a.get("updated", a["date"]))}</p></div></div></section>')
    body = [head(a["title"] + " | Edge 4 Exams", a["desc"], url, ld, md=f"/{a['path']}.md", hero=hero), '<article class="article">']
    for h2, blocks in a["sections"]:
        body.append(f"<h2>{esc(h2)}</h2>" + "".join(_block_html(b) for b in blocks))
    body.append("</article>")
    for ep in a["exams"]:
        for pr in PRACTICE_BY_EXAM.get(ep, []):
            body.append(f'<div class="free"><p><strong>Free: {len(pr["questions"])} {esc(pr["short"])} practice questions</strong><br>Original questions with worked answers.</p><a class="btn btn-outline" href="/{pr["path"]}/">Try the questions</a></div>')
    body.append(signup_block())
    prods = [x for ep in a["exams"] for x in BY[ep]["products"]][:4]
    body.append('<h2>The packs this guide refers to</h2><p class="sub">Shortcut notes, trap lists and full-length original mocks, every answer explained. Instant PDF on Gumroad.</p>' + cards(prods))
    if a.get("faq"):
        body.append("<h2>Questions people ask</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>" for q, x in a["faq"]))
    if a.get("sources"):
        body.append('<h2>Sources</h2><ul class="ticks">' + "".join(f'<li><a href="{u}" rel="nofollow">{esc(t)}</a></li>' for t, u in a["sources"]) + "</ul>")
    body.append(f'<p class="note" style="margin-top:36px">Exam rules and fees change. Always check the latest with SCI or IBF before you book. Independent study aid, not affiliated with SCI, IBF or MAS. Plain-text version: <a href="/{a["path"]}.md">{a["path"]}.md</a></p>')
    body.append(foot(False))
    return "\n".join(body)

def article_md(a):
    L = [f"# {a['h1']}", "", f"Web page: {BASE}/{a['path']}/", f"Updated: {a.get('updated', a['date'])}", "", a["intro"], ""]
    for h2, blocks in a["sections"]:
        L += [f"## {h2}", ""]
        for b in blocks: L += _block_md(b)
    L += ["## Packs", ""] + [f"- {n} ({p}): {g(s)}" for ep in a["exams"] for n, p, s, i in BY[ep]["products"]][:4]
    L += ["", "Free practice questions: " + ", ".join(f"{BASE}/{pr['path']}/" for ep in a["exams"] for pr in PRACTICE_BY_EXAM.get(ep, [])), ""]
    if a.get("faq"):
        L += ["## Questions people ask", ""]
        for q, x in a["faq"]: L += [f"**{q}**", "", x, ""]
    if a.get("sources"):
        L += ["## Sources", ""] + [f"- {t}: {u}" for t, u in a["sources"]] + [""]
    L += ["Independent study aid, not affiliated with SCI, IBF or MAS.", ""]
    return "\n".join(L)

def guides_page():
    url = BASE + "/guides/"
    hero = ('<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="/">Edge 4 Exams</a> / Guides</p><h1>Free CMFAS and SCI exam guides</h1>'
            '<p class="lead">Plain-English guides for Singapore licensing exams: which papers you need, how they are set, and how to study for them.</p></div></div></section>')
    body = [head("Free CMFAS and SCI Exam Guides | Edge 4 Exams", "Free guides to the CMFAS and SCI licensing exams in Singapore: which modules you need, exam formats and study plans.", url, [ORG], md="/guides.md", hero=hero)]
    body.append('<ul class="ticks" style="margin-top:24px">' + "".join(f'<li><a href="/{a["path"]}/"><strong>{esc(a["h1"])}</strong></a><br>{esc(a["desc"])}</li>' for a in ARTICLES) +
                '<li><a href="/cmfas-sample-quiz/"><strong>Free 10-question CMFAS sample quiz</strong></a><br>Scored instantly, with the working.</li></ul>')
    body.append(foot(False))
    return "\n".join(body)

def guides_md():
    L = ["# Free CMFAS and SCI exam guides", "", f"Web page: {BASE}/guides/", ""] + [f"- [{a['h1']}]({BASE}/{a['path']}.md): {a['desc']}" for a in ARTICLES]
    L += [f"- [Free 10-question CMFAS sample quiz]({BASE}/cmfas-sample-quiz.md)", ""]
    return "\n".join(L)

# ---------------------------------------------------------------------------
# "Find my pack": a guided chat (no AI). Tap answers, get the right pack and its Gumroad link.
# Only facts true of the live Gumroad listings. Every recommendation is also listed in plain HTML
# under the chat (same content for people and bots; JavaScript only runs the chat).
FIND_RESULTS = {
    "res5": ("CMFAS RES5 Exam Notes and Mock", "S$39", "cmfas-res5", "21 pages of notes, a trap list and a full 150-question mock (110 Part I + 40 Part II), every answer explained."),
    "res5-paper-2-rescue": ("RES5 Paper 2 Rescue Set", "S$25", "cmfas-res5", "For candidates who keep failing Part II: a method for the \"BEST action\" questions, notes on all 14 Paper 2 chapters, a Part I refresher and 50 practice questions."),
    "m8": ("CMFAS M8 Complete Pack", "S$34", "cmfas-m8", "Shortcut notes, a calculation decoder, a 20-item trap list and a 50-question mock."),
    "m8a": ("CMFAS M8A Complete Pack", "S$29", "cmfas-m8a", "Notes and a 50-question mock."),
    "cmcis": ("CM-CIS Bundle: M8 + M8A", "S$49", "cmfas-m8", "Both complete packs, 100 practice questions, for less than buying them separately."),
    "m9": ("CMFAS M9 Complete Pack", "S$34", "cmfas-m9", "Notes and a 100-question mock."),
    "m9a": ("CMFAS M9A Complete Pack", "S$24", "cmfas-m9a", "Notes and a 50-question mock."),
    "cmlip": ("CM-LIP Bundle: M9 + M9A", "S$45", "cmfas-m9", "Both complete packs, 150 practice questions."),
    "hibundle": ("HI Complete Bundle: Parts 1 and 2 + Trap List", "S$25", "cmfas-hi", "Both parts of the notes, 80 practice questions and the 25-item trap list."),
    "hitraps": ("HI Exam Trap List", "S$8", "cmfas-hi", "25 wrong answers that look right, with the truth beside each. Good for the last few days."),
    "trading": ("Trading Licence Bundle: RES1B + CM-EIP", "S$59", "cmfas-res1b-cm-eip", "RES1B and CM-EIP in one download, 150 practice questions."),
    "cgi": ("CGI Complete Bundle: BCP + PGI + ComGI", "S$59", "sci-cgi", "All three SCI general insurance papers: notes and a 50-question mock for each."),
    "bcp": ("SCI BCP Notes + 50-Question Mock", "S$24", "sci-cgi", "Notes and a 50-question mock."),
    "pgi": ("SCI PGI Notes + 50-Question Mock", "S$24", "sci-cgi", "Notes and a 50-question mock."),
    "comgi": ("SCI ComGI Notes + 50-Question Mock", "S$24", "sci-cgi", "Notes and a 50-question mock."),
    "res-cea": ("CEA RES Complete Bundle: Paper 1 + 2", "S$49", "cea-res-exam", "Both papers: notes and an 80-question mock for each."),
    "res-p1": ("CEA RES Paper 1 Notes + 80-Question Mock", "S$29", "cea-res-exam", "Notes and an 80-question mock for Paper 1."),
    "res-p2": ("CEA RES Paper 2 Notes + 80-Question Mock", "S$29", "cea-res-exam", "Notes and an 80-question mock for Paper 2."),
    "cams": ("CAMS Exam Notes + 100-Question Practice Exam", "S$59", "cams-exam", "Notes and a 100-question practice exam."),
    "bank-starter": ("Bank Starter Pack", "S$99", "", "RES5, M8, M8A, M9, M9A and HI in one download, 480 practice questions."),
    "newadviser": ("New Adviser Complete Set: RES5 + M9 + M9A + HI", "S$79", "cmfas-res5", "Every pack for the four papers most new life insurance advisers sit, for S$79 instead of S$122 bought separately."),
}
FIND_FLOW = {
    "start": ("Hi! Which exam are you preparing for?", [
        ("RES5", "res5-try"), ("M8 / M8A", "cis"), ("M9 / M9A", "lip"), ("HI", "hi"), ("RES1B / CM-EIP", "=trading"),
        ("SCI BCP / PGI / ComGI", "sci"), ("CEA RES", "cea"), ("CAMS", "=cams"), ("Several CMFAS papers", "multi"), ("My exam isn't here", "!ask")]),
    "res5-try": ("Is this your first attempt, or a retake?", [("First attempt", "=res5"), ("Retake", "res5-fail")]),
    "res5-fail": ("Which part didn't you pass?", [("Only Part II", "=res5-paper-2-rescue"), ("Part I, or both", "=res5")]),
    "cis": ("Which papers do you need?", [("M8 only", "=m8"), ("M8A only", "=m8a"), ("Both (CM-CIS)", "=cmcis")]),
    "lip": ("Which papers do you need?", [("M9 only", "=m9"), ("M9A only", "=m9a"), ("Both (CM-LIP)", "=cmlip")]),
    "hi": ("Full notes, or just the last-minute trap list?", [("Full notes", "=hibundle"), ("Just the trap list", "=hitraps")]),
    "sci": ("Which SCI papers are you taking?", [("BCP", "=bcp"), ("PGI", "=pgi"), ("ComGI", "=comgi"), ("All three", "=cgi")]),
    "cea": ("Which paper?", [("Paper 1", "=res-p1"), ("Paper 2", "=res-p2"), ("Both", "=res-cea")]),
    "multi": ("Which papers are you taking?", [("RES5 + M9 + M9A + HI (new life adviser)", "=newadviser"), ("All six: RES5, M8, M8A, M9, M9A, HI (bank role)", "=bank-starter"), ("Something else", "start")]),
}
FIND_TYPED = {"res5": "res5-try", "m5": "res5-try", "m8": "cis", "m8a": "cis", "cmcis": "cis", "m9": "lip", "m9a": "lip", "cmlip": "lip",
              "hi": "hi", "healthinsurance": "hi", "res1b": "=trading", "cmeip": "=trading", "eip": "=trading", "m6": "=trading",
              "bcp": "sci", "pgi": "sci", "comgi": "sci", "cgi": "sci", "sci": "sci", "cea": "cea", "res": "cea", "ceares": "cea",
              "cams": "=cams", "aml": "=cams", "bank": "multi", "bankstarter": "multi", "newadviser": "=newadviser", "lifeadviser": "=newadviser", "agent": "multi"}
FIND_CSS = """<style>
.chat{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;max-width:720px;box-shadow:var(--shadow);margin:18px 0 8px}
.msg{max-width:85%;padding:10px 14px;border-radius:14px;margin:8px 0;line-height:1.45}
.bot{background:var(--tint);border-top-left-radius:4px}
.me{background:var(--accent);color:#fff;margin-left:auto;border-top-right-radius:4px;width:fit-content}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}
.chips button{font:600 15px Inter,system-ui,sans-serif;border:1.5px solid var(--accent);color:var(--accent);background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer}
.chips button:hover{background:var(--accent);color:#fff}
.rec{border:1px solid var(--line);border-radius:12px;padding:14px;margin:10px 0;background:var(--bg)}
.rec h3{margin:0 0 4px;font-size:20px}.rec .price{font-weight:700;margin:0 0 6px}
.rec .row{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin-top:10px}
.restart{background:none;border:0;color:var(--muted);text-decoration:underline;cursor:pointer;font:14px Inter,system-ui,sans-serif;padding:0;margin-top:6px}
.ask{display:flex;gap:8px;margin-top:14px;border-top:1px solid var(--line);padding-top:12px}.ask input{flex:1;min-width:0;font:15px Inter,system-ui,sans-serif;padding:10px 12px;border:1.5px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}.ask input:focus{outline:2px solid var(--accent);border-color:var(--accent)}
.guide td,.guide th{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.guide{border-collapse:collapse;width:100%;max-width:900px;font-size:15px}
</style>"""

def _find_paths():
    """Every route through the flow: (list of answers, result key)."""
    out = []
    def walk(node, trail, seen):
        q, opts = FIND_FLOW[node]
        for label, nxt in opts:
            if nxt.startswith("!"): continue
            if nxt.startswith("="): out.append((trail + [label], nxt[1:]))
            elif nxt not in seen: walk(nxt, trail + [label], seen | {nxt})
    walk("start", [], {"start"})
    return out

def finder_page():
    data = {"typed": FIND_TYPED, "flow": FIND_FLOW, "res": {k: {"name": n, "price": p, "page": pg, "why": w, "buy": g(k)} for k, (n, p, pg, w) in FIND_RESULTS.items()}}
    rows = "".join(f'<tr><td>{esc(" → ".join(t))}</td><td><a href="{g(k)}">{esc(FIND_RESULTS[k][0])}</a> · {FIND_RESULTS[k][1]}</td></tr>' for t, k in _find_paths())
    desc = "Not sure which CMFAS, SCI, CEA or CAMS pack you need? Answer two quick questions and get the right study pack, with a direct Gumroad link."
    body = [head("Find my pack | Edge 4 Exams Singapore", desc, BASE + "/find/", [ORG], md="/find.md")]
    body.append(FIND_CSS + '<h1 style="margin-top:36px">Find my pack</h1><p class="lead">Tell us which exam you\'re taking, and whether it\'s a first attempt or a retake. We\'ll point you to the right pack.</p>'
                '<div class="chat"><div id="chat" aria-live="polite"><noscript><p>The quick guide below lists every answer.</p></noscript></div>'
                '<form class="ask" id="ask"><label class="sr" for="askq">Type your exam or question</label><input id="askq" autocomplete="off" placeholder="Don\'t see your exam? Type what you need…"><button class="btn" type="submit">Send</button></form></div>')
    body.append(f'<h2 id="guide">Quick guide</h2><p class="sub">Every answer the chat can give, in one table.</p><table class="guide"><tr><th>Your situation</th><th>Pack</th></tr>{rows}</table>')
    body.append('<p class="note" style="margin-top:18px">Don\'t see your exam, or still unsure? Type it in the box above, or email <a href="mailto:info@edge4exams.com">info@edge4exams.com</a> with your exam and we\'ll reply.</p>')
    body.append(f'<script type="application/json" id="find-data">{json.dumps(data, ensure_ascii=False)}</script>' + FIND_JS)
    body.append(foot(False, chat=False))
    return "\n".join(body)

def finder_md():
    L = ["# Find my pack", "", "Which Edge 4 Exams pack to buy for each exam. Every pack is an instant PDF download on Gumroad.", ""]
    for t, k in _find_paths():
        n, p, pg, w = FIND_RESULTS[k]
        L.append(f"- {' → '.join(t)}: [{n}]({g(k)}), {p}. {w}")
    L += ["", "Don't see your exam? Email info@edge4exams.com and tell us what you need.", "", f"Web page: {BASE}/find/"]
    return "\n".join(L)

FIND_CORE = """function E4F(D,box,form,inp){
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.textContent=h;return e}
function down(){box.scrollTop=box.scrollHeight}
function say(t,who){box.appendChild(el('div','msg '+(who||'bot'),t));down()}
function mail(t){var NL=String.fromCharCode(10),a=el('a','btn','Email us');a.href='mailto:info@edge4exams.com?subject='+encodeURIComponent('Exam pack request')+'&body='+encodeURIComponent((t?'Looking for: '+t+NL+NL:'')+'Exam / paper:'+NL+'Exam date:'+NL);var d=el('div','row');d.style.margin='6px 0 10px';d.appendChild(a);box.appendChild(d)}
function go(n){if(n==='!ask'){say("Tell us which exam you need in the box below, and tap Send. We'll pass it to our email so you can send it to us.");inp.focus();return}
  if(n.charAt(0)==='=')show(n.slice(1));else ask(n)}
function ask(node){
  var n=D.flow[node];say(n[0]);var c=el('div','chips');
  n[1].forEach(function(o){var b=el('button',null,o[0]);b.type='button';b.onclick=function(){c.remove();say(o[0],'me');go(o[1]);};c.appendChild(b)});
  box.appendChild(c);down();
}
function show(k){
  var r=D.res[k];say('This is the one for you:');
  var d=el('div','rec');d.appendChild(el('h3',null,r.name));d.appendChild(el('p','price',r.price));d.appendChild(el('p',null,r.why));
  var row=el('div','row'),a=el('a','btn','Get it on Gumroad · '+r.price);a.href=r.buy;row.appendChild(a);
  if(r.page){var s=el('a',null,'See what\\'s inside');s.href='/'+r.page+'/';row.appendChild(s)}
  d.appendChild(row);box.appendChild(d);
  box.querySelectorAll('.restart').forEach(function(x){x.remove()});var again=el('button','restart','Start over');again.type='button';again.onclick=function(){box.innerHTML='';ask('start')};box.appendChild(again);down();
}
box.innerHTML='';ask('start');
form.onsubmit=function(e){e.preventDefault();var i=inp,t=i.value.trim();if(!t)return;i.value='';
  box.querySelectorAll('.chips').forEach(function(c){c.remove()});say(t,'me');
  var k=t.toLowerCase().replace(/[^a-z0-9]/g,''),hit=D.typed[k];
  if(!hit){for(var w in D.typed){if(new RegExp('(^|[^a-z0-9])'+w+'([^a-z0-9]|$)').test(t.toLowerCase().replace(/[-\\s]+/g,function(m){return m.indexOf('-')>-1?'':' '}))){hit=D.typed[w];break}}}
  if(hit){go(hit)}else{say("We don't have a pack for that yet, but tell us! Tap the button to send this to us by email, and we'll reply.");mail(t)}
  box.scrollTop=box.scrollHeight;};
}
"""
FIND_JS = ("<script>" + FIND_CORE + "E4F(JSON.parse(document.getElementById('find-data').textContent),document.getElementById('chat'),document.getElementById('ask'),document.getElementById('askq'));</script>")

WIDGET_CSS = """<style>
.e4w-btn{position:fixed;right:18px;bottom:18px;z-index:50;display:flex;align-items:center;gap:8px;background:var(--ink);color:#fff;border:0;border-radius:999px;padding:13px 18px;font:700 15px Inter,system-ui,sans-serif;box-shadow:0 8px 24px rgba(19,35,63,.28);cursor:pointer}
.e4w-btn:hover{background:var(--accent)}
.e4w-btn svg{width:20px;height:20px}
.e4w-panel{position:fixed;right:18px;bottom:84px;z-index:51;width:370px;max-width:calc(100vw - 24px);height:min(560px,calc(100vh - 110px));background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 50px rgba(19,35,63,.25);display:flex;flex-direction:column;overflow:hidden}
.e4w-panel[hidden]{display:none}
.e4w-top{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;background:var(--ink);color:#fff;font-weight:700}
.e4w-top small{display:block;font-weight:400;opacity:.8;font-size:12px}
.e4w-x{background:none;border:0;color:#fff;font-size:26px;line-height:1;cursor:pointer;padding:0 4px}
.e4w-body{flex:1;overflow-y:auto;padding:12px 14px}
.e4w-panel .ask{margin:0;padding:10px 12px;border-top:1px solid var(--line)}
.e4w-panel .rec h3{font-size:17px}
@media (max-width:520px){.e4w-panel{right:12px;left:12px;width:auto;bottom:78px;height:calc(100vh - 100px)}.e4w-btn{right:12px;bottom:12px}}
</style>"""

def widget():
    """Floating chat bubble (bottom right) on licensing pages. Same flow as /find/; opens on tap."""
    data = {"typed": FIND_TYPED, "flow": FIND_FLOW, "res": {k: {"name": n, "price": p, "page": pg, "why": w, "buy": g(k)} for k, (n, p, pg, w) in FIND_RESULTS.items()}}
    return (FIND_CSS + WIDGET_CSS +
            '<button class="e4w-btn" id="e4w-open" type="button" aria-expanded="false" aria-controls="e4w"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>Find my pack</button>'
            '<div class="e4w-panel" id="e4w" role="dialog" aria-label="Find my pack" hidden><div class="e4w-top"><div>Find my pack<small>Tap an answer or type your exam</small></div><button class="e4w-x" id="e4w-x" type="button" aria-label="Close">×</button></div>'
            '<div class="e4w-body" id="e4w-chat" aria-live="polite"></div>'
            '<form class="ask" id="e4w-ask"><label class="sr" for="e4w-q">Type your exam or question</label><input id="e4w-q" autocomplete="off" placeholder="Don\'t see your exam? Type here…"><button class="btn" type="submit">Send</button></form></div>'
            f'<script type="application/json" id="e4w-data">{json.dumps(data, ensure_ascii=False)}</script>'
            "<script>" + FIND_CORE + """(function(){var b=document.getElementById('e4w-open'),p=document.getElementById('e4w'),started=false;
function open(v){p.hidden=!v;b.setAttribute('aria-expanded',v);if(v&&!started){started=true;E4F(JSON.parse(document.getElementById('e4w-data').textContent),document.getElementById('e4w-chat'),document.getElementById('e4w-ask'),document.getElementById('e4w-q'))}}
b.onclick=function(){open(p.hidden)};document.getElementById('e4w-x').onclick=function(){open(false)};
document.addEventListener('keydown',function(e){if(e.key==='Escape')open(false)});})();</script>""")


def extra_paths():
    return [SAMPLE_QUIZ["path"], "guides", "find"] + [a["path"] for a in ARTICLES] + [qb["path"] for qb in QBANK] + [BOOK["path"]]

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    if os.path.isdir(STATIC):
        shutil.copytree(STATIC, OUT)
    else:
        os.makedirs(OUT)
    write(OUT + "/style.css", CSS.strip())
    for p in PAGES:
        write(f"{OUT}/{p['path']}/index.html", exam_page(p))
        write(f"{OUT}/{p['path']}.md", md_page(p))
    write(OUT + "/index.html", home_page())
    for pr in PRACTICE:
        write(f"{OUT}/{pr['path']}/index.html", practice_page(pr))
        write(f"{OUT}/{pr['path']}.md", practice_md(pr))
    write(f"{OUT}/{BOOK['path']}/index.html", book_page())
    write(f"{OUT}/{BOOK['path']}.md", book_md())
    for qb in QBANK:
        write(f"{OUT}/{qb['path']}/index.html", qbank_page(qb))
        write(f"{OUT}/{qb['path']}.md", qbank_md(qb))
    for m in METHOD_PAGES:
        write(f"{OUT}/{m['path']}/index.html", method_page(m))
        write(f"{OUT}/{m['path']}.md", method_md(m))
    write(f"{OUT}/{SAMPLE_QUIZ['path']}/index.html", quiz_page(SAMPLE_QUIZ))
    write(f"{OUT}/{SAMPLE_QUIZ['path']}.md", quiz_md(SAMPLE_QUIZ))
    for a in ARTICLES:
        write(f"{OUT}/{a['path']}/index.html", article_page(a))
        write(f"{OUT}/{a['path']}.md", article_md(a))
    write(OUT + "/guides/index.html", guides_page())
    write(OUT + "/guides.md", guides_md())
    write(OUT + "/find/index.html", finder_page())
    write(OUT + "/find.md", finder_md())
    write(OUT + "/try/index.html", try_page())
    write(OUT + "/try.md", try_md())
    write(OUT + "/404.html", head("Page not found | Edge 4 Exams", "Page not found.", BASE + "/", []) + '<h1 style="margin-top:40px">Page not found</h1><p><a href="/">Back to Edge 4 Exams</a></p>' + foot(False))
    write(OUT + "/google9b9b5686a32dca00.html", "google-site-verification: google9b9b5686a32dca00.html")
    write(OUT + "/llms.txt", llms_txt())
    write(OUT + "/llms-full.txt", llms_txt() + "\n---\n\n" + "\n\n---\n\n".join([md_page(p) for p in PAGES] + [practice_md(pr) for pr in PRACTICE] + [qbank_md(qb) for qb in QBANK] + [book_md()] + [quiz_md(SAMPLE_QUIZ)] + [finder_md()] + [article_md(a) for a in ARTICLES] + [method_md(m) for m in METHOD_PAGES]))
    hdr = ["/*.md", "  Content-Type: text/markdown; charset=utf-8", "", "/llms*.txt", "  Content-Type: text/plain; charset=utf-8", "",
           "/img/*", "  Cache-Control: public, max-age=604800", ""]
    for p in PAGES:
        hdr += [f"/{p['path']}.md", f'  Link: <{BASE}/{p["path"]}/>; rel="canonical"', ""]
    for path in [pr["path"] for pr in PRACTICE] + extra_paths():
        hdr += [f"/{path}.md", f'  Link: <{BASE}/{path}/>; rel="canonical"', ""]
    for path, _, _ in EXTRA_PSLE + GEN_PSLE:
        hdr += [f"/{path}.md", f'  Link: <{BASE}/{path}/>; rel="canonical"', ""]
    write(OUT + "/_headers", "\n".join(hdr))
    write(OUT + "/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    urls = [BASE + "/"] + [f"{BASE}/{p['path']}/" for p in PAGES] + [f"{BASE}/{pr['path']}/" for pr in PRACTICE] + [f"{BASE}/{x}/" for x in extra_paths()] + [f"{BASE}/{path}/" for path, _, _ in EXTRA_PSLE + GEN_PSLE]
    write(OUT + "/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{u}</loc><lastmod>{lastmod_for(u)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    save_lastmods()

# Sitemap <lastmod>: a page's date only moves when its content changes (Google stops trusting
# lastmod if every page shows today's date). lastmod.json stores {url: [date, content hash]}.
import hashlib as _hl
_LM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")
try:
    _LM = json.load(open(_LM_FILE))
except Exception:
    _LM = {}

def lastmod_for(u):
    rel = u[len(BASE):].strip("/")
    f = os.path.join(OUT, rel, "index.html") if rel else os.path.join(OUT, "index.html")
    try:
        txt = open(f, encoding="utf-8").read().replace(TODAY, "")
    except FileNotFoundError:
        return TODAY
    h = _hl.sha1(txt.encode()).hexdigest()[:16]
    old = _LM.get(u)
    if old and old[1] == h:
        return old[0]
    _LM[u] = [TODAY, h]
    return TODAY

def save_lastmods():
    with open(_LM_FILE, "w") as fh:
        json.dump(_LM, fh, indent=0, sort_keys=True)

if __name__ == "__main__":
    build(); print("built", OUT)
