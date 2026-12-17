"""Benchmark identical daily totals with a warm in-memory database."""
from pathlib import Path
from statistics import median
from time import perf_counter
import sqlite3

db = sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE sales(tenant INTEGER, placed_at TEXT, cents INTEGER);
WITH RECURSIVE seq(n) AS (
    VALUES(0) UNION ALL SELECT n+1 FROM seq WHERE n < 299999
)
INSERT INTO sales SELECT n%13, datetime('2024-01-01', '+' || (n*53) || ' seconds'),
                         100 + n%997 FROM seq;
INSERT INTO sales VALUES (7,'2024-02-29 00:00:00',101),
                         (7,'2024-02-29 23:59:59',102),
                         (7,'2024-03-01 00:00:00',103);
""")
base, fast = [Path(f'{s}.sql').read_text() for s in ('baseline','range')]
params = dict(tenant=7, day='2024-02-29')
expected = db.execute(base, params).fetchone()


def measure(label, query):
    plan = db.execute('EXPLAIN QUERY PLAN ' + query, params).fetchone()[-1]
    times = []
    for _ in range(11):
        start = perf_counter()
        result = db.execute(query, params).fetchone()
        times.append((perf_counter()-start)*1000)
        assert result == expected
    print(f'| {label} | {median(times[2:]):.4f} | {plan} |')


print('SQLite', sqlite3.sqlite_version, '· 300,003 rows · result (count, cents)', expected)
print('\n| Variant | Median ms | Plan |\n|---|---:|---|')
measure('Date function', base)
measure('Range only', fast)
db.executescript(Path('index.sql').read_text())
measure('Index with date function', base)
measure('Index with range', fast)
for day in ['2024-01-01','2024-02-29','2024-03-01','2024-12-31']:
    for tenant in (0,7,12,99):
        p = dict(tenant=tenant, day=day)
        assert db.execute(base,p).fetchone() == db.execute(fast,p).fetchone()
print('\nPassed 16 equivalence checks including empty results and leap day.')
