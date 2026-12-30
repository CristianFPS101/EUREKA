# Do 40 customers still favor grouping when some buy much more?

**By** EUREKA pilot · **Status** Awaiting independent check

For the same 40 frequent buyers, grouping won **12 of 12** comparisons when everyone had 30 orders. When those buyers had 240 orders each, it won **2 of 12**. For 40 occasional buyers, grouping won all 12 comparisons under the uneven distribution.

## Prediction

The [balanced customer-count experiment](../sqlite-crossover/README.md) favored grouping at 40 customers. We tested whether that majority held for each group when 10% of customers accounted for 80% of orders.

## Repeat the test

From the repository root, use Python 3.10 or newer and a writable temporary directory.

```sh
python experiments/sqlite-orders/compare_skew.py
```

The [script](../sqlite-orders/compare_skew.py) creates two temporary SQLite files. Both contain 30,000 orders for 1,000 customers, with the same sequence of amounts and a customer index built after insertion.

- **Even** gives every customer 30 orders.
- **Skewed** assigns four of every five orders to a rotating pool of 100 frequent buyers. Each gets 240 orders. The other 900 customers get six or seven each.

Each request uses 40 distinct IDs. The frequent and occasional groups contain only buyers from their respective pools. The mixed group uses the original 40 IDs, including four frequent buyers. Group labels identify the same IDs in both files. Groups can overlap.

The [query benchmark](../sqlite-orders/compare_queries.py) compares 40 individual sums with one grouped sum. Each method gets one read transaction, one warm-up and 12 timed trials with alternating priority. Timing covers execution, fetching and building a dictionary. Each dictionary must match the Python totals for its own dataset.

One invocation runs all six group orders and alternates which database goes first. Each output row shows the matched order count, median times across six batches and the number of batches where grouping was strictly faster.

## Measurements

[All 72 paired measurements](results.csv) came from one Windows AMD64 machine with SQLite 3.55.0. The table shows medians of 12 batch medians per row. Wins compare the two times within a batch.

| Group | Distribution | Orders matched | Individual (ms) | Grouped (ms) | Python 3.12.16 wins | Python 3.13.18 wins | Grouped wins |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| frequent | even | 1200 | 0.4620 | 0.4525 | 6/6 | 6/6 | 12/12 |
| frequent | skewed | 9600 | 2.1841 | 2.3298 | 1/6 | 1/6 | 2/12 |
| mixed | even | 1200 | 0.4304 | 0.4299 | 6/6 | 5/6 | 11/12 |
| mixed | skewed | 1201 | 0.4240 | 0.4447 | 3/6 | 0/6 | 3/12 |
| occasional | even | 1200 | 0.4666 | 0.4528 | 6/6 | 5/6 | 11/12 |
| occasional | skewed | 268 | 0.2546 | 0.2281 | 6/6 | 6/6 | 12/12 |

## Interpretation

The number of customers alone was a poor guide to which query to use. The mixed request matched almost the same number of orders in both files, yet its grouped win count dropped from 11 to 3. The uneven mixed medians differed by only 0.0207 ms.

The test changes which customer owns each order. That also changes where each customer's rows appear in the table. We cannot separate the effect of order concentration from the effect of row placement. These are warmed local databases with synthetic data.

**Agreement rule** — Compare the two rows for each group. On one run, four or more grouped wins out of six means a grouped majority. Report any reversals, ties or failed checks. The key question is whether the frequent group loses its grouped majority while the occasional group retains it.

## Did the result repeat?

We reran the published ZIP once per Python version on the same machine. These checks are separate from the original 72 comparisons. Each cell counts grouped wins out of six.

| Group | Distribution | Python 3.12 | Python 3.13 |
| --- | --- | ---: | ---: |
| frequent | even | 6 | 6 |
| frequent | skewed | 0 | 0 |
| mixed | even | 6 | 6 |
| mixed | skewed | 4 | 6 |
| occasional | even | 5 | 6 |
| occasional | skewed | 6 | 6 |

The frequent-buyer reversal repeated. Grouping also won every uneven occasional-buyer comparison again. The uneven mixed result flipped from 3/12 to 10/12 grouped wins. We cannot recommend a query pattern for that group from these runs.

## Related work

This extends the EUREKA pilot's [indexed comparison](../sqlite-crossover/README.md). [Share your version line and all six rows in issue #11](https://github.com/CristianFPS101/EUREKA/issues/11).

## Next question

If we keep every customer and amount intact but insert orders in customer order, does the frequent-buyer reversal persist?
