"""Synthetic PharmEasy-style medicine orders (fixed seed) and both policies' outcomes for the delayed ones.

SYNTHETIC: not PharmEasy data. Shaped to public facts in RESEARCH.md: PharmEasy is a marketplace that fulfils
through third-party retail pharmacies (Q1 FY27 investor presentation), so stock truth sits with the partner; the
app shows a same-day or next-day slot on every product page (teardown screens 08, 14, 20, 34). Stockout,
restock and price ranges are my assumptions.

Writes data/partners.csv, data/orders.csv, data/outcomes.csv and app/data.js (the rows the prototype filters).
"""
import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path

from simulate import REPEAT_BASE, outcome

SEED = 42
ROOT = Path(__file__).parent
DATA = ROOT / "data"
START = date(2026, 9, 1)
DAYS = 56
CITIES = {"Mumbai": 0.22, "Delhi": 0.20, "Bengaluru": 0.18, "Hyderabad": 0.14, "Kolkata": 0.14, "Lucknow": 0.12}
PARTNERS_PER_CITY = 10
# restock after a stockout: days late -> weight; None = the partner cannot restock within the week
RESTOCK = {1: 0.30, 2: 0.22, 3: 0.15, 4: 0.10, 5: 0.07, 6: 0.04, None: 0.12}
RX_CHECK_DELAY = 0.025   # prescription orders held one day by the pharmacist check (teardown screen 35)


def make_partners(rng, fill_range=(0.93, 0.995)):
    out = []
    for city in CITIES:
        lo, hi = fill_range
        if city == "Lucknow":            # assumption: a thinner partner network outside the big metros
            lo, hi = lo - 0.03, hi - 0.01
        for n in range(PARTNERS_PER_CITY):
            out.append({"partner_id": f"{city[:3].upper()}-P{n + 1:02d}", "city": city,
                        "stock_fill": round(rng.uniform(lo, hi), 3)})
    return out


def make_orders(n, rng, partners, max_items=4, restock=RESTOCK):
    by_city = {c: [p for p in partners if p["city"] == c] for c in CITIES}
    orders = []
    for i in range(1, n + 1):
        city = rng.choices(list(CITIES), weights=list(CITIES.values()))[0]
        p = rng.choice(by_city[city])
        chronic = rng.random() < 0.55
        n_items = rng.choices(range(1, max_items + 1), weights=[0.35, 0.30, 0.20, 0.15][:max_items])[0]
        prices = [round(rng.lognormvariate(5.5, 0.6), 2) for _ in range(n_items)]
        short = [j for j in range(n_items) if rng.random() > p["stock_fill"]]
        k, cause = 0, "none"
        if short:
            cause = "stock"
            k = rng.choices(list(restock), weights=list(restock.values()))[0]
        elif chronic and rng.random() < RX_CHECK_DELAY:
            cause, k = "rx_check", 1
        d = START + timedelta(days=rng.randrange(DAYS))
        orders.append({
            "order_id": 100000 + i, "order_date": d.isoformat(), "city": city, "partner_id": p["partner_id"],
            "pin_code": f"{city[:3].upper()}-{rng.randrange(1, 41):03d}", "is_chronic": chronic,
            "n_items": n_items, "order_value": round(sum(prices), 2),
            "missing_items": len(short), "missing_value": round(sum(prices[j] for j in short), 2),
            "cause": cause, "delay_days": k, "promised_date": (d + timedelta(days=1)).isoformat(),
        })
    return orders


def outcomes(orders, rng):
    rows = []
    for o in orders:
        if o["cause"] == "none":
            continue
        for policy in ("rolling", "honest"):
            rows.append({"order_id": o["order_id"], "policy": policy, **outcome(o, policy, rng),
                         "base_repeat_prob": REPEAT_BASE[o["is_chronic"]]})
    return rows


def _write(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def generate(rows: int = 20000) -> Path:
    rng = random.Random(SEED)
    DATA.mkdir(exist_ok=True)
    partners = make_partners(rng)
    orders = make_orders(rows, rng, partners)
    res = outcomes(orders, rng)
    _write(DATA / "partners.csv", partners)
    _write(DATA / "orders.csv", [{**o, "delay_days": "" if o["delay_days"] is None else o["delay_days"]} for o in orders])
    _write(DATA / "outcomes.csv", res)
    _write_app(orders, res)
    return DATA / "orders.csv"


def _write_app(orders, res):
    """The delayed orders with both outcomes, compact, for the prototype's filters (numbers stay from this run)."""
    by_id = {o["order_id"]: o for o in orders}
    pair = {}
    for r in res:
        pair.setdefault(r["order_id"], {})[r["policy"]] = r
    keys = ("outcome", "contacts", "refund_inr", "days_hanging", "repeat_prob")
    rows = []
    for oid, pol in pair.items():
        o = by_id[oid]
        rows.append([oid, o["city"], int(o["is_chronic"]), o["cause"], o["n_items"], o["order_value"],
                     -1 if o["delay_days"] is None else o["delay_days"], REPEAT_BASE[o["is_chronic"]],
                     *[pol["rolling"][k] for k in keys], *[pol["honest"][k] for k in keys]])
    volume = {}
    for o in orders:
        key = f'{o["city"]}|{int(o["is_chronic"])}'
        volume[key] = volume.get(key, 0) + 1
    # the customer in the phone: a chronic two-item order, one item out of stock, restock in 3 days
    ex = next(o for o in orders if o["cause"] == "stock" and o["is_chronic"] and o["n_items"] == 2
              and o["missing_items"] == 1 and o["delay_days"] == 3)
    (ROOT / "app" / "data.js").write_text(
        "// Written by generate_dataset.py (fixed seed). Synthetic, not PharmEasy data.\n"
        "// ROWS: [order_id, city, chronic, cause, n_items, order_value, delay_days(-1 = no restock), base_repeat,\n"
        "//        rolling: outcome, contacts, refund, days_hanging, repeat_prob, honest: the same five]\n"
        f"const ROWS = {json.dumps(rows, separators=(',', ':'))};\n"
        f"const VOLUME = {json.dumps(volume)};\n"
        f"const EXAMPLE = {json.dumps(ex)};\n")


if __name__ == "__main__":
    print(f"wrote {generate()}")
