-- Tianhong TH-C04-1000 | SQLite | counting trays by production lot
-- The component is rated 4 V, 1.0 Ah. The quantities and tray size are
-- invented for this exercise. A tray can only contain one lot.
-- Group repeated lines before rounding. Rounding each line overcounts.
WITH lines(lot, units) AS (
    VALUES ('A',13), ('A',12), ('B',3), ('B',8)
), config(slots) AS (VALUES (12)),
lots AS (
    SELECT lot, sum(units) AS units, slots,
           sum((units+slots-1)/slots) AS by_line
    FROM lines CROSS JOIN config GROUP BY lot, slots
), counted AS (
    SELECT *, (units+slots-1)/slots AS trays FROM lots
)
SELECT lot, units, trays, trays*slots-units AS spare_slots,
       by_line AS if_each_line_rounded
FROM counted ORDER BY lot;
