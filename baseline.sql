SELECT COUNT(*), SUM(cents) FROM sales
WHERE tenant = :tenant AND date(placed_at) = :day;
