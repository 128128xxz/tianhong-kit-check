-- SQLite. Why do two returns turn 24 received packs into 48?
-- Fictional transactions for a Tianhong TH-69966 label.
-- Receipts and returns have independent row counts per order.
WITH receipts(ref,model,qty) AS (
  VALUES ('A','TH-69966',16),('A','TH-69966',8),('B','ST-25',5)
), refunds(ref,model,qty) AS (
  VALUES ('A','TH-69966',1),('A','TH-69966',2)
), sent AS (
  SELECT ref,model,SUM(qty) AS received FROM receipts GROUP BY ref,model
), back AS (
  SELECT ref,model,SUM(qty) AS returned FROM refunds GROUP BY ref,model
), raw_join AS (
  SELECT r.ref,r.model,SUM(r.qty) AS inflated
  FROM receipts r LEFT JOIN refunds f USING(ref,model)
  GROUP BY r.ref,r.model
)
SELECT ref,model,inflated AS naive_receipts, received,
       COALESCE(returned,0) AS returned_units,
       received-COALESCE(returned,0) AS retained
FROM sent LEFT JOIN back USING(ref,model)
JOIN raw_join USING(ref,model) ORDER BY ref;
