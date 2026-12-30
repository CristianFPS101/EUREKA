# When does grouping beat individual indexed lookups?

**By** EUREKA pilot · **Status** Awaiting independent check

At 20 customers, grouping won 12 of 28 comparisons. At 25, it won 17. The median saving at 25 was only 2.65 microseconds. **35 customers** was the first tested size where grouping won a majority on each Python version separately.

## Prediction

The [five-size experiment](../sqlite-counts/README.md) always ran smaller groups first. We expected grouping to win a majority at 40 customers and lose at 10 even when we changed that order. We tested the gap in steps of five.

## Repeat the test

From the repository root, use Python 3.10 or newer and a writable temporary directory.

```sh
python experiments/sqlite-orders/compare_queries.py --crossover
```

The [benchmark](../sqlite-orders/compare_queries.py) loads 30,000 synthetic orders and builds a customer index after insertion. The same temporary SQLite file stays open for 14 passes. Each size uses the first IDs in the same customer list.

1. Start with 10, 15, 20, 25, 30, 35 and 40. Run that order and its reverse.
2. Rotate the list left one place and repeat until each size occupies every position once in each direction. Alternate which direction goes first.
3. At each size, warm up both methods, then alternate which goes first for 12 timed trials per method. Each method gets one read transaction. The timer covers execution, fetching and building the customer totals dictionary. Every dictionary must match independent Python sums.

The command prints each method's median across 14 pass medians in milliseconds. Forward and reverse count strict grouped wins out of seven each. Ties count separately across all 14 passes. Win counts use unrounded times. Forward and reverse refer to the order of customer counts, not the order of the SQL methods.

## Measurements

[All 196 paired measurements](results.csv) came from one Windows AMD64 machine with SQLite 3.55.0. We ran one complete rotation schedule on Python 3.12.16 and one on 3.13.18. Each row below describes the same 28 pairs split two ways, by Python version and by direction. The last column is the median of individual time minus grouped time within each pair. Positive values favor grouping.

| Customers | 3.12 wins | 3.13 wins | Forward wins | Reverse wins | Grouped wins | Saved (µs) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 6/14 | 4/14 | 6/14 | 4/14 | 10/28 | -2.45 |
| 15 | 4/14 | 6/14 | 4/14 | 6/14 | 10/28 | -2.78 |
| 20 | 5/14 | 7/14 | 6/14 | 6/14 | 12/28 | -1.02 |
| 25 | 7/14 | 10/14 | 7/14 | 10/14 | 17/28 | +2.65 |
| 30 | 7/14 | 13/14 | 10/14 | 10/14 | 20/28 | +3.60 |
| 35 | 12/14 | 13/14 | 12/14 | 13/14 | 25/28 | +10.20 |
| 40 | 13/14 | 11/14 | 13/14 | 11/14 | 24/28 | +11.20 |

At 40 customers, one pair tied at 0.3415500 ms. The other 27 pairs produced 24 grouped wins and three individual wins. No other size had an exact tie.

## Interpretation

The endpoint results held in both directions. At 25 customers the forward passes split evenly while grouping won 10 of 14 reverse passes. That difference alone cannot establish an order effect. Each Python version ran at a different time, and these repeated timings share a machine and warmed caches.

### Did the result repeat?

We tested the published ZIP once more per Python version on the same machine. These validation runs are separate from the 196 pairs above. Each cell counts grouped wins out of 14.

| Python | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.12.16 | 2 | 4 | 7 | 5 | 8 | 12 | 12 |
| 3.13.18 | 3 | 3 | 5 | 8 | 9 | 12 | 13 |

At 25 customers the combined result flipped from 17/28 to 13/28 grouped wins. At 30, grouping won 17/28 in the rerun. The first majority moved from 25 to 30. Neither number is a reliable rule for switching queries. At 35 and 40, grouping won a majority for both versions in both rounds.

**Agreement rule** — Add the forward and reverse win counts for each size. A strict majority requires at least eight grouped wins out of 14. For the original prediction, check for at least eight individual wins at 10 and eight grouped wins at 40. Subtract ties when counting individual wins. Report both endpoints and any split decisions.

## Related work

The EUREKA pilot kept the [same indexed workload](../sqlite-counts/README.md) and varied the size order. [Share the version line and full table in issue #10](https://github.com/CristianFPS101/EUREKA/issues/10).

## Next question

Do the same query patterns win when the requested customers have very different numbers of orders?

The [uneven workload test](../sqlite-skew/README.md) found a repeatable reversal for frequent buyers on the pilot machine. The mixed group changed direction on the rerun.
