SELECT COUNT(*), SUM(cents) FROM sales
WHERE tenant = :tenant
  AND placed_at >= :day AND placed_at < date(:day, '+1 day');
