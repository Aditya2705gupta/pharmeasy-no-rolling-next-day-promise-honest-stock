-- Every query starts with "-- name: <query_name>". helpers.py runs them by name.
-- Postgres (Neon). Tables: partners, orders, outcomes (synthetic). Policies: rolling = today, honest = the fix.

-- name: promise_kept_by_city
SELECT city,
       COUNT(*) AS orders,
       ROUND(100.0 * AVG((cause = 'none')::int), 1) AS pct_dispatched_by_first_promise,
       SUM((cause <> 'none')::int) AS delayed_orders
FROM orders
GROUP BY ROLLUP (city)
ORDER BY city NULLS LAST;

-- name: delay_causes
SELECT cause,
       COALESCE(delay_days::int::text, 'no restock date') AS days_late,
       COUNT(*) AS orders,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_delayed
FROM orders
WHERE cause <> 'none'
GROUP BY cause, delay_days
ORDER BY cause, delay_days NULLS LAST;

-- name: policy_compare
WITH n AS (SELECT COUNT(*) AS all_orders FROM orders),
p AS (
  SELECT r.policy,
         COUNT(*) AS delayed_orders,
         SUM(r.contacts) AS contacts,
         SUM((r.outcome IN ('cancelled', 'auto_cancelled'))::int) AS full_cancels,
         SUM((r.outcome = 'cancelled' AND r.days_hanging <= 1)::int) AS day1_cancels,
         SUM(r.refund_inr) AS refund_inr,
         AVG(r.days_hanging) AS days_hanging,
         SUM((r.base_repeat_prob - r.repeat_prob) * o.order_value) AS lost_repeat_inr
  FROM outcomes r JOIN orders o USING (order_id)
  GROUP BY r.policy
)
SELECT policy, delayed_orders,
       ROUND(100.0 * contacts / delayed_orders, 1) AS contacts_per_100_delayed,
       ROUND(100.0 * full_cancels / delayed_orders, 1) AS pct_full_cancel,
       ROUND(100.0 * day1_cancels / delayed_orders, 1) AS pct_cancel_on_day_1,
       ROUND(1000 * refund_inr / all_orders) AS refund_inr_per_1000_orders,
       ROUND(days_hanging::numeric, 2) AS avg_days_left_hanging,
       ROUND(1000 * lost_repeat_inr / all_orders) AS lost_repeat_inr_per_1000_orders
FROM p, n
ORDER BY policy DESC;

-- name: honest_choices
WITH h AS (
  SELECT o.cause, r.outcome,
         CASE WHEN o.delay_days IS NULL THEN 'no date yet'
              WHEN o.delay_days <= 2 THEN '1-2 days late' ELSE '3-6 days late' END AS new_date
  FROM outcomes r JOIN orders o USING (order_id)
  WHERE r.policy = 'honest'
)
SELECT cause, new_date, outcome,
       COUNT(*) AS orders,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY cause, new_date), 1) AS pct_of_group
FROM h
GROUP BY cause, new_date, outcome
ORDER BY cause, new_date, orders DESC;

-- name: miss_rate_by_partner_band
WITH banded AS (
  SELECT partner_id, stock_fill, NTILE(4) OVER (ORDER BY stock_fill) AS band FROM partners
)
SELECT b.band AS stock_band,
       ROUND(MIN(b.stock_fill)::numeric, 3) AS fill_from,
       ROUND(MAX(b.stock_fill)::numeric, 3) AS fill_to,
       COUNT(o.order_id) AS orders,
       ROUND(100.0 * AVG((o.cause = 'stock')::int), 1) AS pct_out_of_stock
FROM banded b JOIN orders o USING (partner_id)
GROUP BY b.band
ORDER BY b.band;

-- name: rolling_contacts_by_delay
SELECT COALESCE(o.delay_days::int::text, 'no restock date') AS days_late,
       COUNT(*) AS delayed_orders,
       ROUND(AVG(r.contacts), 2) AS contacts_per_order,
       SUM(SUM(r.contacts)) OVER (ORDER BY o.delay_days NULLS LAST) AS running_contacts
FROM outcomes r JOIN orders o USING (order_id)
WHERE r.policy = 'rolling'
GROUP BY o.delay_days
ORDER BY o.delay_days NULLS LAST;
