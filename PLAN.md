# Plan: no rolling next-day promise

## Who uses it at PharmEasy
- **Customer:** a patient, often on a monthly chronic refill, waiting on an order that has not been dispatched.
- **Inside:** the consumer product manager for order tracking, with pharmacy operations (partner stock) and CX
  (support contacts). They decide whether to replace the rolling "arrives tomorrow" date with an honest status.

## The one question
When an order misses its first promised date because the partner pharmacy is out of stock, does telling the
customer at once (the reason, a real new date or "no date yet", and three choices) cut support contacts and
lost repeat orders enough to justify the extra early refunds?

## Data model (synthetic, fixed seed, labelled synthetic)
- `data/partners.csv`: partner_id, city, stock_fill (share of order lines a partner can fill from shelf).
- `data/orders.csv`: one row per order, 8 weeks from 1 Sep 2026, 6 cities. order_id, order_date, city,
  partner_id, pin_code (synthetic code), is_chronic, n_items, order_value, missing_items, missing_value, cause
  (none, stock, rx_check), delay_days (days late against the first promised date; blank = never restocked),
  promised_date.
- `data/outcomes.csv`: one row per delayed order per policy (`rolling` = today, `honest` = the fix): outcome,
  contacts, refund_inr, days_to_medicine, repeat_prob.
- Calibration from RESEARCH.md: PharmEasy is a marketplace fulfilled by third-party retail pharmacies (so
  stock truth sits with partners), next-day promise shown on every product page (teardown 08, 14, 20, 34).
  Rates of stockout, contact, cancel and repeat are my assumptions, written as constants in `simulate.py`.

## Analysis
- **Python (`simulate.py`):** a day-by-day simulation of each delayed order under both policies. Rolling: each
  day the date rolls to "tomorrow", the customer may contact support or cancel, auto-cancel on day 7. Honest:
  at the missed promise the customer gets the notice and picks ship-available-and-refund-rest, wait, or cancel.
- **SQL (`sql/queries.sql`):** promise kept rate by city; delay causes; the policy comparison (contacts per 100
  delayed orders, cancellations, refund ₹ per 1,000 orders, days to first medicine, lost repeat ₹ per 1,000
  orders); the customer's choices under the fix; miss rate by partner stock band (where a checkout window
  should widen next).

## Prototype screen
One page. Customer view: a PharmEasy-style phone on the order-tracking screen with a "Next day" button and a
"Today's app / With honest status" switch. Today: "Arriving tomorrow" every day for 5 days. Fix: on day 1 the
screen says "1 item is out of stock at the partner pharmacy", gives the new date, and offers the three choices.
Team view: filters (city, chronic or one-off, cause) that recompute the policy comparison from the sample
delayed orders, and "Check the numbers".

## Three test scenarios (different from the main data)
1. **No stock problems** (every partner fills every line): no delayed orders, so both policies give zero
   contacts and zero refunds.
2. **Single-item orders with no restock date:** partial delivery is impossible; the fix cancels early, so its
   refunds are not lower than today's, but contacts and days waited are lower.
3. **Every restock comes the next day:** short delays; the gap between the policies shrinks but the fix still
   has fewer contacts.
Each is a pytest in `tests/test_simulate.py`.

## Headline number
Support contacts per 100 delayed orders, today against the fix (filled in from the run in README).
