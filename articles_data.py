"""Free guides (articles). Written 30 Nov 2026 in the overnight run.

Rules: original writing only (never paraphrase SCI/IBF study guides or competitors), every rule backed by a public source
in `sources`, no "guaranteed pass", no real exam questions, and say "check SCI/IBF/MAS for the latest" where rules can change.
Blocks: a plain string is a paragraph; ("ul", [...]), ("ol", [...]) or ("table", (header, rows)).
"""

FAA_N26 = ("MAS Notice FAA-N26: Competency Requirements for Representatives of Financial Advisers (in force 1 April 2024)",
           "https://www.mas.gov.sg/regulation/notices/notice-faa-n26")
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
                    "Old names still float around. Older notes and forum posts say M5 for the rules paper that is now RES5; the rules papers were renamed Rules, Ethics and Skills (RES) when FAA-N26 came into force on 1 April 2024.",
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
        sources=[FAA_N26, GIARR, ("MAS FAQs on Competency Requirements for Representatives of Financial Advisers", "https://www.mas.gov.sg/regulation/faqs/faqs-on-competency-requirements-for-representatives-of-financial-advisers")],
    ),
]
