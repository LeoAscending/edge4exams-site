"""'Question bank' pages: for candidates searching the night before for an exam question bank.

Rules (see CLAUDE.md and practice_data.py):
- Be honest about the search: there is no legitimate bank of real questions. Never use bait words
  ("leaked", "actual questions", "real exam questions") as claims. The page says plainly what we offer.
- Every question is original and written at exam level: a scenario, distractors that look right,
  and an explanation of why the tempting wrong answer is wrong. Never reuse questions from the
  free practice pages or the paid mocks.
- Every calculation answer is checked in code before publishing (see the PR that adds the page).
- Every rule/fact question names a public source in `sources`.
- Each explanation ends with "The takeaway: ..." because the night-before list is built from those lines.

Each question: (stem, [options A-D], correct index, explanation).
Exam format facts come from the matching practice page (practice_data.py), so they stay in one place.
"""

QBANK = [
    dict(
        path="cmfas-m9-question-bank",
        practice="cmfas-m9-practice-questions",
        short="CMFAS M9",
        title="Is There a CMFAS M9 Question Bank? 10 Exam-Level Questions for the Night Before (2026)",
        h1="Is there a CMFAS M9 question bank?",
        desc=("No legitimate M9 question bank exists. Here is what to practise the night before instead: 10 original, exam-level "
              "CMFAS M9 questions on ILP units, nominations, needs analysis and riders, with full working."),
        tests=["ILP unit maths: allocation rate, offer vs bid price, what a policy is worth if surrendered early",
               "Nominations: trust vs revocable, who can be named, what revokes them",
               "Needs analysis: adding up what a family needs and subtracting what they already have",
               "Product features: convertible term, riders, bonuses, annuities, what happens when premiums stop"],
        questions=[
            ("Mr Lee buys a regular-premium ILP with an annual premium of S$3,600. The first-year allocation rate is 85%, the offer price is S$1.20 "
             "and the bid price is 5% below the offer price. If he surrendered straight after buying, what would his units be worth before any surrender charge?",
             ["S$3,060", "S$2,907", "S$3,420", "S$3,249"], 1,
             "Units bought = S$3,600 × 85% ÷ S$1.20 = 2,550. You sell at the bid price, S$1.20 × 95% = S$1.14, so 2,550 × S$1.14 = S$2,907. "
             "S$3,060 values the units at the offer price, which you never get when selling. S$3,420 applies only the 5% spread and forgets the allocation rate. "
             "The takeaway: an early ILP surrender loses money twice, once on the allocation rate and again on the bid-offer spread."),
            ("Mr Tan made a revocable nomination on his life policy naming his brother. Three years later he signs a valid will that leaves the policy "
             "proceeds to his wife. He dies a year after that. Who receives the policy money?",
             ["His brother, because a nomination always overrides a will", "His wife, because the later will revokes the earlier revocable nomination",
              "It is split equally between his brother and his wife", "His estate, to be shared under intestacy rules"], 1,
             "A revocable nomination is revoked by a later will, so the insurer follows the most recent valid instrument. A trust nomination would be different: a will cannot touch it. "
             "The takeaway: trust nominations survive a later will, revocable nominations do not."),
            ("A policy owner has a trust nomination in favour of his wife and two adult children. He now wants to assign the policy to a bank as security for a loan. What must happen first?",
             ["Nothing; he can assign it because he is the policy owner", "He must tell the insurer in writing, and the assignment takes effect",
              "The trust nomination must be revoked first, which needs the consent the law requires", "The bank must become a trustee of the policy"], 2,
             "A policy under a trust nomination cannot be assigned unless the nomination is revoked, and revoking it needs written consent (from every nominee, or from a trustee who is not the policy owner). "
             "Owning the policy does not let him act alone. "
             "The takeaway: under a trust nomination, surrender, loans, changes and revocation all need consent, and assignment is not possible until the nomination is revoked."),
            ("Two years after buying a 10-year renewable and convertible term policy, a client is diagnosed with diabetes. He now wants whole life cover. What does the conversion option give him?",
             ["Nothing, because the diabetes is a material change he must declare", "Whole life cover, but only after a fresh medical exam",
              "The right to convert to a permanent plan without new evidence of insurability, within the policy's conversion terms", "A refund of the term premiums paid so far"], 2,
             "The point of the convertible feature is that the insurer cannot ask for new medical evidence when the client converts within the terms. The new premium is usually based on his age at conversion, not on his health. "
             "The takeaway: convertibility protects insurability, not the old premium rate."),
            ("A father owns a policy on his 8-year-old son's life with a payor benefit rider. The father dies. What does the rider do?",
             ["Pays the sum assured on the son's policy straight away", "Waives the future premiums on the son's policy, within the rider's terms",
              "Cancels the son's policy and refunds the premiums", "Transfers the policy to the son's mother, who must keep paying"], 1,
             "A payor benefit protects the payer, not the child: if the payer dies (or suffers another covered event), the insurer waives the remaining premiums so the child's cover carries on. "
             "The tempting answer, paying the sum assured, mixes it up with a claim on the child's life. "
             "The takeaway: payor benefit waives premiums when the payer dies, the child's policy itself keeps running."),
            ("A participating whole life policy shows reversionary bonuses and a terminal bonus on its latest statement. The owner asks which part is not guaranteed until it is paid out.",
             ["The reversionary bonuses", "The terminal bonus", "Both bonuses", "Neither, because both are declared"], 1,
             "Once declared, reversionary bonuses are added to the guaranteed benefits. A terminal bonus is only paid on a claim, maturity or surrender, and the insurer can change it until then. "
             "The takeaway: a terminal bonus shown on a statement is a projection, not money in the bank."),
            ("A family needs S$48,000 a year for 12 years if the breadwinner dies, plus S$300,000 to clear the mortgage. He has S$250,000 of existing life cover and S$80,000 of liquid savings. "
             "Ignoring inflation and interest, how much more life cover does he need?",
             ["S$576,000", "S$246,000", "S$546,000", "S$626,000"], 2,
             "Total need = S$48,000 × 12 + S$300,000 = S$876,000. Existing resources = S$250,000 + S$80,000 = S$330,000. Shortfall = S$546,000. "
             "S$626,000 forgets the savings; S$246,000 forgets the mortgage. "
             "The takeaway: in needs analysis, list every need and every resource before you subtract, because the exam hides one of each."),
            ("A client stops paying premiums on a regular-premium ILP and takes a premium holiday. What happens to the policy during the holiday?",
             ["Cover stops until premiums restart", "Nothing is deducted while no premium is paid",
              "Insurance and policy charges keep being paid by cancelling units, and the policy can lapse if the units run out", "The insurer pays the premiums as an automatic loan"], 2,
             "During a premium holiday the charges do not stop. They are taken by cancelling units, so the account value falls and the policy can lapse when the units run out. "
             "Automatic premium loans belong to traditional policies with cash values, not ILPs. "
             "The takeaway: a premium holiday drains the units, it does not freeze the policy."),
            ("A client buys a life annuity with a 10-year guaranteed payment period and dies after receiving 4 years of payments. What happens?",
             ["Payments stop at death", "The insurer refunds the premium less payments made",
              "Payments continue to his beneficiary for the remaining 6 years", "His beneficiary receives the 6 years of payments as one lump sum by law"], 2,
             "A guaranteed period means payments carry on to the beneficiary until the period ends, here for another 6 years, even though the annuitant has died. "
             "Without the guarantee, a pure life annuity stops at death. "
             "The takeaway: a guaranteed period protects against dying early, at the cost of slightly lower payments."),
            ("A whole life policy has built up a cash value. The owner misses a premium and the grace period ends. The policy has an automatic premium loan provision. What happens?",
             ["The policy lapses immediately", "The insurer pays the premium as a loan against the cash value, and the policy stays in force",
              "The policy becomes paid-up with a lower sum assured", "The cash value is paid out to the owner"], 1,
             "With an automatic premium loan, the insurer advances the overdue premium from the cash value, with interest, and the policy stays in force while there is enough value. "
             "A reduced paid-up policy is a separate non-forfeiture option the owner must choose. "
             "The takeaway: an automatic premium loan keeps the policy alive, but the loan and interest are taken off the payout."),
        ],
        sources=[("LIA: Your Guide to Nomination of Insurance Nominees (2026)", "https://www.lia.org.sg/media/4815/ygtnin-english-2026.pdf")],
    ),
    dict(
        path="cmfas-res5-question-bank",
        practice="cmfas-res5-practice-questions",
        short="CMFAS RES5",
        title="Is There a CMFAS RES5 Question Bank? 10 Exam-Level Questions for the Night Before (2026)",
        h1="Is there a CMFAS RES5 question bank?",
        desc=("No legitimate RES5 question bank exists. Here is what to practise the night before instead: 10 original, exam-level "
              "RES5 questions on accredited investors, CPD, FIDReC, fit and proper and AML, with full answers."),
        tests=["Who may advise and on what: licensed vs exempt financial advisers, the Register of Representatives",
               "Client categories: retail vs accredited investors, and the opt-in rule",
               "Conduct: fit and proper criteria, CPD hours, complaints and FIDReC",
               "Anti-money laundering: suspicious transaction reports and where they go"],
        questions=[
            ("Madam Ong has net personal assets of S$2.6 million, of which S$1.8 million is the net equity in the home she lives in. Her income last year was S$200,000 and her financial assets "
             "net of liabilities are S$700,000. Is she an accredited investor on these figures?",
             ["Yes, because her net personal assets exceed S$2 million", "Yes, because her income exceeds S$150,000",
              "No, because only S$1 million of her home counts, leaving S$1.8 million", "No, because a home can never count towards the test"], 2,
             "Her primary residence can count for at most S$1 million of the S$2 million test, so her countable net personal assets are S$0.8 million + S$1 million = S$1.8 million. "
             "Her income is under S$300,000 and her net financial assets are under S$1 million, so she meets none of the tests. "
             "The takeaway: always cap the home at S$1 million before comparing with S$2 million."),
            ("A client meets the accredited investor criteria. His financial adviser wants to treat him as an accredited investor so he can be offered products not open to retail investors. What must happen first?",
             ["Nothing; meeting the criteria makes him an accredited investor automatically", "The adviser must notify MAS",
              "He must be told in writing what it means and agree to be treated as an accredited investor (opt in)", "He must pass a Customer Knowledge Assessment"], 2,
             "Since 2019 the accredited investor regime is opt-in: the firm must explain the consequences in writing and the client must consent. He can also withdraw that consent later. "
             "The takeaway: qualifying is not enough, the client has to opt in."),
            ("A representative advises on investment products and life policies. How many structured CPD hours must she complete in a calendar year?",
             ["6 hours in total", "16 hours, of which 6 are core", "30 hours, of which 6 are core (ethics, rules and regulations)", "36 hours, of which 12 are core"], 2,
             "Representatives in this category need 6 core hours (ethics or rules and regulations, on accredited courses) plus 24 supplementary hours, 30 in all. "
             "16 hours is the total for representatives who only handle MRTA or group term life. "
             "The takeaway: 6 core hours is the same for everyone, the supplementary hours depend on what you advise on."),
            ("Which of these is NOT one of the fit and proper criteria MAS expects representatives to meet?",
             ["Honesty, integrity and reputation", "Competence and capability", "Financial soundness", "A minimum record of sales in the past year"], 3,
             "MAS's fit and proper criteria cover integrity, competence and financial soundness. Sales volume is not a fit and proper test; under the balanced scorecard, chasing sales over conduct counts against a representative. "
             "The takeaway: fit and proper is about who you are, not how much you sell."),
            ("A client is unhappy with how his adviser handled a policy switch and goes straight to FIDReC without first complaining to the adviser's firm. What will happen?",
             ["FIDReC will adjudicate straight away", "FIDReC will ask him to raise the complaint with the financial institution first",
              "FIDReC will pass the case to MAS", "FIDReC will reject the claim permanently"], 1,
             "FIDReC is the next step after the financial institution has had a chance to resolve the complaint. He must first complain to the firm and get its final reply. "
             "The takeaway: the firm first, then FIDReC."),
            ("The firm sends the client its final reply rejecting his complaint. Within what time must he approach FIDReC so it can help him?",
             ["14 days", "30 days", "3 months", "6 months"], 3,
             "He has 6 months from receiving the financial institution's final reply to bring the dispute to FIDReC. "
             "The takeaway: the 6-month clock starts from the firm's final reply, not from the original problem."),
            ("Which of these may give financial advice in Singapore without holding a financial adviser's licence, as an exempt financial adviser?",
             ["A tax agent", "A bank licensed under the Banking Act", "A property agency", "A sole-proprietor financial blogger"], 1,
             "Banks, licensed insurers and certain other licensed financial institutions are exempt financial advisers: they can advise without a separate FA licence, but their representatives must still meet the rules. "
             "The takeaway: exempt means exempt from holding the licence, not exempt from the rules."),
            ("A firm has lodged the notification to appoint a new representative and certified that he is fit and proper. When may he start giving advice?",
             ["As soon as the form is submitted", "Once his name has been entered in MAS's public register of representatives",
              "After 14 days, unless MAS objects", "After he completes his first year of CPD"], 1,
             "Only individuals whose names appear on the public register may carry out the regulated activities. Until then he must not advise clients. "
             "The takeaway: no name on the register, no advice."),
            ("A representative suspects that a client's large single-premium payment is linked to money laundering. To whom is a suspicious transaction report made?",
             ["The Monetary Authority of Singapore", "The Suspicious Transaction Reporting Office (STRO) of the Commercial Affairs Department",
              "FIDReC", "The client's bank"], 1,
             "Suspicious transaction reports go to STRO, part of the Commercial Affairs Department of the Singapore Police Force, usually through the firm's compliance officer. "
             "MAS supervises firms' AML controls but does not receive the reports. "
             "The takeaway: STRO receives the report, MAS checks that firms have proper controls."),
            ("A client's accredited investor status was confirmed last year. He now tells his adviser he no longer wants to be treated as an accredited investor. What happens?",
             ["He cannot change it for 3 years", "He can withdraw his consent, and the firm must then stop treating him as an accredited investor",
              "He must ask MAS to remove his status", "He must sell all products bought as an accredited investor"], 1,
             "Consent to be treated as an accredited investor can be withdrawn at any time. After a short notice period, the firm must stop treating him as an accredited investor and give him the protections of a retail investor. "
             "The takeaway: opting in is voluntary, and so is opting out."),
        ],
        sources=[("MAS FAQs on the definition of accredited investor and the opt-in process", "https://www.mas.gov.sg/-/media/MAS/Regulations-and-Financial-Stability/Regulations-Guidance-and-Licensing/Securities-Futures-and-Fund-Management/IID-FAQs/FAQs-on-the-Definition-of-Accredited-Investor-and-Opt-In-Process_4-Feb-2019.pdf"),
                 ("IBF: CPD requirements for appointed representatives of financial advisers", "https://www.ibf.org.sg/home/for-individuals/cpd-requirements/faa-cpd"),
                 ("MAS FAQs on minimum entry and examination requirements (fit and proper: integrity, competence, financial soundness)", "https://www.mas.gov.sg/-/media/MAS/Regulations-and-Financial-Stability/Regulations-Guidance-and-Licensing/Financial-Advisers/FAQ/FAQs-on-Minimum-Entry-and-Examination-Requirements-for-Representatives-of-Licensed-Financial-Adviser.pdf"),
                 ("MoneySense: resolving a dispute with a financial institution (FIDReC within 6 months)", "https://www.moneysense.gov.sg/resolving-a-dispute-with-a-financial-institution/"),
                 ("MAS: appointing a representative for licensed or exempt financial advisers", "https://www.mas.gov.sg/regulation/capital-markets/appointing-a-representative-for-licensed-fas-or-exempt-fas"),
                 ("MAS Notice FAA-N06 on prevention of money laundering (financial advisers)", "https://www.mas.gov.sg/regulation/notices/notice-faa-n06")],
    ),
    dict(
        path="sci-pgi-question-bank",
        practice="sci-pgi-practice-questions",
        short="SCI PGI",
        title="Is There an SCI PGI Question Bank? 10 Exam-Level Questions for the Night Before (2026)",
        h1="Is there an SCI PGI question bank?",
        desc=("No legitimate PGI question bank exists. Here is what to practise the night before instead: 10 original, exam-level "
              "Personal General Insurance questions on motor claims, home contents, maid insurance and travel, with full working."),
        tests=["Motor: what each cover pays, the Motor Claims Framework, excesses",
               "Home: average, excess, contribution between two policies, indemnity vs new for old",
               "Maid insurance: MOM's minimum medical and personal accident cover",
               "Principles in a scenario: proximate cause, subrogation, contribution"],
        questions=[
            ("A driver has a minor accident late on Saturday night. There is no visible damage and he does not plan to claim. Under the GIA Motor Claims Framework, by when must he report it to his insurer?",
             ["He doesn't need to, because there is no damage and no claim", "Within 72 hours",
              "Within 24 hours or by the next working day, so by the end of Monday", "Within 7 days"], 2,
             "Every accident must be reported within 24 hours or by the next working day, however minor and even if no one claims. For a Saturday-night accident the next working day is Monday. "
             "The takeaway: report every accident, claim or no claim."),
            ("A migrant domestic worker's covered hospital bill is S$35,000. Her employer's medical insurance meets only MOM's minimum requirements for policies starting on or after 1 July 2023. How much does the employer pay?",
             ["S$0", "S$8,750", "S$5,000", "S$20,000"], 2,
             "The insurer pays the first S$15,000 in full. Above that, the insurer pays 75% and the employer 25%: 25% × S$20,000 = S$5,000. "
             "S$8,750 applies 25% to the whole bill. "
             "The takeaway: the 25% co-payment only applies to the part of the bill above S$15,000."),
            ("A storm tears tiles off a house roof. An hour later rain pours through the gap and ruins a sofa. The home policy covers storm damage and has no relevant exclusion. Is the sofa covered?",
             ["No, because rain is not a storm", "No, because the sofa is contents, not building",
              "Yes, because the storm is the proximate cause of the damage", "Only if the rain was heavier than normal"], 2,
             "Proximate cause is the dominant, effective cause in an unbroken chain of events. The storm started the chain and the rain damage followed directly from it, so the loss is storm damage. "
             "The takeaway: look for the cause that set the chain going, not the last thing that touched the item."),
            ("Home contents are insured with Insurer A for S$40,000 and Insurer B for S$60,000. Both policies cover the loss on the same terms and have a contribution clause. A burglary causes a S$15,000 loss. How much does Insurer A pay?",
             ["S$15,000", "S$7,500", "S$6,000", "S$9,000"], 2,
             "Under rateable proportion, each insurer pays in proportion to its sum insured: S$15,000 × 40,000 ÷ 100,000 = S$6,000 (and B pays S$9,000). "
             "S$7,500 splits it equally, which is not how contribution works when the sums insured differ. "
             "The takeaway: contribution stops you collecting twice, and the split follows the sums insured."),
            ("Contents worth S$80,000 are insured for S$60,000 under a policy with an average clause and a S$500 excess. The policy applies average first and then the excess. A fire causes a S$12,000 loss. How much is paid?",
             ["S$11,500", "S$9,000", "S$8,500", "S$8,625"], 2,
             "Average: S$12,000 × 60,000 ÷ 80,000 = S$9,000. Then the excess: S$9,000 − S$500 = S$8,500. S$8,625 takes the excess off first. "
             "The takeaway: read which comes first, average or excess, because the order changes the answer."),
            ("On day 3 of a 10-day trip, a traveller falls ill, is advised by a doctor to stop travelling and flies home early. Which travel benefit pays for the unused parts of the trip?",
             ["Trip cancellation", "Trip curtailment", "Travel delay", "Personal liability"], 1,
             "Cancellation applies before you leave. Cutting a trip short after it has started is curtailment. "
             "The takeaway: cancellation is before departure, curtailment is after."),
            ("A car policy covers any authorised driver but adds an extra excess for drivers under 25. The owner's 22-year-old son, who is not named on the policy, drives with permission and damages the car. What happens to the own-damage claim?",
             ["It is rejected because he is not named", "It is paid with no excess",
              "It is paid, less the normal excess plus the young-driver excess", "It is paid only if the son is found not at fault"], 2,
             "He is an authorised driver, so the policy responds, but the extra excess in the policy terms applies on top of the standard one. "
             "The takeaway: an extra excess reduces a claim, it doesn't cancel it."),
            ("A neighbour's renovation contractor cracks a pipe, flooding a flat. The flat owner's insurer pays her claim and then takes action against the contractor to recover what it paid. Which principle is this?",
             ["Contribution", "Subrogation", "Average", "Utmost good faith"], 1,
             "Subrogation lets the insurer, after paying, step into the insured's shoes and recover from the party who caused the loss. Contribution is about sharing a loss between two insurers of the same risk. "
             "The takeaway: subrogation goes after the wrongdoer, contribution goes after the other insurer."),
            ("A 5-year-old television is stolen. The home contents policy pays on an indemnity basis, not new for old. What is paid?",
             ["The price of a new equivalent TV", "What the owner originally paid",
              "The cost of a new equivalent TV less a deduction for wear, tear and depreciation", "Nothing, because electronics are excluded"], 2,
             "Indemnity puts the insured back where they were just before the loss, so a deduction is made for age and wear. New for old pays the full replacement cost. "
             "The takeaway: indemnity means no better off than before the loss."),
            ("A man with a personal accident policy collapses and dies of a heart attack while jogging. There was no fall, collision or other external event. Does the accidental death benefit pay?",
             ["Yes, because he died while exercising", "Yes, because the death was sudden",
              "No, because death from an illness is not accidental bodily injury", "Only if he had declared his heart condition"], 2,
             "Personal accident cover pays for bodily injury caused solely by accidental, violent, external and visible means. A heart attack is an illness, not an accident, however suddenly it happens. "
             "The takeaway: sudden is not the same as accidental."),
        ],
        sources=[("GIA: Motor Claims Framework", "https://gia.org.sg/motor-insurance/22-premium-renewal-of-policy/348-motor-claims-framewor"),
                 ("MOM: insurance requirements for migrant domestic workers", "https://www.mom.gov.sg/passes-and-permits/work-permit-for-foreign-domestic-worker/eligibility-and-requirements/insurance-requirements")],
    ),
    dict(
        path="sci-comgi-question-bank",
        practice="sci-comgi-practice-questions",
        short="SCI ComGI",
        title="Is There an SCI ComGI Question Bank? 10 Exam-Level Questions for the Night Before (2026)",
        h1="Is there an SCI ComGI question bank?",
        desc=("No legitimate ComGI question bank exists. Here is what to practise the night before instead: 10 original, exam-level "
              "Commercial General Insurance questions on business interruption, marine cargo, liability and engineering covers, with full working."),
        tests=["Business interruption: gross profit, increased cost of working, the indemnity period",
               "Marine: Institute Cargo Clauses, general average",
               "Liability: public vs products liability, D&O, contractors' all risks",
               "Property and crime: fire policy perils, burglary, money and fidelity"],
        questions=[
            ("After a fire, a shop's turnover during the indemnity period falls by S$400,000. Its rate of gross profit is 35%. It also spent S$30,000 on temporary premises, which saved S$100,000 of turnover. How much does the business interruption policy pay?",
             ["S$140,000", "S$175,000", "S$170,000", "S$430,000"], 2,
             "Loss of gross profit = 35% × S$400,000 = S$140,000. Increased cost of working is paid up to the gross profit it saved (35% × S$100,000 = S$35,000), so the full S$30,000 is paid. Total S$170,000. "
             "S$175,000 pays the economic limit instead of the actual cost. "
             "The takeaway: increased cost of working is capped at the gross profit it saves, and you pay the actual cost if it is lower."),
            ("A ship worth S$3 million carries cargo worth S$1.5 million. To save the voyage, the master incurs S$180,000 of general average expenses. How much does the cargo owner contribute?",
             ["S$90,000", "S$60,000", "S$120,000", "S$180,000"], 1,
             "General average is shared in proportion to the values saved: S$180,000 × 1.5 ÷ 4.5 = S$60,000 (the shipowner pays S$120,000). "
             "S$90,000 splits it equally. "
             "The takeaway: everyone who benefits from the sacrifice shares it, in proportion to value."),
            ("Goods insured on Institute Cargo Clauses (A) are discharged from the ocean vessel at the final port and left in the port area. Before reaching the consignee's warehouse they are damaged on day 70 after discharge. No extension was agreed. Are they covered?",
             ["Yes, because ICC (A) covers all risks", "Yes, until the goods reach the final warehouse however long it takes",
              "No, because cover ended 60 days after discharge from the vessel", "No, because ICC (A) ends at the port"], 2,
             "Under the transit clause, cover ends at whichever comes first: delivery to the final warehouse, storage outside the ordinary course of transit, or 60 days after discharge from the ocean vessel at the final port. "
             "The takeaway: 'all risks' is about the perils, the transit clause decides how long cover lasts."),
            ("During opening hours, a customer walks into a jewellery shop and slips a ring into her pocket. There is no forced entry. Will a standard burglary policy pay?",
             ["Yes, because it is theft from the premises", "Yes, if the police are told within 24 hours",
              "No, because burglary cover needs forcible and violent entry or exit", "No, because jewellery is never covered"], 2,
             "A standard burglary policy covers theft involving forcible and violent entry to or exit from the premises. Shoplifting during opening hours is not burglary. "
             "The takeaway: no forced entry or exit, no burglary claim."),
            ("A company is insolvent and cannot indemnify its directors, who are being sued for wrongful acts. Which part of a directors' and officers' (D&O) policy responds?",
             ["Side A, which pays the directors directly when the company cannot", "Side B, which reimburses the company",
              "Side C, which covers the company's own securities claims", "None, because insolvency is excluded"], 0,
             "Side A covers directors personally when the company cannot or may not indemnify them. Side B reimburses the company when it has indemnified them. "
             "The takeaway: Side A protects the director when the company can't."),
            ("While building an office block, a contractor's crane swings and damages the building next door. The contractor has a contractors' all risks (CAR) policy. Which section responds?",
             ["Section I, material damage to the works", "Section II, third-party liability",
              "Neither, because crane damage is excluded", "Both sections share the loss equally"], 1,
             "Section I covers damage to the contract works themselves. Damage to someone else's property is third-party liability, which is Section II. "
             "The takeaway: your own works are Section I, other people's property is Section II."),
            ("An employee carrying the day's takings to the bank is robbed on the way. Which policy is designed for this loss?",
             ["Fidelity guarantee", "Money insurance", "Public liability", "Burglary"], 1,
             "Money insurance covers cash in transit and cash on the premises. Fidelity guarantee covers dishonesty by employees, which this is not. "
             "The takeaway: theft by outsiders is money insurance, theft by your own staff is fidelity guarantee."),
            ("A warehouse insured under a standard fire policy is damaged by flood water after heavy rain. The policy has no extensions. Is the flood damage covered?",
             ["Yes, a fire policy covers all damage to the building", "Yes, because flood follows a storm",
              "No, flood needs to be added as an extension (special perils)", "Only the stock is covered"], 2,
             "A standard fire policy covers fire, lightning and limited explosion risks. Flood, windstorm and similar perils need to be added as extensions. "
             "The takeaway: a fire policy is narrow until you add the perils you need."),
            ("A food manufacturer's packaged snacks make customers ill in their own homes. They sue the manufacturer. Which liability cover responds?",
             ["Public liability", "Products liability", "Employer's liability", "Professional indemnity"], 1,
             "Injury caused by a product after it has left the insured's premises falls under products liability. Public liability covers injury from the insured's premises or activities. "
             "The takeaway: on your premises is public liability, after the product leaves is products liability."),
            ("A fire hits a factory on the last day of the period of insurance. Its business interruption cover has a 12-month indemnity period, and profits are affected for 9 months. How long are losses covered?",
             ["Only for the last day of the policy", "For 9 months, because the indemnity period runs from the date of the damage",
              "For 12 months, whatever the actual loss", "Only if the policy is renewed"], 1,
             "The indemnity period starts on the date of the damage and lasts up to the period chosen, regardless of when the period of insurance ends. The insured recovers the 9 months of actual loss. "
             "The takeaway: the period of insurance is when the damage must happen, the indemnity period is how long the losses are paid."),
        ],
        sources=[("Institute Cargo Clauses (A) 1/1/09, Clause 8 (Transit Clause)", "https://www.acerislaw.com/wp-content/uploads/2020/06/Cargo-Clauses-A.pdf")],
    ),
]

# Spread the correct answers across A-D so the letter gives nothing away (the questions above were
# written with the right answer wherever it fell). Each page uses its own fixed pattern; the other
# options keep their order.
_PATTERNS = ["ADBCDABCAD", "BACDABDCAD", "DABCBDACBA", "ACDBADCBDA"]

def _spread(qs, pattern):
    out = []
    for (stem, opts, ok, expl), letter in zip(qs, pattern):
        rest = [o for i, o in enumerate(opts) if i != ok]
        tgt = "ABCD".index(letter)
        rest.insert(tgt, opts[ok])
        out.append((stem, rest, tgt, expl))
    return out

for _qb, _pat in zip(QBANK, _PATTERNS):
    _qb["questions"] = _spread(_qb["questions"], _pat)
