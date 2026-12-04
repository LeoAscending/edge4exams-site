"""Overnight additions (30 Nov 2026): the free 10-question CMFAS sample quiz, the free-sample signup and the free articles.

Rules (see CLAUDE.md): every question original, every calculation checked in code, no real exam questions,
no "guaranteed pass", every rule-based claim backed by a public source in `sources`.
"""

# Gumroad slug of the free CMFAS sample (S$0+). Live since 4 Dec 2026 (product id xwpcpz). (Earlier note: see
# edgeforexams/overnight/05-listings.md). While this is None the site shows no signup button, so no link breaks.
FREE_CMFAS_SLUG = "free-cmfas-starter-sample"

SAMPLE_QUIZ = dict(
    path="cmfas-sample-quiz",
    title="Free CMFAS Sample Quiz: 10 Questions Across Modules (2026)",
    h1="Free CMFAS sample quiz: 10 questions, scored",
    desc=("A free 10-question CMFAS and SCI sample quiz with instant scoring and worked answers: "
          "time value, bonds, futures, excess, co-insurance, NAV and fact-finds. Original questions."),
    intro=("Ten original questions drawn from across the CMFAS and SCI papers most candidates sit first: M8, M9, M9A, HI, CM-EIP, RES5 and BCP. "
           "Pick your answers, press Check my score, then read the working. It takes about ten minutes and tells you which paper to start with."),
    questions=[
        # (paper tag, exam page path, stem, options, correct index, explanation)
        ("M9 / CM-EIP", "cmfas-m9",
         "S$10,000 is invested at 4% a year, compounded annually. What is it worth after 3 years, to the nearest dollar?",
         ["S$11,200", "S$11,249", "S$11,699", "S$10,400"], 1,
         "10,000 × 1.04³ = S$11,248.64, so S$11,249. S$11,200 is simple interest (4% of 10,000 three times). The takeaway: compounding adds interest on interest, and the exam's wrong options are usually the simple-interest answer."),
        ("CM-EIP", "cmfas-res1b-cm-eip",
         "A zero-coupon bond pays S$100 in 2 years. The market yield is 5% a year. What is its price today, to the nearest 10 cents?",
         ["S$90.00", "S$95.20", "S$90.70", "S$95.00"], 2,
         "Price = 100 ÷ 1.05² = 100 ÷ 1.1025 = S$90.70. S$90.00 takes 5% off twice without compounding. The takeaway: a zero-coupon bond's price is just its face value discounted back, so higher yields mean a lower price."),
        ("M9A", "cmfas-m9a",
         "An investor buys one futures contract of 100 units at S$50. She closes it out at S$47. Ignoring costs, what is her result?",
         ["A S$300 loss", "A S$3 loss", "A S$300 gain", "A S$4,700 loss"], 0,
         "She is long, so a fall of S$3 per unit × 100 units = a S$300 loss. S$3 forgets the contract size. The takeaway: always multiply the price move by the contract size, which is where most futures marks are lost."),
        ("BCP", "sci-cgi",
         "A home policy has a S$1,000 excess. The sum insured is adequate, and an insured loss of S$5,000 occurs. How much does the insurer pay?",
         ["S$5,000", "S$1,000", "Nothing", "S$4,000"], 3,
         "An excess (deductible) is always taken off the claim: S$5,000 − S$1,000 = S$4,000. A franchise works differently: once the loss is above it, the whole loss is paid. The takeaway: excess and franchise look alike but pay differently above the threshold."),
        ("BCP", "sci-cgi",
         "Which insurance principle does NOT normally apply to life insurance?",
         ["Utmost good faith", "Indemnity", "Insurable interest", "Proximate cause"], 1,
         "Indemnity means putting you back where you were before a loss, which cannot be measured for a human life, so life policies pay a fixed sum instead. Because indemnity doesn't apply, its corollaries (contribution and subrogation) don't apply either. The takeaway: two life policies can both pay out in full on one death."),
        ("HI", "cmfas-hi",
         "A health plan has a S$2,000 deductible and 10% co-insurance. An eligible bill is S$10,000. How much does the patient pay?",
         ["S$1,000", "S$3,000", "S$2,800", "S$2,000"], 2,
         "The patient pays the S$2,000 deductible first, then 10% of the remaining S$8,000 (S$800), so S$2,800 in total. S$3,000 applies the 10% to the whole bill. The takeaway: co-insurance applies only to the part of the bill above the deductible."),
        ("M8", "cmfas-m8",
         "A unit trust holds assets of S$52 million and has liabilities of S$2 million. There are 40 million units in issue. What is the NAV per unit?",
         ["S$1.25", "S$1.30", "S$1.20", "S$1.35"], 0,
         "NAV per unit = (assets − liabilities) ÷ units = S$50 million ÷ 40 million = S$1.25. S$1.30 forgets the liabilities. The takeaway: NAV is what investors own after the fund's debts and accrued fees are paid."),
        ("M9", "cmfas-m9",
         "A policyholder surrenders a 20-year endowment policy after 2 years. What is most likely?",
         ["She gets back all premiums plus interest", "She gets back exactly the premiums paid", "The surrender value is less than the premiums paid, and may be very little or nothing",
          "She receives the full maturity value early"], 2,
         "Costs such as distribution are mostly charged in the early years, so an endowment surrendered early usually returns less than was paid in. The takeaway: tell clients early that endowments and whole life plans are long-term commitments, because early surrender usually means a loss."),
        ("RES5", "cmfas-res5",
         "During a fact-find, a client refuses to give details of his income and existing policies, but still wants a recommendation. What should the representative do?",
         ["Refuse to deal with him at all", "Guess his income from his job title", "Recommend the product with the highest commission",
          "Tell him in writing that the advice rests on what he gave and may not be suitable, and record it"], 3,
         "A client may choose to give only part of the information. MAS Notice FAA-N16 then requires the adviser to tell the client in writing that the recommendation is based on what he provided, and that incomplete information may affect its suitability (and, if he refuses everything, that suitability becomes his responsibility). Guessing the missing facts gives no reasonable basis for advice. The takeaway: the exam rewards 'warn in writing and document', not 'refuse' or 'guess'."),
        ("M9 / CM-EIP", "cmfas-m9",
         "An investment returns 5% in a year when inflation is 3%. What is the real return, to two decimal places?",
         ["2.00%", "1.94%", "8.00%", "2.06%"], 1,
         "Real return = (1.05 ÷ 1.03) − 1 = 1.94%. 2.00% is the quick approximation (5% − 3%), which is close but not exact. The takeaway: if the options include both 2.00% and 1.94%, the exam wants the exact formula."),
    ],
    sources=[
        ("MAS Notice FAA-N16 on Recommendations on Investment Products (paragraphs 14 and 32)", "https://www.mas.gov.sg/regulation/notices/notice-faa-n16"),
    ],
)
