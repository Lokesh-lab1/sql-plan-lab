# Daily sales lookup under load

A reporting API needs the total for one tenant and one UTC day. This experiment isolates the impact of a date predicate and a covering index on 300,003 synthetic sales.

Run **python check.py** with Python 3.12. See [measured results and plans](benchmark.md) from one local run. Every variant gets two warmups and nine timed runs. All results must equal the original count and sum.

## Read the plan

1. [Applying date()](baseline.sql) to each timestamp requires evaluating rows even with a tenant index.
2. [A half-open range](range.sql) includes midnight and excludes the next midnight. Without an index the engine still scans.
3. [A covering index](index.sql) allows equality on tenant, range search on timestamp and direct access to cents. Look for two timestamp bounds in the final plan.

The data uses ISO UTC text. Local business days need timezone-aware boundaries. The benchmark excludes index construction, storage, network and write overhead. Measure those costs before deploying. These are SQLite results and should not be extrapolated to Snowflake.
