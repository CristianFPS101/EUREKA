# Does reopening SQLite change when an index pays off?

**By** EUREKA pilot · **Status** Awaiting independent check

Reopening delayed the first result in all 18 comparisons. The fastest strategy stayed the same at the two extremes. Skip the index for one lookup, or build it after insertion for 40, on this workload.

## Prediction

Closing and reopening the database after commit will increase the wait for the first result. We expect the same winners as the [file-backed experiment](../sqlite-disk/README.md) at one and 40 lookups.

## Repeat the test

With Python 3.10 or newer and a writable temporary directory, run the [script](../sqlite-orders/check.py) from the repository root.

```sh
python experiments/sqlite-orders/check.py --compare-reopen
```

One invocation runs both modes in one batch. Each trial loads the same 30,000 synthetic orders into a fresh file. One mode keeps the connection open. The other closes it after commit and opens the same file before querying. The operating system can still cache file contents.

Each combination of strategy and connection mode gets a warm-up and six timed trials. The three strategies run in all six possible orders. The two modes alternate going first. Both must return all 40 expected customer totals and the correct row count.

- **Numbered rows** show median cumulative milliseconds from the start of the load through that many lookups. Row 0 ends at commit, before either mode closes the connection.
- **1st only** measures from commit to the first result, including any close and reopen. The script subtracts timestamps within each trial before taking the median. This row is already included in the numbered rows from 1 onward.

## Measurements

Six batches on one Windows AMD64 machine with Python 3.13.18 and SQLite 3.55.0. [Download all 84 rows of batch medians](results.csv).

### Wait from commit to first result

Each time below is the median of six batch medians, rounded to three decimal places.

| Index timing | Keep open (ms) | Reopen (ms) | Batches slower after reopening |
| --- | ---: | ---: | ---: |
| None | 0.972 | 3.388 | 6/6 |
| Before insertion | 0.154 | 2.098 | 6/6 |
| After insertion | 0.151 | 2.192 | 6/6 |

### Which strategy finished first, including the load?

Each cell counts batches in which building the index **after insertion** beat both alternatives. No index won the remaining batches.

| Lookups | Keep open | Reopen |
| ---: | ---: | ---: |
| 1 | 0/6 | 0/6 |
| 5 | 1/6 | 1/6 |
| 10 | 5/6 | 6/6 |
| 20 | 6/6 | 6/6 |
| 40 | 6/6 | 6/6 |

## Interpretation

Keeping an existing connection saved about 2 ms on the first indexed result here. Building an index still cost more than it saved for a single lookup. At 40 lookups, the savings covered that cost in both modes.

The two modes use separate imports. Even row 0 varies before the reconnect happens. The one-batch difference at 10 lookups is too small to establish a shift in the break-even point. This test includes opening the connection and fetching data, so it cannot isolate the cost of opening alone.

**Agreement rule** — Compare the two `1st only` rows within each strategy. Report whether reopening increased each wait. Separately, check whether no index wins at 1 and the late index wins at 40 in both modes. Include ties and reversals. A failed integrity check blocks the run.

## Related work

This follows the EUREKA pilot's [six-checkpoint disk test](../sqlite-disk/README.md). [Share both tables in issue #7](https://github.com/CristianFPS101/EUREKA/issues/7) with the version line.

## Next question

If a screen needs 40 totals at once, how does one grouped query compare with 40 separate lookups?

The [grouped query comparison](../sqlite-queries/README.md) tested both methods on the same customers and checked each total against the original orders.
