-- [FIXME] !AB12CD@2026-12-03-1430 {TICKET=GH-42; STATUS=UNDERSTOOD} $ Join returns duplicates
SELECT o.id, c.name
FROM orders o
JOIN customers c ON c.region = o.region;

-- [REQUIREMENT] !AB12CD@2026-12-03-1431 {TICKET=REQ-7} $ Only active customers
SELECT * FROM customers WHERE active = 1;
