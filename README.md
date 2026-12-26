# Stop the rolling next-day date: tell PharmEasy patients what is out of stock on day one

An independent project on **PharmEasy**, built with public information by Aditya Gupta, B.Tech, NSUT.
It is not affiliated with or endorsed by PharmEasy.

**Live prototype:** https://pharmeasy-no-rolling-next-day-promi.vercel.app  |  **Deck:** [report/report.pdf](report/report.pdf)

> Synthetic data, generated to match public facts. Findings are illustrative, not the company's real numbers.

## Problem

When a medicine order is not dispatched, the PharmEasy order screen keeps showing delivery "tomorrow" and
never says why. A Google Play reviewer waited 5 days with the date moving forward every day and no
out-of-stock notice ([Google Play listing](https://play.google.com/store/apps/details?id=com.phonegap.rxpal&hl=en_US)).
PharmEasy B2C is a marketplace that sells through third-party retail pharmacies
([API Holdings Q1 FY27 investor presentation](https://wwipl.com/data/company/report/API-HOLDINGS-LTD-ANNUAL-REPORT-API-Holding-Financials-Q1FY27.pdf)),
so the stock behind each promise sits with a partner, not with PharmEasy. My walk through the Android app
(`research/teardown.md`) found a precise slot on every product page ("Today, 2:00 pm to 3:00 pm") with no stock
signal, and a help section with no topic for a missed date.

## The customer

A patient on a monthly refill, for example blood-pressure and diabetes tablets, who orders on the app instead
of walking to a chemist.

1. **Product page:** sees "Delivery by Today, 2:00 pm to 3:00 pm" (screen 08). Nothing says which pharmacy has it.
2. **Cart:** the same slot for 3 strips (screen 14). Orders.
3. **Day 1:** nothing arrives. The order screen now says tomorrow.
4. **Days 2 to 5:** it says tomorrow again, every day. Tablets are running out.
5. **Help:** "Your shipment arrives within the estimated delivery date shown at checkout" (screen 31). The only
   contact option is chat (screen 32).
6. **Outcome:** cancels and buys at a chemist, and next month's refill may not come back.

> "Ordered medicine and the estimated delivery was shown for the next day. But the medicine never got dispatched
> after 5 days. Every day the system updates to show delivery the next day. If they don't have stock, the app
> should at least notify 'out of stock' and not keep the customer hanging."
> ([Google Play](https://play.google.com/store/apps/details?id=com.phonegap.rxpal&hl=en_US))

> "No easy way to reach support, they have made it a maze to try get help." (11 Dec 2026,
> [Google Play](https://play.google.com/store/apps/details?id=com.phonegap.rxpal&hl=en_US))

It hurts most at step 4: the patient cannot plan, because the app keeps making a promise it has no basis for.

## Findings

All from the synthetic sample (20,000 orders, 8 weeks, 6 cities, 60 partner pharmacies), `sql/queries.sql` on Neon.

1. **89.8% of orders are dispatched by the first promised date**, so 2,032 orders (10.2%) miss it. 88.5% of misses
   are partner stockouts, 11.5% prescription checks. Lucknow is lowest at 87.6%, Hyderabad highest at 94.8%.
2. **Rolling dates create support work.** Under today's policy, delayed orders draw 80.6 support contacts per 100.
   Orders with no restock date average 1.64 contacts each, against 0.37 for one day late (`rolling_contacts_by_delay`).
3. **Honest status cuts contacts to 7.9 per 100 delayed orders** and the average days a customer is left without
   an answer from 2.22 to 0.08.
4. **Fewer full cancellations, more of them early.** Full cancellations fall from 35.3% to 15.5% of delayed orders,
   but cancellations on the first late day rise from 11.3% to 14.2%. This is the trade-off.
5. **Refunds fall too**, from ₹27,917 to ₹22,676 per 1,000 orders, because partial refunds for one missing item
   replace many whole-order cancellations. Expected lost repeat orders fall from ₹17,697 to ₹5,937 per 1,000 orders.
6. **Under the fix, patients mostly take the partial delivery when the wait is long:** 46.9% pick "ship what is
   ready" when restock is 3 to 6 days away, against 29.9% for 1 to 2 days (`honest_choices`).
7. **Stockouts cluster at weak partners:** 14.0% of orders at the quarter of partners with the lowest shelf fill hit a
   stockout, against 3.9% at the strongest quarter (`miss_rate_by_partner_band`).

## Recommendations

1. **Replace the rolling date with a state change on the first missed day.** Owner: consumer product (order
   tracking). Show what is stuck, the partner's restock date or "no date yet", and three choices: ship what is
   ready and refund the rest, wait, or cancel free. Expected impact in this simulation: contacts per 100 delayed
   orders 80.6 to 7.9. Test: A/B by customer, 4 weeks, 90-day repeat tracking.
2. **Send the same notice as a push.** Owner: CX with CLM. The customer should not have to find chat to learn the
   order is late. Test: inside the same A/B, measure contacts started within 24 hours of the miss.
3. **Ask partners for a restock date when they mark a line short.** Owner: pharmacy operations. Without it the
   screen can only say "no date yet". Test: shadow mode first, log the partner date against the real restock date
   for 4 weeks before showing it.
4. **Next: widen the checkout window only for weak partners.** Owner: data science. Partner fill rate alone splits
   stockout risk 14.0% against 3.9% in the sample. Test: shadow-score orders at checkout before changing any slot.

## Product thinking

- **Why this first:** a medicine order is not a parcel. A silent delay can mean missed doses, and a chronic
  patient who gives up takes a monthly refill elsewhere. It is also the first negative review theme in the research.
- **Success metric:** support contacts per 100 delayed orders. **Guardrails:** full cancellation rate of delayed
  orders, and their 90-day repeat-order rate. Orders dispatched by the first promised date (89.8% here) is the
  context metric: the fix does not move it.
- **Smallest version worth shipping:** one status card on the order screen plus one push, for stockouts with a
  single missing line. No checkout changes, no model.
- **Trade-off:** telling the truth on day one gives the patient a clean exit, so day-one cancellations rise (11.3%
  to 14.2%). I accept that because total cancellations, refunds and contacts all fall, and a patient who leaves
  with a clear answer is more likely to come back than one who left angry on day 5.
- **What to test next:** whether a wrong restock date (partner says 2 days, it takes 5) erases the gain. The
  simulation assumes partner dates are right.

## Business questions

- How many orders miss the first promised date, where, and why?
- What does a rolling date cost in support contacts, cancellations, refunds and lost repeat orders?
- Does an honest status with three choices lower those costs, and what does it raise?
- Which partners should get a wider promise at checkout?

## SQL queries

| Query | Purpose | Rows |
|---|---|---|
| `promise_kept_by_city` | % of orders dispatched by the first promised date, by city and total (ROLLUP) | 7 |
| `delay_causes` | delayed orders by cause and days late, share of all delays (window) | 8 |
| `policy_compare` | contacts, cancellations, refunds, days without an answer and lost repeat ₹ for both policies (CTEs) | 2 |
| `honest_choices` | what customers pick under the fix, by how far away the new date is (window partition) | 10 |
| `miss_rate_by_partner_band` | stockout rate by partner shelf-fill quartile (NTILE) | 4 |
| `rolling_contacts_by_delay` | contacts per order and running total by days late under today's policy | 7 |

## Walkthrough

1. Open the prototype. The customer view shows a PharmEasy-style order screen for a two-item monthly refill.
2. Tap **Next day**. The promise is missed: a push says one item is out of stock, the card names it (Metformin
   500 mg), gives the partner's restock date, and offers three choices.
3. Tap **Ship what is ready now**, then **Next day**. Telmisartan arrives a day late instead of three, and the
   Metformin amount is refunded.
4. Switch to **Today's app** and tap **Next day** until the order arrives: the date moves to tomorrow 3 times, a
   "Need help?" button opens a chat bot, and the order arrives 3 days late with no reason.
5. Flip the switch to the **PharmEasy team view**. Change City, Patient or Why it is late: the comparison table and
   the contacts chart recompute from the sample orders. "Check the numbers" links each figure to its SQL and CSV.

The order in the phone is a real row from `data/orders.csv` (a chronic two-item order, one item short, restock in
3 days); the medicine names are illustrative.

## Tested with

`tests/test_simulate.py` runs the three scenarios from PLAN.md on separately generated orders:

1. **No stock problems** (every partner fills every line): no stockouts; only prescription-check delays remain,
   the fix refunds nothing and has fewer contacts than today. Passes.
2. **Single-item orders with no restock date:** no partial deliveries are possible; refunds under the fix are not
   lower than today's (every order ends refunded either way), but contacts and days without an answer are lower.
   Passes.
3. **Every restock the next day:** the contact gap between the policies is smaller than in the main data but still
   in favour of the fix. Passes.

A fourth test checks the refund rules: partial refunds equal the missing item's value, cancellations refund the
whole order, waiting refunds nothing. `tests/test_project.py` checks the data reproduces and every query returns rows
on Neon.

## How I used AI

Claude (Opus) wrote the generator, the day-by-day simulation, the SQL, the prototype and the first drafts of this
README and the deck, from Muse's research and my phone walk-through. I checked by hand that the team view's totals
with no filter match `policy_compare` on Neon (80.6 and 7.9 contacts, ₹27,917 and ₹22,676 refunds), read the cropped
screens for personal details, and checked the refund rules with a test. One correction: the first version of the
"no stock problems" test expected zero refunds under both policies, which was wrong, because today's policy still
lets a patient cancel a prescription-check delay. The test now checks that the fix refunds nothing and has fewer
contacts.

## Decisions

- **Track: product.** The lens is PM; the work is one friction point, a prototype and a light simulation.
- **Synthetic data.** PharmEasy's order and stock data is not public. Volumes are not scaled to the ₹1,334.5 crore
  B2C revenue; I report rates per 100 delayed orders and per 1,000 orders instead, so no total is invented.
- **Same orders under both policies.** Each delayed order is played out once per policy with the same seed, so the
  difference comes from the policy, not from different orders.
- **Auto-cancel on day 7** in both policies. PharmEasy's real rule is not public.
- **Restock dates are assumed accurate.** Called out as the main risk.
- **Font: Inter**, the font the PharmEasy app screens use, with the design master's tokens and a teal accent taken
  from the logo. The logo appears only inside the phone.
- **Medicine names in the phone are illustrative** (Telmisartan matches the product I looked at in the walk-through).
- **No AI variant built.** The checkout-risk model is the next step; this version needs no model.

## Limitations

- Synthetic data: the stockout, contact, cancel, choice and repeat rates are my assumptions, so real numbers will
  differ. The size of the gain depends mostly on the contact and cancel rates under the rolling date.
- The phone walk-through could not show order tracking, because the account had no past orders; the journey after
  checkout comes from the Google Play review in RESEARCH.md.
- Partner restock dates are treated as exact. A wrong date would add contacts back under the fix.
- Repeat orders are expected values from assumed multipliers, not observed behaviour.
- One order screen is mocked; the push, the refund flow and the help topic are not built.

## Reproduce

Needs a Postgres connection string in `.env` as `DATABASE_URL` (a free Neon database works).

```bash
pip install -r requirements.txt
python generate_dataset.py      # writes data/*.csv and app/data.js (fixed seed)
python helpers.py               # loads the CSVs into Postgres and runs every query in sql/queries.sql
python -m pytest -q
```
