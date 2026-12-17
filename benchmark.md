SQLite 3.55.0 · 300,003 rows · result (count, cents) (127, 80982)

| Variant | Median ms | Plan |
|---|---:|---|
| Date function | 11.0380 | SCAN sales |
| Range only | 11.4811 | SCAN sales |
| Index with date function | 2.7519 | SEARCH sales USING COVERING INDEX sales_lookup (tenant=?) |
| Index with range | 0.0087 | SEARCH sales USING COVERING INDEX sales_lookup (tenant=? AND placed_at>? AND placed_at<?) |

Passed 16 equivalence checks including empty results and leap day.
