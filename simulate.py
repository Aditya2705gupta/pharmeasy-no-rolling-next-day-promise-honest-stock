"""What happens to one delayed order under each policy, day by day.

rolling: today's app. Every day the order is not dispatched, the date rolls to "tomorrow". The customer may contact
         support or cancel; the platform cancels on day 7 (assumption).
honest:  the fix. When the first promise is missed, the tracking screen and a notification say what is stuck and
         give the partner's restock date (or "no date yet") with three choices: ship what is available and refund
         the rest, wait for the full order, or cancel with a full refund.

Day 0 is the order day, the promise is delivery on day 1. A delay of k days means dispatch on day k, delivery on
day k+1. delay_days None means the partner never restocks within the week.
Every rate below is an assumption (synthetic), not PharmEasy data.
"""
import random

AUTO_CANCEL_DAY = 7
REPEAT_BASE = {True: 0.70, False: 0.30}   # chance of a repeat order in 90 days: chronic refill vs one-off
# rolling
CONTACT_PER_DAY = 0.30                    # +0.10 for chronic patients, who run out of tablets
CANCEL_BASE, CANCEL_PER_DAY = 0.06, 0.03  # +0.04 for chronic patients, who walk to a chemist
# honest
NOTICE_CONTACT = 0.08                     # one contact at most, to ask about the notice


def _rolling(o: dict, rng: random.Random) -> dict:
    k, chronic = o["delay_days"], o["is_chronic"]
    last = AUTO_CANCEL_DAY - 1 if k is None else min(k, AUTO_CANCEL_DAY - 1)
    contacts = 0
    for d in range(1, last + 1):
        if rng.random() < CONTACT_PER_DAY + 0.10 * chronic:
            contacts += 1
        if rng.random() < CANCEL_BASE + CANCEL_PER_DAY * d + 0.04 * chronic:
            return dict(outcome="cancelled", contacts=contacts, refund_inr=o["order_value"],
                        days_hanging=d, days_to_medicine=None, repeat_mult=0.35)
    if k is None or k >= AUTO_CANCEL_DAY:
        contacts += rng.random() < 0.5   # "why was it cancelled?"
        return dict(outcome="auto_cancelled", contacts=contacts, refund_inr=o["order_value"],
                    days_hanging=AUTO_CANCEL_DAY - 1, days_to_medicine=None, repeat_mult=0.30)
    return dict(outcome="delivered_late", contacts=contacts, refund_inr=0.0,
                days_hanging=k, days_to_medicine=k + 1, repeat_mult=max(0.45, 0.85 - 0.08 * k))


def _honest(o: dict, rng: random.Random) -> dict:
    k = o["delay_days"]
    contacts = int(rng.random() < NOTICE_CONTACT)
    if o["cause"] == "rx_check":   # the pharmacist is still checking the prescription: new date, nothing to choose
        return dict(outcome="waited", contacts=contacts, refund_inr=0.0,
                    days_hanging=0, days_to_medicine=k + 1, repeat_mult=0.92)
    known = k is not None and k < AUTO_CANCEL_DAY
    can_partial = o["n_items"] > o["missing_items"]
    if known:
        long = k >= 3
        p_partial = (0.55 if long else 0.35) if can_partial else 0.0
        p_cancel = 0.25 if long else 0.08
    else:  # "no date yet"
        p_partial = 0.65 if can_partial else 0.0
        p_cancel = 0.90 - p_partial if can_partial else 0.85
    r = rng.random()
    if r < p_partial:
        return dict(outcome="partial", contacts=contacts, refund_inr=o["missing_value"],
                    days_hanging=0, days_to_medicine=2, repeat_mult=0.88)
    if r < p_partial + p_cancel:
        return dict(outcome="cancelled", contacts=contacts, refund_inr=o["order_value"],
                    days_hanging=0, days_to_medicine=None, repeat_mult=0.70)
    if known:
        return dict(outcome="waited", contacts=contacts, refund_inr=0.0,
                    days_hanging=0, days_to_medicine=k + 1, repeat_mult=0.90 if k <= 2 else 0.85)
    contacts += rng.random() < 0.3
    return dict(outcome="auto_cancelled", contacts=contacts, refund_inr=o["order_value"],
                days_hanging=AUTO_CANCEL_DAY - 1, days_to_medicine=None, repeat_mult=0.40)


def outcome(o: dict, policy: str, rng: random.Random) -> dict:
    """One delayed order under one policy. Adds repeat_prob (chance of a repeat order within 90 days)."""
    r = (_rolling if policy == "rolling" else _honest)(o, rng)
    r["repeat_prob"] = round(REPEAT_BASE[o["is_chronic"]] * r.pop("repeat_mult"), 4)
    r["refund_inr"] = round(r["refund_inr"], 2)
    return r
