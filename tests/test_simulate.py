"""The three test scenarios from PLAN.md, plus the refund rules (refunds are money, so they get a test)."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from generate_dataset import make_orders, make_partners, outcomes  # noqa: E402
from simulate import outcome  # noqa: E402


def _run(n=4000, fill_range=(0.93, 0.995), max_items=4, restock=None):
    rng = random.Random(7)
    partners = make_partners(rng, fill_range)
    kw = {"restock": restock} if restock else {}
    orders = make_orders(n, rng, partners, max_items=max_items, **kw)
    res = outcomes(orders, rng)
    by = {p: [r for r in res if r["policy"] == p] for p in ("rolling", "honest")}
    return orders, by


def _total(rows, key):
    return sum(r[key] for r in rows)


def test_no_stock_problems_means_nothing_to_fix():
    # fill at or above 1 for every partner (Lucknow's range is shifted down by 0.03), so no line is ever short
    orders, by = _run(fill_range=(1.03, 1.03))
    assert all(o["cause"] != "stock" for o in orders)
    # only prescription-check delays remain: the fix gives a new date and refunds nothing
    assert _total(by["honest"], "refund_inr") == 0
    assert _total(by["honest"], "contacts") < _total(by["rolling"], "contacts")


def test_single_item_no_restock_date():
    orders, by = _run(max_items=1, restock={None: 1.0})
    stock = {o["order_id"] for o in orders if o["cause"] == "stock"}
    roll = [r for r in by["rolling"] if r["order_id"] in stock]
    hon = [r for r in by["honest"] if r["order_id"] in stock]
    assert stock and not any(r["outcome"] == "partial" for r in hon)       # nothing to ship
    assert _total(hon, "refund_inr") >= _total(roll, "refund_inr") * 0.99  # every order ends refunded either way
    assert _total(hon, "contacts") < _total(roll, "contacts")
    assert _total(hon, "days_hanging") < _total(roll, "days_hanging")


def test_next_day_restock_gap_shrinks_but_fix_still_wins():
    _, short = _run(restock={1: 1.0})
    _, normal = _run()
    gap = lambda by: _total(by["rolling"], "contacts") / len(by["rolling"]) - _total(by["honest"], "contacts") / len(by["honest"])
    assert 0 < gap(short) < gap(normal)


def test_refunds_match_what_was_not_delivered():
    o = {"cause": "stock", "delay_days": 4, "n_items": 2, "missing_items": 1, "missing_value": 210.0,
         "order_value": 600.0, "is_chronic": True}
    seen = set()
    for seed in range(300):
        r = outcome(o, "honest", random.Random(seed))
        seen.add(r["outcome"])
        expected = {"partial": 210.0, "waited": 0.0, "cancelled": 600.0}[r["outcome"]]
        assert r["refund_inr"] == expected
    assert seen == {"partial", "waited", "cancelled"}
    for seed in range(300):
        r = outcome(o, "rolling", random.Random(seed))
        assert r["refund_inr"] == (600.0 if "cancelled" in r["outcome"] else 0.0)
