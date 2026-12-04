"""Free guides (articles). Written 30 Nov 2026 in the overnight run.

Rules: original writing only (never paraphrase SCI/IBF study guides or competitors), every rule backed by a public source
in `sources`, no "guaranteed pass", no real exam questions, and say "check SCI/IBF/MAS for the latest" where rules can change.
Blocks: a plain string is a paragraph; ("ul", [...]), ("ol", [...]) or ("table", (header, rows)).
"""

FAA_N26 = ("MAS Notice FAA-N26: Competency Requirements for Representatives of Financial Advisers (in force 1 April 2024)",
           "https://www.mas.gov.sg/regulation/notices/notice-faa-n26")
RT = ("Rajah & Tann Asia: MAS implements CMFAS exam changes (legal update, Oct 2023, with the old-to-new module table)", "https://rajahtannasia.com/wp-content/uploads/2023/10/2023-10_MAS-implement-CMFAS-Exam-changes.pdf")
GIARR = ("General Insurance Association of Singapore: Agents' Registration Regulations, Appendix A (Fit and Proper Criteria)",
         "https://mail.gia.org.sg/images/resources/For-Agents/GIARR-2025---Appendix-A---Fit--Proper-Criteria.pdf")

ARTICLES = [
    dict(
        path="which-cmfas-modules-do-i-need",
        date="2026-11-30",
        exams=["cmfas-res5", "cmfas-m9", "cmfas-hi"],
        title="Which CMFAS Modules Do I Need? A 2026 Guide by Role",
        h1="Which CMFAS modules do I need? A guide by role (2026)",
        desc=("Which CMFAS and SCI papers you need for life insurance, unit trusts, health insurance, general insurance and securities, "
              "under MAS Notice FAA-N26. With the combined papers CM-LIP, CM-CIS and CM-LIC explained."),
        intro=("The paper codes are the most confusing part of getting licensed. This guide maps each job to the papers it needs, "
               "using the MAS rules in force since 1 April 2024. Your firm's compliance team has the final say on your own appointment."),
        sections=[
            ("The short answer", [
                "If you will give financial advice, you need RES5 plus the product paper for whatever you will advise on. "
                "RES5 is the rules and ethics paper, and every financial adviser representative needs it. The product papers are where people get lost, so here they are by job.",
                ("table", (["If you will advise on…", "You need", "Combined paper (one sitting)"], [
                    ["Life insurance, including investment-linked policies (ILPs)", "RES5 + M9 + M9A", "CM-LIP (M9 + M9A)"],
                    ["Unit trusts and other collective investment schemes", "RES5 + M8 + M8A", "CM-CIS (M8 + M8A)"],
                    ["Both life insurance and unit trusts", "RES5 + M8 + M8A + M9 + M9A", "CM-LIC (all four)"],
                    ["Health insurance (hospital, critical illness, disability)", "Add HI on top of the above", "None"],
                    ["Securities, at a financial adviser", "RES5 + CM-EIP", "None"],
                    ["General insurance (motor, home, travel, commercial)", "BCP + PGI and/or ComGI", "Together they make up the CGI"],
                ])),
                "Read across the row for your job. The combined papers let you sit two or more product papers as one exam, which saves a booking but means one longer paper.",
            ]),
            ("Life insurance agents: RES5, M9, M9A and HI", [
                "Most new life insurance agents sit four papers: RES5, M9, M9A and HI. Under MAS Notice FAA-N26, advising on life policies needs RES5 plus M9 and M9A (or CM-LIP, which covers both). "
                "Because most life plans now carry health or critical illness benefits, agencies normally ask for HI as well.",
                "A sensible order is RES5 first (it is pure rules and has the highest pass marks), then M9, then M9A, then HI. M9 is the long one: 100 questions in 2 hours, with the ILP calculations chapter where many candidates lose marks.",
                ("ul", ["RES5: 150 questions, 3 hours, 75% on Part I and 80% on Part II in the same sitting",
                        "M9: 100 questions, 2 hours, 70%",
                        "M9A: 50 questions, 1 hour, 70%",
                        "HI: 50 questions, 75 minutes, 70%"]),
            ]),
            ("Unit trusts: M8 and M8A (CM-CIS)", [
                "To advise on unit trusts and other collective investment schemes you need RES5 plus M8 and M8A, or CM-CIS, which is the two together. "
                "M8 covers how funds work: fund parties, charges, NAV and the Code on Collective Investment Schemes. M8A covers funds that use derivatives: options, structured payoffs, CPPI and leveraged ETFs.",
                "FAA-N26 also lets some capital markets passes stand in for these papers: CM-EIP or CM-CMP exempts you from M8, and CM-SIP or CM-CMP exempts you from M8A. Check your exemptions before you book.",
            ]),
            ("Bank relationship managers and bancassurance", [
                "Bank roles often sell both insurance and investments, so many banks ask new staff to clear RES5, M8, M8A, M9, M9A and HI. "
                "That is six papers, or three sittings if you use RES5, CM-LIC and HI. Your bank decides the exact set for your role, so ask your trainer for the list before you book anything.",
            ]),
            ("General insurance agents: BCP, PGI and ComGI", [
                "General insurance (motor, home, travel, fire and business cover) has its own papers, run by SCI. To register with the General Insurance Association's Agents' Registration Board you need the Certificate in General Insurance (CGI), made up of:",
                ("ul", ["BCP and PGI if you will sell only personal insurance (motor, home, travel, personal accident)",
                        "BCP and ComGI if you will sell only commercial insurance (fire, business interruption, marine, liability)",
                        "BCP, PGI and ComGI to sell both"]),
                "BCP is the principles paper (indemnity, insurable interest, utmost good faith, proximate cause) and the other two build on it, so sit BCP first.",
            ]),
            ("Rules that catch people out", [
                ("ul", [
                    "Your RES5 pass can lapse. Under FAA-N26 it stops being valid if you don't start giving advice within three years of passing, or if you stop for three years.",
                    "The minimum academic requirement under FAA-N26 is at least 21 years old plus a full GCE A-Level certificate, an IB diploma, a polytechnic diploma or an equivalent.",
                    "Old names still float around. On 1 April 2024 M5 became RES5, M6 became CM-EIP, M6A became CM-SIP and M1B became RES1B. M8, M8A, M9 and M9A kept their names. See our guide to the old and new module names.",
                    "Exam fees, formats and pass marks can change, so check SCI before you book.",
                ]),
            ]),
            ("Where to start", [
                "Try the free 10-question sample quiz: it covers RES5, M8, M9, M9A, HI and BCP, so your weakest answer points to the paper to start with. "
                "Each paper also has its own free page of practice questions with worked answers.",
            ]),
        ],
        faq=[
            ("Do I need RES5 before M9?", "There is no rule about order, but you need RES5 and your product papers before you can be appointed. Many candidates sit RES5 first because it is pure rules with no calculations."),
            ("Is CM-LIP easier than taking M9 and M9A separately?", "The content is the same. CM-LIP puts both into one sitting, so you book once, but it is a longer paper and you need to be ready for both at the same time."),
            ("Do I need HI to sell life insurance?", "MAS ties HI to health insurance (hospital, critical illness and disability cover). Because most life plans now include those benefits, agencies normally ask for HI too. Ask your agency."),
            ("Does a CMFAS pass expire?", "RES5 lapses if you don't start (or restart) giving advice within three years. For other papers, check FAA-N26 and ask your firm's compliance team."),
        ],
        sources=[FAA_N26, RT, GIARR, ("MAS FAQs on Competency Requirements for Representatives of Financial Advisers", "https://www.mas.gov.sg/regulation/faqs/faqs-on-competency-requirements-for-representatives-of-financial-advisers")],
    ),
    dict(
        path="cmfas-m9-ilp-calculations",
        date="2026-11-30",
        exams=["cmfas-m9"],
        title="CMFAS M9 ILP Calculations Explained, with Worked Examples",
        h1="CMFAS M9 ILP calculations, explained with worked examples",
        desc=("The five ILP calculations in CMFAS M9, worked step by step: premium allocation, units bought, bid-offer spread, "
              "unit cancellation for charges and the death benefit. Original examples."),
        intro=("Investment-linked policy (ILP) sums are where many M9 candidates drop marks, because each one has a trap built in. "
               "Here are the five that come up, each worked through with one set of numbers so you can see how they connect."),
        sections=[
            ("The numbers we'll use", [
                "One policyholder, one year: a regular premium of S$3,000, a premium allocation rate of 90%, and a fund with an offer (buying) price of S$1.50. "
                "Every example below follows from these numbers.",
            ]),
            ("1. How much of the premium is invested", [
                "Only the allocated part of a premium buys units. The rest pays for distribution and other costs.",
                ("ul", ["Amount invested = premium × allocation rate",
                        "S$3,000 × 90% = S$2,700"]),
                "The trap: allocation rates in the early years of a regular-premium ILP can be well below 100%, so the first years invest less than you pay. Some products allocate more than 100% later on, as a bonus allocation.",
            ]),
            ("2. How many units you get", [
                "Units are always bought at the offer price, which is the higher of the two prices.",
                ("ul", ["Units = amount invested ÷ offer price",
                        "S$2,700 ÷ S$1.50 = 1,800 units"]),
                "The trap: dividing the whole S$3,000 by the price gives 2,000 units. The exam always offers that answer.",
            ]),
            ("3. What the bid-offer spread costs you", [
                "Units are sold back at the bid price, which is lower than the offer price. The gap is the bid-offer spread, a cost you pay up front.",
                ("ul", ["Spread as a % of the offer price = (offer − bid) ÷ offer",
                        "With an offer of S$1.05 and a bid of S$1.00: S$0.05 ÷ S$1.05 = 4.76%",
                        "Selling our 1,800 units at a bid of S$1.60: 1,800 × S$1.60 = S$2,880"]),
                "Notice that even after the price rose from S$1.50 to a bid of S$1.60, the policyholder gets back S$2,880, less than the S$3,000 premium. "
                "The bid would have to reach S$3,000 ÷ 1,800 = S$1.67 just to break even. That is the allocation rate and the spread working together, and it's why ILPs are long-term products.",
            ]),
            ("4. Paying charges by cancelling units", [
                "Insurance and policy charges in an ILP are usually paid by cancelling units at the bid price, not by asking for more money.",
                ("ul", ["Units cancelled = charge ÷ bid price",
                        "A monthly charge of S$30 with a bid of S$1.20: S$30 ÷ S$1.20 = 25 units"]),
                "The trap: when prices fall, more units are cancelled for the same charge, and the cost of insurance usually rises with age. Both can drain the fund faster than a client expects.",
            ]),
            ("5. The death benefit", [
                "ILPs pay one of two kinds of death benefit, and the exam tests the difference.",
                ("table", (["Type", "Death benefit", "With a S$100,000 sum assured and S$2,880 in units"], [
                    ["Higher of sum assured or account value", "Whichever is larger", "S$100,000"],
                    ["Sum assured plus account value", "Both added together", "S$102,880"],
                ])),
                "Read the question for the word \"plus\" or \"higher of\" before you calculate anything.",
            ]),
            ("A 20-minute drill", [
                ("ol", ["Write the five formulas above on one card from memory.",
                        "Make up your own numbers (premium, allocation, two prices) and run all five.",
                        "Check every answer against the trap listed for that step.",
                        "Then try the free M9 practice questions, which include two ILP sums."]),
            ]),
        ],
        faq=[
            ("Is the offer price or the bid price used to buy ILP units?", "The offer price. Units are bought at the offer price and sold or cancelled at the bid price."),
            ("Are ILP calculations a big part of M9?", "The ILP chapter is one of the most calculation-heavy parts of M9, and it's where many candidates lose marks. The free M9 practice page and the M9 pack both include ILP sums."),
            ("Do I need a calculator for M9?", "Check the current SCI rules for your sitting before exam day. Either way, practise these five sums until you can do them quickly."),
        ],
        sources=[("MAS: Investment-linked policies (MoneySense guide for consumers)", "https://www.moneysense.gov.sg/")],
    ),
    dict(
        path="how-to-pass-cmfas-res5",
        date="2026-11-30",
        exams=["cmfas-res5"],
        title="How to Pass CMFAS RES5: The 75% and 80% Rule, Explained",
        h1="How to pass CMFAS RES5: a study plan for the 75% and 80% rule",
        desc=("How CMFAS RES5 is passed (75% on Part I and 80% on Part II, same sitting), why candidates fail, "
              "and a two-week study plan. Plus the topics that are worth the most marks."),
        intro=("RES5 is the rules and ethics paper every financial adviser representative needs. It has no calculations, but it has the highest pass marks of the CMFAS papers, "
               "and you have to clear both parts in the same sitting. This guide is about how to study for that."),
        sections=[
            ("How RES5 is passed", [
                ("ul", ["150 multiple-choice questions in 3 hours",
                        "Part I: you need 75%",
                        "Part II: you need 80%",
                        "Both in the same sitting. Fail either part and you resit the whole paper."]),
                "That last rule is what makes RES5 hard. A strong Part I can't make up for a weak Part II, so you can't skip a topic and hope to win the marks back elsewhere.",
                "Formats and pass marks can change, so check the current details with SCI before you book.",
            ]),
            ("Why people fail RES5", [
                ("ul", [
                    "They read the notes once and book. RES5 tests exact rules (time limits, who must be told, what must be recorded), and close-enough recall loses marks.",
                    "They mix up similar rules: the cooling-off period for one product versus another, or which regulator a rule comes from.",
                    "They treat Part II as common sense. The ethics questions have one answer the regulations prefer, and it is often not the friendliest one for the client in the moment.",
                    "They practise without timing themselves. 150 questions in 3 hours is just over a minute each.",
                ]),
            ]),
            ("A two-week study plan", [
                ("table", (["Days", "What to do"], [
                    ["1 to 3", "Read through every chapter once, fast. Mark each rule that has a number in it: days, amounts, percentages."],
                    ["4 to 6", "Turn every marked rule into a flashcard: the number on one side, the rule on the other."],
                    ["7 to 9", "Study the ethics and fair-dealing chapters as their own block. For each, write down what the representative must do, not what would be nice."],
                    ["10 to 11", "Sit a full timed mock. Score Part I and Part II separately against 75% and 80%."],
                    ["12 to 13", "Redo every wrong answer. Write one line on why the right answer is right."],
                    ["14", "Light review of the flashcards only. Sleep."],
                ])),
            ]),
            ("Topics worth your time", [
                ("ul", [
                    "Know-your-client and needs analysis: what to collect, and what to do when a client won't give it (MAS Notice FAA-N16).",
                    "Fair Dealing: the outcomes MAS expects financial institutions to deliver to customers.",
                    "The balanced scorecard: how representatives are assessed on non-sales KPIs, and what a poor grade means.",
                    "Anti-money laundering: suspicious transaction reports, and why you must never tell the client a report was made.",
                    "Dispute resolution: where clients go when they disagree with an adviser (FIDReC) and its limits.",
                ]),
                "Our free RES5 practice page has eight original questions on these topics, each with the source rule.",
            ]),
            ("On exam day", [
                ("ul", ["Answer every question. A blank scores the same as a wrong answer.",
                        "In ethics questions, look for the option that protects the client and is documented.",
                        "If two options both look right, pick the one that follows the rule exactly, not the one that sounds most helpful."]),
            ]),
        ],
        faq=[
            ("What is the pass mark for RES5?", "75% on Part I and 80% on Part II, both in the same sitting."),
            ("Is RES5 harder than M9?", "They are hard in different ways. M9 has calculations and more product detail; RES5 has no sums but needs exact recall and higher pass marks."),
            ("How long should I study for RES5?", "Many candidates plan for two to three weeks of steady study. Book the exam when you can score above the pass marks on a timed mock, not before."),
            ("Was RES5 called M5 before?", "Yes. RES5 replaced Module 5 on 1 April 2024, when the rules papers were renamed Rules, Ethics and Skills (RES). Older notes and forum posts still say M5."),
        ],
        sources=[FAA_N26, RT, ("MAS Notice FAA-N16 on Recommendations on Investment Products", "https://www.mas.gov.sg/regulation/notices/notice-faa-n16")],
    ),
    dict(
        path="cmfas-m9-study-plan",
        date="2026-11-30",
        exams=["cmfas-m9", "cmfas-m9a"],
        title="CMFAS M9 Study Plan: How to Pass in 3 Weeks (2026)",
        h1="CMFAS M9 study plan: how to pass in three weeks",
        desc=("A three-week CMFAS M9 study plan: which chapters to start with, where the marks are, the ILP sums to drill, "
              "and when you are ready to book. Plus how M9A fits in (CM-LIP)."),
        intro=("M9 (Life Insurance and Investment-Linked Policies) is the longest product paper most new agents sit: 100 questions in 2 hours, and you need 70%. "
               "This is a three-week plan that works around a full-time job."),
        sections=[
            ("What M9 covers, in plain words", [
                ("ul", ["How life insurance works: term, whole life, endowment and how premiums are set",
                        "Policy terms: nominations, free-look, surrender, lapse and reinstatement",
                        "Participating policies and bonuses",
                        "Investment-linked policies (ILPs): units, prices, charges and the sums that go with them",
                        "Protection for policyholders when an insurer fails"]),
                "If you have only a little time, ILPs and nominations are the two areas to get solid first. ILPs have the sums; nominations have the trap questions.",
            ]),
            ("Week 1: read for understanding", [
                ("ul", ["An hour a day on weekdays, two hours on each weekend day.",
                        "Read one chapter a day. At the end of each, write five lines on what a client would need to know.",
                        "Start a list of every number you meet: days, percentages, limits. That list becomes your flashcards."]),
            ]),
            ("Week 2: the hard parts", [
                ("ul", ["Drill the five ILP calculations until you can do each in under a minute (see our worked guide).",
                        "Nominations: learn the difference between a revocable nomination and a trust (irrevocable) nomination, and what the policyholder can and can't do after each.",
                        "Do the free M9 practice questions and note which ones you got wrong and why."]),
            ]),
            ("Week 3: test yourself", [
                ("ul", ["Sit one full 100-question timed mock early in the week.",
                        "Spend the next two days only on what you got wrong.",
                        "Sit a second mock. If you are above 75% on both, you have a margin over the 70% pass mark. Book.",
                        "If you are below 70%, give it one more week rather than paying for a resit."]),
            ]),
            ("Should you take M9A together with M9 (CM-LIP)?", [
                "To advise on life policies you need M9 and M9A, or CM-LIP, which combines them in one sitting. M9A is the shorter paper on structured ILPs, options and futures. "
                "If maths and derivatives are your weak spot, take them separately so you can focus. If you are comfortable with both, CM-LIP saves a booking.",
            ]),
        ],
        faq=[
            ("How many questions are in M9?", "100 multiple-choice questions in 2 hours. The pass mark is 70%."),
            ("Can I pass M9 in one week?", "Some people do, especially with a finance background, but most candidates need two to four weeks alongside work. Book when you can score above 70% on a timed mock."),
            ("Is M9 harder than M9A?", "M9 is longer and broader. M9A is shorter but has more derivatives and maths, so if numbers are your weak spot it can feel harder per question."),
        ],
        sources=[FAA_N26],
    ),
    dict(
        path="bcp-pgi-comgi-guide",
        date="2026-11-30",
        exams=["sci-cgi"],
        title="BCP, PGI and ComGI: SCI General Insurance Exams Explained",
        h1="BCP, PGI and ComGI explained: which SCI general insurance papers you need",
        desc=("What the SCI BCP, PGI and ComGI papers cover, which ones you need to register as a general insurance agent, "
              "the order to take them in and the topics that trip people up."),
        intro=("If you will sell motor, home, travel or business insurance in Singapore, you need SCI's general insurance papers, not just the CMFAS ones. "
               "Here is what each paper covers and which combination you need."),
        sections=[
            ("Which papers you need", [
                "The General Insurance Association's registration rules ask for the Certificate in General Insurance (CGI). The combination depends on what you will sell:",
                ("table", (["You will sell", "Papers"], [
                    ["Personal insurance only (motor, home, travel, personal accident)", "BCP + PGI"],
                    ["Commercial insurance only (fire, business interruption, marine, liability)", "BCP + ComGI"],
                    ["Both", "BCP + PGI + ComGI"],
                ])),
                "If you are a life agent adding general insurance, your agency will tell you which combination it wants.",
            ]),
            ("BCP: the principles paper", [
                "BCP (Basic Insurance Concepts and Principles) is 40 questions in 45 minutes, closed book. It covers the rules every policy runs on:",
                ("ul", ["Insurable interest: you must stand to lose if the loss happens, and for property it must exist at the time of the loss",
                        "Utmost good faith: what must be disclosed, and what makes a fact material",
                        "Indemnity: putting you back where you were, and how average, excess and franchise change the payout",
                        "Contribution and subrogation: what happens with two insurers, or when someone else caused the loss",
                        "Proximate cause: which cause counts when one event leads to another"]),
                "Take BCP first. PGI and ComGI both assume you know these principles.",
            ]),
            ("PGI: personal insurance", [
                "PGI (Personal General Insurance) is 50 questions in 75 minutes. It covers the policies individuals buy: motor (including what's compulsory by law), home and contents, travel, personal accident and domestic helper cover. "
                "Expect questions on what each type of motor policy covers and on how under-insurance cuts a home claim.",
            ]),
            ("ComGI: commercial insurance", [
                "ComGI (Commercial General Insurance) is 50 questions in 75 minutes. It covers what businesses buy: fire and business interruption, work injury compensation, marine cargo, liability and professional indemnity, and fidelity guarantee. "
                "The traps are usually about which policy covers which loss, and about claims-made versus losses-occurring wording.",
            ]),
            ("The sums you will meet", [
                ("ul", ["Average (under-insurance): claim × sum insured ÷ value at risk",
                        "Rateable proportion between two insurers: each pays its share of the total cover",
                        "Excess: always taken off the claim. Franchise: nothing paid below it, the whole claim paid above it.",
                        "First-loss cover: paid in full up to the first-loss sum, with no average"]),
                "The free BCP, PGI and ComGI practice pages each have worked examples of these.",
            ]),
        ],
        faq=[
            ("Is BCP part of CMFAS?", "No. BCP, PGI and ComGI are SCI's general insurance exams. CMFAS covers the financial advisory and capital markets papers such as RES5, M9 and M8."),
            ("How many questions are in BCP?", "40 multiple-choice questions in 45 minutes, closed book."),
            ("Do I need HI for general insurance?", "HI is the health insurance paper. If you will also sell health products, check with your principal insurer whether it is required."),
        ],
        sources=[GIARR, ("Singapore College of Insurance (exam details and booking)", "https://www.scicollege.org.sg/")],
    ),
    dict(
        path="cmfas-old-vs-new-module-names",
        date="2026-11-30",
        exams=["cmfas-res5", "cmfas-res1b-cm-eip", "cmfas-m9"],
        title="CMFAS Old vs New Module Names: M5, M6, M1B to RES5, CM-EIP",
        h1="CMFAS old and new module names: M5 is now RES5, M6 is CM-EIP",
        desc=("M5 is now RES5, M6 is CM-EIP, M6A is CM-SIP and M1B is RES1B. The full map of old and new CMFAS module codes since 1 April 2024, "
              "plus the combined papers CM-CIS, CM-LIP and CM-LIC."),
        intro=("If your agency, a forum post or an old set of notes says M5 or M6, it is using the names from before 1 April 2024. "
               "Here is the full map, so you know exactly which paper to book now."),
        sections=[
            ("The map", [
                ("table", (["Old name", "Name since 1 April 2024", "What it is"], [
                    ["M1A", "RES1A", "Capital markets rules paper (IBF)"],
                    ["M1B", "RES1B", "Capital markets rules paper for dealing in securities (IBF)"],
                    ["M2A", "RES2A", "Capital markets rules paper (IBF)"],
                    ["M3", "RES3", "Capital markets rules paper (IBF)"],
                    ["M4A", "RES4", "Capital markets rules paper (IBF)"],
                    ["M5", "RES5", "Rules, ethics and skills for financial advisory services"],
                    ["M6", "CM-EIP", "Product paper: excluded investment products (shares, bonds, simple funds)"],
                    ["M6A", "CM-SIP", "Product paper: specified investment products (derivatives, structured products)"],
                    ["M10", "RESP10", "Capital markets rules paper (IBF)"],
                    ["M8, M8A, M9, M9A", "Unchanged", "Product papers for unit trusts (M8, M8A) and life insurance and ILPs (M9, M9A)"],
                ])),
                "RES stands for Rules, Ethics and Skills. MAS renamed the old Rules and Regulations papers when its new competency notices came into force on 1 April 2024, and added ethics and skills content.",
            ]),
            ("The new combined papers", [
                "The change also added combined papers. Each lets you sit two or more product papers as one exam:",
                ("table", (["Combined paper", "Covers", "Who usually takes it"], [
                    ["CM-CIS", "M8 + M8A", "Advisers on unit trusts"],
                    ["CM-LIP", "M9 + M9A", "Life insurance agents"],
                    ["CM-LIC", "M8 + M8A + M9 + M9A", "Advisers on both, including many bank roles"],
                    ["CM-CMP", "CM-EIP + CM-SIP", "Capital markets roles across simple and complex products"],
                ])),
                "You don't have to use the combined papers. M8, M8A, M9 and M9A can still be sat one at a time.",
            ]),
            ("Do old passes still count?", [
                "In most cases, yes. A pass in an old module generally counts towards the paper that replaced it, but the rules on lapsed and deemed passes are detailed. "
                "For example, under MAS Notice FAA-N26 a RES5 pass stops being valid if you don't start giving advice within three years. If your pass is old, check with your firm's compliance team before you rely on it.",
            ]),
            ("Using old study material", [
                ("ul", ["Old M8, M8A, M9 and M9A notes are about the right papers, but check the edition date: rules on health insurance riders, policyholder protection and fees have all changed in recent years.",
                        "Old M5 notes are missing the ethics and skills content added to RES5.",
                        "Old M6 and M6A notes cover similar products to CM-EIP and CM-SIP, but the syllabus was rewritten, so use them as background only."]),
            ]),
        ],
        faq=[
            ("Does CMFAS M5 still exist?", "No. M5 was replaced by RES5 on 1 April 2024."),
            ("Is M6A the same as CM-SIP?", "CM-SIP replaced M6A on 1 April 2024. It covers specified investment products such as derivatives and structured products."),
            ("Is CM-LIP the same as M9?", "No. CM-LIP is M9 and M9A combined into one sitting. To advise on life policies you need both, either separately or as CM-LIP."),
            ("Was RES1B called M1B?", "Yes. RES1B replaced Module 1B on 1 April 2024."),
        ],
        sources=[FAA_N26, RT],
    ),
    dict(
        path="cea-res-exam-2027-guide",
        date="2026-11-30",
        exams=["cea-res-exam"],
        title="CEA RES Exam 2027: Format, Fees, Dates and Syllabus Topics",
        h1="CEA RES exam 2027: format, fees, dates and what the syllabus covers",
        desc=("The CEA Real Estate Salesperson (RES) exam in 2027: two papers of 80 MCQs, 60 to pass each, S$512.30 for both, "
              "sittings in March, July and October, and the topics in the revised 2027 syllabus."),
        intro=("A revised RES syllabus applies to every exam from 1 January 2027. Here is what the exam looks like, what it costs, when it runs, "
               "and what each paper covers under the new syllabus, all from CEA's own pages."),
        sections=[
            ("The format", [
                ("table", (["", "Paper 1", "Paper 2"], [
                    ["Section A", "60 MCQs (60 marks)", "60 MCQs (60 marks)"],
                    ["Section B", "20 MCQs on one or two case studies (40 marks)", "20 MCQs on one or two case studies (40 marks)"],
                    ["Time", "2.5 hours", "2.5 hours"],
                    ["Pass mark", "60", "60"],
                ])),
                "Each case-study question is worth two marks, twice a Section A question. Section B is 40 of the 100 marks, so practise case studies as hard as the MCQs.",
            ]),
            ("What changed in the 2027 syllabus", [
                "CEA last revised the RES syllabus in January 2017. Its FAQ lists the changes for 2027:",
                ("ul", ["Three new competency units, all in Paper 2: CU3.2 Professional practice, ethics and conduct; CU3.4 Prevention of money laundering, proliferation financing and terrorism financing (PMLPFTF) obligations; CU3.9 Green buildings and leases",
                        "One unit removed: Foreign Worker Housing",
                        "Four units renamed: CU1.6 is now State Lands Act and Land Betterment Charge Act; CU2.4 Negligence is now Property torts; CU3.13 Marketing of special properties is now Marketing of conservation properties; CU4.5 Leasing of private properties is now Leasing of residential private properties",
                        "No change to the format or duration of either paper"]),
                "So most of the new material is in Paper 2. If you have old notes from a 2025 or 2026 course, add the three new units and drop foreign worker housing.",
            ]),
            ("Resitting a paper in 2027", [
                ("ul", ["A paper you passed still counts if the pass is within two years of your course completion date. You only resit the paper you failed, within the same two-year window.",
                        "A resit from 1 January 2027 is set on the revised syllabus, so study the new topics for that paper.",
                        "You don't need to redo the course if your exam date is within two years of finishing it. Bridging and revision classes are optional, and self-study is allowed.",
                        "Attending a bridging course doesn't extend your two-year course certificate."]),
            ]),
            ("Fees and 2027 dates", [
                ("ul", ["Full sitting (both papers): S$512.30, GST included",
                        "One paper only: S$283.40, only if you've already passed the other paper",
                        "March sitting: Paper 1 on Sat 13 March, Paper 2 on Sun 14 March",
                        "July sitting: 17 and 18 July",
                        "October sitting: 30 and 31 October"]),
                "Registration has two stages: first an indication of interest on GovEntry, then registration and payment on NTUC LearningHub's portal. CEA says dates and fees can change, so check its page before you plan.",
            ]),
            ("Before you can sit", [
                ("ul", ["Complete the RES course with a CEA-approved course provider, with at least 75% attendance.",
                        "The course certificate is valid for two years and can't be extended. After that you have to redo the course.",
                        "Education: at least four GCE O-Level passes (or equivalent), or Level 5 and above in all five WPLN components.",
                        "Some degrees and diplomas exempt you from one or both papers. Check CEA's list."]),
            ]),
            ("What Paper 1 covers (2027 syllabus)", [
                "Paper 1 is mostly land law. Its two competency units cover:",
                ("ul", ["The real estate market, its players and government intervention",
                        "Land, estates in land, rights in another's land and registration of titles",
                        "The State Lands Act and the Land Betterment Charge Act",
                        "Contract, agency, landlord and tenant, and property torts",
                        "Mortgages, gifts, trusts, succession, future interests and co-ownership",
                        "Restrictions on who can hold land, and planning and development"]),
                "The traps are the legal distinctions: leasehold versus freehold estates, joint tenancy versus tenancy in common, and what happens to each on death.",
            ]),
            ("What Paper 2 covers (2027 syllabus)", [
                "Paper 2 is practice, marketing and transactions:",
                ("ul", ["Regulation of the agency industry, and professional practice, ethics and conduct",
                        "Anti-money laundering, proliferation financing and terrorism financing obligations",
                        "Listings, methods of sale and advertising rules",
                        "Green buildings and leases",
                        "Marketing residential, commercial, industrial and conservation properties",
                        "The Consumer Protection (Fair Trading) Act",
                        "Selling uncompleted and completed private property, collective sales and HDB flats",
                        "Leasing private homes and renting out HDB flats or rooms",
                        "Property taxes, property finance and the calculations that go with them"]),
                "Paper 2 is where the sums are: stamp duties, loan limits and financing calculations. Learn the rates in force, because CEA won't test policy changes announced within one month before your exam.",
            ]),
            ("How to study for it", [
                ("ol", ["Study for the 2027 syllabus, not old notes, if you sit from January 2027.",
                        "Do Paper 1 law as short comparisons (this versus that), because that is how the MCQs are built.",
                        "For Paper 2, keep a one-page sheet of current rates and redo every calculation until it's quick.",
                        "Practise case studies under time: 20 questions are 40% of each paper.",
                        "Sit both papers in the same weekend only if you score 60+ on a timed mock of each."]),
            ]),
        ],
        faq=[
            ("What is the pass mark for the RES exam?", "60 for each paper, which CEA says is subject to review."),
            ("How much does the RES exam cost?", "S$512.30 for both papers, or S$283.40 for one paper if you have already passed the other (GST included, as at November 2026)."),
            ("When are the 2027 RES exams?", "March (13 and 14), July (17 and 18) and October (30 and 31), Paper 1 on the Saturday and Paper 2 on the Sunday. CEA says dates can change."),
            ("Does the 2027 syllabus apply to me?", "It applies to exams from 1 January 2027. The 2025 and 2026 exams use the previous syllabus."),
            ("I passed one paper in 2026. Do I resit it in 2027?", "No, as long as the pass is within two years of your course completion date. You only resit the paper you failed, and that resit follows the 2027 syllabus."),
            ("What is new in the 2027 RES syllabus?", "Three new Paper 2 units (professional ethics and conduct, anti-money laundering obligations, and green buildings and leases), one unit removed (foreign worker housing) and four units renamed. The format and duration are unchanged."),
        ],
        sources=[("CEA: Prepare for the Real Estate Salesperson Examination", "https://www.cea.gov.sg/real-estate-professionals/for-aspiring-real-estate-salespersons/real-estate-salesperson-examination/prepare-for-the-real-estate-salesperson-examination/"),
                 ("CEA: RES Examination Syllabus 2027 (PDF)", "https://isomer-user-content.by.gov.sg/71/25d2fc43-4e98-400d-85bd-8ffde09d2cec/RES%20examination%20Syllabus%202027.pdf"),
                 ("CEA: Revised RES examination syllabus FAQs (version as at 27 Aug 2025, PDF)", "https://isomer-user-content.by.gov.sg/71/e331bb2c-1bcd-46d7-85f1-8f2d8c448c68/RES%20FAQs%20(Version%20as%20at%2027%20Aug%202025)v1.pdf")],
    ),
    dict(
        path="cmfas-exam-formats-pass-marks",
        date="2026-12-04",
        exams=["cmfas-res5", "cmfas-m9", "sci-cgi"],
        title="CMFAS and SCI Exam Formats and Pass Marks (2026): One Table",
        h1="CMFAS, SCI and CEA exam formats and pass marks (2026)",
        desc=("Every common CMFAS, SCI and CEA RES paper in one table: number of questions, time allowed and pass mark, "
              "for RES5, M8, M8A, M9, M9A, HI, RES1B, CM-EIP, BCP, PGI, ComGI and the CEA RES papers."),
        intro=("How many questions, how long, and what score you need, for the papers most candidates sit, in one place. "
               "Formats can change, so check the exam body's page before you book."),
        sections=[
            ("The table", [
                ("table", (["Paper", "Questions", "Time", "To pass"], [
                    ["RES5 (formerly M5)", "150: 110 in Part I + 40 in Part II", "3 hours", "75% on Part I and 80% on Part II, in the same sitting"],
                    ["M8", "50", "1 hour", "70%"],
                    ["M8A", "50", "1 hour", "70%"],
                    ["M9", "100", "2 hours", "70%"],
                    ["M9A", "50", "1 hour", "70%"],
                    ["HI (Health Insurance)", "50", "75 minutes", "70% (35 of 50)"],
                    ["RES1B (formerly M1B)", "60", "1.5 hours", "75%"],
                    ["CM-EIP (formerly M6)", "90", "2.5 hours", "70% (63 of 90)"],
                    ["SCI BCP", "40", "45 minutes", "70% (28 of 40)"],
                    ["SCI PGI", "50", "75 minutes", "70%"],
                    ["SCI ComGI", "50", "75 minutes", "70% (35 of 50)"],
                    ["CEA RES Paper 1", "80: 60 MCQs + 20 case-study MCQs", "2.5 hours", "60 out of 100"],
                    ["CEA RES Paper 2", "80: 60 MCQs + 20 case-study MCQs", "2.5 hours", "60 out of 100"],
                ])),
                "All of these are multiple choice. The CMFAS and SCI papers are computer-based; the CEA RES papers are sat on paper.",
            ]),
            ("What the numbers mean in practice", [
                ("ul", ["RES5 Part II is the tightest: you can get only 8 of the 40 questions wrong. Failing either part means resitting the whole paper.",
                        "On a 70% paper with 50 questions, you can miss 15. On M9 (100 questions), you can miss 30.",
                        "RES1B at 75% leaves room for only 15 wrong answers out of 60.",
                        "CEA RES case-study questions carry two marks each, so Section B is 40% of each paper."]),
            ]),
            ("Which papers do you need?", [
                "That depends on what you will advise on. See the guide to which CMFAS modules you need, or use Find my pack to go straight to the right study pack.",
            ]),
        ],
        faq=[
            ("What is the pass mark for most CMFAS papers?", "70% for M8, M8A, M9, M9A, HI and CM-EIP. RES5 needs 75% on Part I and 80% on Part II in the same sitting, and RES1B needs 75%."),
            ("How long is the RES5 exam?", "3 hours for 150 questions (110 in Part I and 40 in Part II)."),
            ("How many questions are in the SCI BCP exam?", "40 questions in 45 minutes, and you need 70%."),
        ],
        sources=[FAA_N26, RT,
                 ("CEA: Prepare for the Real Estate Salesperson Examination", "https://www.cea.gov.sg/real-estate-professionals/for-aspiring-real-estate-salespersons/real-estate-salesperson-examination/prepare-for-the-real-estate-salesperson-examination/"),
                 ("Singapore College of Insurance (SCI): examinations", "https://www.scicom.org.sg/")],
    ),
]
