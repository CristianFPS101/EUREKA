# When should an order import build its search index?

**By** EUREKA pilot · **Status** Awaiting independent check

An app imports 30,000 orders, then shows order totals for 40 customers. Should it build the customer index before the first insert, after the last insert, or skip it?

## Prediction

1. **Search cost.** An index built before loading will make the 40 lookups faster than scanning the table, but the load itself will take longer.
2. **Import cost.** Delaying index creation until after insertion will reduce the load time compared with maintaining the index during insertion. Both indexed versions should beat the scan on lookups.

## Repeat the test

Run the [benchmark](check.py) from the repository root with Python 3.10 or newer. It generates synthetic orders in memory and leaves no database files behind.

```sh
python experiments/sqlite-orders/check.py
```

Each trial starts with an empty SQLite table. The same 1,000 customers each have 30 orders. Only the timing of `CREATE INDEX by_customer ON orders(customer)` changes.

- **Load** includes the transaction, 30,000 inserts, any index construction, and commit.
- **Lookups** measures 40 separate queries for distinct customers. Each asks for `SUM(cents)` for one customer. The timer covers the whole batch.
- **Correctness** requires the exact row count and all 40 totals to match independent sums calculated in Python. Checks run outside the timers.

After one warm-up per strategy, the script tries all six possible running orders. Each strategy goes first, second and last twice. Each column reports its own median in milliseconds.

## Measurements

Two runs on the same Windows AMD64 machine, both using SQLite 3.55.0.

| Python | Index timing | Load (ms) | 40 lookups (ms) |
| --- | --- | ---: | ---: |
| 3.13.18 | None | 11.752 | 26.045 |
| 3.13.18 | Before inserts | 24.368 | 0.320 |
| 3.13.18 | After inserts | 15.056 | 0.305 |
| 3.12.16 | None | 9.977 | 23.638 |
| 3.12.16 | Before inserts | 18.963 | 0.304 |
| 3.12.16 | After inserts | 13.931 | 0.300 |

## Interpretation

The fastest import skipped the index. That choice cost 25.740 ms more for the 40 lookups than building the index after insertion on Python 3.13.18. Building it late added only 3.304 ms to that import. For this workload, the lookup savings covered the extra setup time.

Building the index before insertion cost 9.312 ms more during loading than building it afterward. The two indexed lookup times were close. These runs cannot establish which indexed version searches faster.

**Agreement rule** — Compare medians on your machine. For question 1, check whether **before** loads slower and searches faster than **none**. For question 2, check whether **after** loads faster than **before** and searches faster than **none**. Report the answers separately. Keep ties and reversals visible. A failed correctness check blocks the run.

## Related work

This starts EUREKA's database experiments. [Share a rerun in issue #5](https://github.com/CristianFPS101/EUREKA/issues/5) with your versions and all three rows.

## Next question

What changes if we keep the data and queries fixed but use a disk-backed database? The current test excludes disk writes and filesystem sync costs.

The [file-backed follow-up](../sqlite-disk/README.md) measured total elapsed time at six lookup counts. The winner changed with the number of queries.
