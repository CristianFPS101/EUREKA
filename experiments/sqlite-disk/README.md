# How many lookups pay for a SQLite index?

**By** EUREKA pilot · **Status** Awaiting independent check

For an import followed by one lookup, skipping the index was fastest in all six batches. By 20 lookups, building it after insertion won every batch. At 5 and 10 lookups, the winner varied.

## Prediction

The [in-memory experiment](../sqlite-orders/README.md) suggested that 40 lookups would cover the cost of building an index after insertion. We expected the same on a file-backed database, but expected no index to win at one lookup.

## Repeat the test

From the repository root, run the [benchmark](../sqlite-orders/check.py) with Python 3.10 or newer.

```sh
python experiments/sqlite-orders/check.py --disk
```

One invocation produces one batch. It uses the same 30,000 synthetic orders and 40 customer queries as the original. Each trial uses a fresh SQLite file in the system's temporary directory with a DELETE journal and FULL synchronization. The script closes and removes it after the trial.

The clock starts just before the transaction. **Zero lookups** measures the load, including index creation when applicable, and commit. Each later checkpoint measures elapsed time from that same start. The 10-lookup row includes the first five lookups. Do not add rows together.

Each strategy gets one warm-up, then runs six times in balanced order. The script reports the median elapsed milliseconds at each checkpoint. It verifies the row count and all 40 customer totals before accepting a trial.

## Measurements

Windows AMD64, Python 3.13.18, SQLite 3.55.0. The [CSV](results.csv) contains all six batches of medians. Times below are from batch 1. The last column counts wins across all six batches.

| Lookups | No index (ms) | Index before (ms) | Index after (ms) | Index after won |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 19.152 | 28.991 | 24.681 | 0/6 |
| 1 | 19.821 | 29.102 | 24.868 | 0/6 |
| 5 | 22.403 | 29.361 | 25.291 | 1/6 |
| 10 | 25.757 | 29.686 | 25.728 | 5/6 |
| 20 | 32.635 | 30.371 | 26.466 | 6/6 |
| 40 | 45.982 | 31.540 | 27.738 | 6/6 |

## Interpretation

In batch 1 the index cost 5.529 ms at import. Its lead after 10 lookups was just 0.029 ms. In another batch it still trailed by 1.150 ms at that checkpoint. For a workload near 10 lookups, measure on the target machine before choosing a strategy.

These are repeated trials on one machine. Queries follow the import on the same connection, so caches can be warm. File-backed SQLite here includes commit costs but does not simulate a cold restart. Hardware, filesystem and background activity can change the ordering.

**Agreement rule** — Compare the three values within each row. The prediction agrees if no index wins at 1 and building after insertion wins at 40. Report both outcomes separately, including ties, and keep the intermediate rows even if they differ. A failed correctness check blocks the run.

## Related work

The EUREKA pilot extended the [original comparison](../sqlite-orders/README.md) with file storage and cumulative timings. The original report measured the load and query batch separately. [Share your results in issue #6](https://github.com/CristianFPS101/EUREKA/issues/6) with the version line and all six rows.

## Next question

Would the same strategies win if the app closed the connection after commit and reopened the database before querying?

[The reconnect comparison](../sqlite-reopen/README.md) found the same winners at one and 40 lookups in both modes.
