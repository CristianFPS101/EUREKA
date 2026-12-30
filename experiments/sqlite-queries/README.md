# Should a customer dashboard run 40 queries or one?

**By** EUREKA pilot · **Status** Awaiting independent check

Without a customer index, grouping cut the time for 40 totals from about 39 ms to under 3 ms. With the index, both approaches usually finished in about half a millisecond. One indexed batch favored separate queries.

## Prediction

We expected one grouped query to beat 40 separate lookups both with and without an index. To count as a win, a method must return the correct total for every customer and have the lower median time.

## Repeat the test

From the repository root, use Python 3.10 or newer with a writable temporary directory.

```sh
python experiments/sqlite-orders/compare_queries.py
```

The [script](../sqlite-orders/compare_queries.py) imports the [original workload](../sqlite-orders/check.py). It creates two temporary SQLite files with the same 30,000 orders. The `none` file has no index. The `after` file gets a customer index after insertion. Each connection stays open.

- **Individual** executes one parameterized `SUM(cents)` for each of the same 40 customers.
- **Grouped** selects those 40 IDs with `IN` and calculates one sum per customer with `GROUP BY customer`.

Each method gets its own single read transaction. The timer covers query execution, fetching, and building a Python dictionary keyed by customer ID. It excludes loading, index creation, transaction boundaries and validation. Each dictionary must match totals computed directly from the synthetic orders. Row order does not matter.

Each method warms up once per file, then runs 12 times. The methods alternate going first. One command prints the median milliseconds per method for each file.

## Measurements

Windows AMD64, SQLite 3.55.0. [All 28 comparisons](results.csv) include the first run and six repeats per Python version and index setting. Times below are medians of seven batch medians. The speedup column is the median of the seven individual-to-grouped time ratios.

| Python | Customer index | 40 queries (ms) | Grouped (ms) | Speedup | Grouped wins |
| --- | --- | ---: | ---: | ---: | ---: |
| 3.12.16 | None | 39.1983 | 2.8624 | 14.01× | 7/7 |
| 3.13.18 | None | 39.3571 | 2.7714 | 14.23× | 7/7 |
| 3.12.16 | After insertion | 0.4907 | 0.4705 | 1.04× | 6/7 |
| 3.13.18 | After insertion | 0.4829 | 0.4650 | 1.03× | 7/7 |

## Interpretation

On this machine, grouping helped most when the database lacked a customer index. Even the 40 indexed lookups beat the single unindexed query in these summaries. For a dashboard that already has this index, the median difference was about 0.02 ms. The first indexed Python 3.12 run reversed the result, with 0.4346 ms for separate lookups and 0.4577 ms for grouping.

**Agreement rule** — Compare the two times in each row separately. A lower grouped time supports the prediction for that row. A higher time disputes it. Report ties as inconclusive and failed correctness checks as blocked. These measurements cover a local, warmed SQLite connection. They exclude network round trips and index construction.

## Related work

The [reconnect experiment](../sqlite-reopen/README.md) asked whether a dashboard could get the same 40 totals with one query. This comparison keeps the connection open and varies the query shape. [Share both rows in issue #8](https://github.com/CristianFPS101/EUREKA/issues/8) with the version line.

Two subsequent ZIP checks are separate from the 28 measurements above. The indexed Python 3.13 check also favored separate lookups (0.4185 ms versus 0.4361 ms). On Python 3.12, grouping led by just 0.0015 ms.

## Next question

How many customers must a dashboard request before grouping helps consistently? Keep the database fixed and try 1, 5, 10, 40 and 100 customers.

The [five-size comparison](../sqlite-counts/README.md) found consistent wins without an index from five customers onward at the sizes tested. Indexed results varied at every size.
