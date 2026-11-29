"""Free practice-question pages, one per licensing paper (CMFAS focus).

Rules (see CLAUDE.md):
- Every question is original. Never real or leaked exam questions, never copied study-text wording.
- Every calculation answer is checked in code before publishing (see the PR that adds the page).
- Every rule/fact question names a public source in `sources` (MAS notices, the Code on CIS, SCI pages).
- Exam format facts must match the exam page in build_site.py and be stated with "check SCI/IBF for the latest".
- These pages are teasers for the paid packs: keep them to 8 questions, each with a one-line takeaway the reader didn't know and never reuse questions from the paid mocks.

Each question: (stem, [options A-D], correct index, explanation).
"""

PRACTICE = [
    dict(
        path="cmfas-m8-practice-questions",
        exam_path="cmfas-m8",
        short="CMFAS M8",
        title="CMFAS M8 Practice Questions (Free, with Answers) | 2026",
        h1="CMFAS M8 practice questions, free with answers",
        desc=("8 free CMFAS M8 (Collective Investment Schemes) practice questions with worked answers: sales charges, dollar-cost averaging, "
              "Sharpe ratio, the 7-day cancellation rule and the trustee's role. Original questions."),
        intro=("Eight original questions in the style of the CMFAS Module 8 (Collective Investment Schemes) paper, each chosen for a point most candidates get wrong. "
               "Try each one, then open the answer for the working and the one-line takeaway."),
        facts=[("Questions", "50 multiple-choice"), ("Time", "About 1 hour"), ("Pass mark", "70% (35 of 50)"),
               ("Administered by", "Singapore College of Insurance (SCI)")],
        facts_note="Exam details can change. Check the current format with SCI before you book.",
        questions=[
            ("You invest S$10,000 in a unit trust. The fund deducts a 3% sales charge from the amount invested and buys units at a NAV of S$1.25 per unit. How many units do you receive?",
             ["8,000 units", "7,760 units", "7,767 units", "7,700 units"], 1,
             "Only S$9,700 is actually invested (S$10,000 less 3%), so you get S$9,700 ÷ S$1.25 = 7,760 units. 8,000 forgets the charge; 7,767 treats it as a mark-up on the price instead of a deduction from your money. The takeaway: read whether the charge comes off your money or goes on the price, because the exam uses both."),
            ("An investor puts S$1,200 into a fund each month for three months, at NAVs of S$1.00, S$0.80 and S$1.20. No charges. What is her average cost per unit, to the nearest cent?",
             ["S$1.00", "S$1.03", "S$0.93", "S$0.97"], 3,
             "She buys 1,200 + 1,500 + 1,000 = 3,700 units for S$3,600, so her average cost is S$0.97, even though the average price was exactly S$1.00. The takeaway: with dollar-cost averaging, a fixed amount buys more units when prices are low, so your average cost always ends up at or below the average price."),
            ("A unit bought at S$1.00 is now worth S$1.08. During the year it also paid a distribution of S$0.04 per unit. What is the total return?",
             ["12%", "8%", "4%", "10%"], 0,
             "Total return = (price gain + distribution) ÷ starting price = (S$0.08 + S$0.04) ÷ S$1.00 = 12%. The takeaway: a fund's price chart understates what investors earned whenever it pays distributions."),
            ("A fund returned 9% last year with a standard deviation of 14%. The risk-free rate was 2%. What is its Sharpe ratio?",
             ["0.64", "0.78", "0.50", "7.0"], 2,
             "Sharpe ratio = (return − risk-free rate) ÷ standard deviation = (9% − 2%) ÷ 14% = 0.50. 0.64 forgets the risk-free rate. The takeaway: the Sharpe ratio only rewards return above what you could earn with no risk at all."),
            ("An investor buys units in an authorised unit trust and has the usual right to cancel. The last day of her cancellation period falls on a Sunday. What happens?",
             ["The period ends on the Saturday before", "The period ends on the Sunday regardless", "The period extends to the next day that is not a Sunday or public holiday", "She loses the right to cancel"], 2,
             "Under MAS Notice SFA 04/13-N01 investors may cancel within 7 calendar days, and where the last day falls on a Sunday or public holiday the period runs to the next day that is not one. The takeaway: the 7 days are calendar days, not business days, but a Sunday or public holiday at the end never cuts the window short."),
            ("An investor redeems units in an authorised scheme. Under the Code on Collective Investment Schemes, within what time must the redemption proceeds normally be paid?",
             ["T+1 business day", "T+3 business days", "T+30 calendar days", "T+7 business days"], 3,
             "The Code on CIS requires redemption proceeds to be paid within T+7 business days. The takeaway: \u201cliquid\u201d does not mean same-day cash. Clients who need money on a fixed date should redeem early."),
            ("Under the Code on Collective Investment Schemes, what is the single entity limit for a scheme's investments in transferable securities?",
             ["10% of NAV", "5% of NAV", "20% of NAV", "25% of NAV"], 0,
             "A scheme may put no more than 10% of its NAV into transferable securities of any single entity. The takeaway: this is why an authorised fund can never be a concentrated bet on one company, however much the manager likes it."),
            ("In a unit trust, who holds the scheme's assets on behalf of the investors?",
             ["The fund manager", "The trustee", "The trustor", "The investors' financial adviser"], 1,
             "The trustee holds the scheme's property on trust for unitholders and supervises the manager. The manager decides what to buy but never holds the assets. The trustor (or settlor) is the party who sets up a trust, not the one who holds its assets, so the -ee/-or names are easy to swap under time pressure. The takeaway: if the fund manager collapses, investors' assets are still safe with the trustee, which is the whole point of the structure."),
        ],
        sources=[("MAS Notice SFA 04/13-N01: Cancellation Period for Units in Authorised CIS", "https://www.mas.gov.sg/regulation/notices/notice-sfa-0413-n01"),
                 ("MAS: Code on Collective Investment Schemes", "https://www.mas.gov.sg/regulation/codes/code-on-collective-investment-schemes"),
                 ("MAS FAQs on CIS (settlement within T+7 business days under Chapter 3.7(a) of the Code)", "https://www.mas.gov.sg/-/media/MAS/Regulations-and-Financial-Stability/Regulations-Guidance-and-Licensing/Securities-Futures-and-Fund-Management/Regulations-Guidance-and-Licensing/FAQs/COVID-FAQs-on-CIS_4-May-2020.pdf")],
        plan=["Week 1: read the notes once, then do every calculation type (NAV, offer price, units, redemption, DCA, total return, Sharpe) until you can do each in under a minute.",
              "Week 2: learn the rules and roles (trustee vs manager, authorised vs recognised schemes, the Code on CIS limits, the 7-day cancellation), then sit a full 50-question mock under a 1-hour timer.",
              "Last 3 days: redo every question you got wrong and read the trap list the night before."],
        products=["m8", "cmcis"],
    ),
]
