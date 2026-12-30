# How many customers make a grouped query worthwhile?

**By** EUREKA pilot · **Status** Awaiting independent check

Without an index, grouping won all 12 comparisons at every tested size from 5 customers upward. With an index, individual queries usually won at 1, 5 and 10 customers. Grouping usually won at 40 and 100, but never swept all 12 comparisons.

## Prediction

The [40-customer experiment](../sqlite-queries/README.md) found a large benefit without an index and a small one with it. We expected grouping to win more often as the number of requested customers increased. We counted a win only when the grouped median was strictly lower in the same batch.

## Repeat the test

Use Python 3.10 or newer and a writable temporary directory. Run this from the repository root.

```sh
python experiments/sqlite-orders/compare_queries.py --sweep
```

The [script](../sqlite-orders/compare_queries.py) loads the same [30,000 synthetic orders](../sqlite-orders/check.py) into two temporary SQLite files. The `none` file has no customer index. The `after` file gets one after insertion. Each file stays open while the test expands the same customer list from 1 to 5, 10, 40 and 100 IDs. Each ID has 30 orders.

One method executes a separate sum per ID. The other uses one `IN` filter and groups by customer. Both get a single read transaction. Each timer covers execution, fetching and building a dictionary. It excludes setup, transaction boundaries and validation. Every dictionary must match the sums calculated in Python.

Each method warms up once per size. The script alternates which goes first for 12 timed trials, then prints each method's median in milliseconds. One run gives ten comparisons.

## Measurements

[All 120 comparisons](results.csv) came from one Windows AMD64 machine with SQLite 3.55.0. Six runs used Python 3.12.16 and six used 3.13.18. The Python versions alternated going first. Each time below is the median of 12 run medians. Wins compare paired results within a run, so a narrow majority can disagree with the two summary medians.

| Index | Customers | Individual (ms) | Grouped (ms) | Grouped wins |
| --- | ---: | ---: | ---: | ---: |
| none | 1 | 0.6487 | 0.6498 | 7/12 |
| none | 5 | 3.0424 | 1.1746 | 12/12 |
| none | 10 | 5.8331 | 1.2696 | 12/12 |
| none | 40 | 23.2507 | 1.6157 | 12/12 |
| none | 100 | 56.0941 | 1.9550 | 12/12 |
| after | 1 | 0.0610 | 0.0616 | 1/12 |
| after | 5 | 0.0922 | 0.0938 | 3/12 |
| after | 10 | 0.1232 | 0.1243 | 3/12 |
| after | 40 | 0.3148 | 0.3032 | 10/12 |
| after | 100 | 0.6787 | 0.6429 | 11/12 |

## Interpretation

For 100 customers without an index, grouping cut the median from 56.0941 ms to 1.9550 ms. With an index, the gap at 100 was only 0.0358 ms. At that scale, measure the whole dashboard before rewriting working code.

Five was the smallest tested size with unanimous unindexed wins. We did not test 2–4. With an index, the majority changed between 10 and 40. Fixed size order, warm caches and a single local machine limit how far these results travel.

**Agreement rule** — Compare each row within your run. For the unindexed case, check whether grouping wins at 5, 10, 40 and 100. For the indexed case, report the winners at 10 and 40 separately. Include all rows, even ties and reversals. A failed totals check blocks the run. One run cannot establish a win rate.

## Related work

This extends the EUREKA pilot's [original query comparison](../sqlite-queries/README.md). The default command still tests 40 customers. [Share your sweep in issue #9](https://github.com/CristianFPS101/EUREKA/issues/9) with the version line and both index settings.

## Next question

Does the indexed majority still change between 10 and 40 when we vary the order in which sizes run?

The [balanced follow-up](../sqlite-crossover/README.md) found a shift in both rounds, but the first majority moved from 25 to 30 customers.
