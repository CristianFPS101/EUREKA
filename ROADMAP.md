# EUREKA roadmap

**First milestone** — A stranger can reproduce a failed experiment, improve it, and credit the original contributor.

**Current priority** — Get one independent [sunset test reply](https://github.com/CristianFPS101/EUREKA/issues/1). Review the measurements, credit the tester and link their comment from the report. Keep the next benchmark on hold while we recruit the first contributor.

Start with one public GitHub repository. Use Markdown, issues, and pull requests until contributors need more.

## 0. Foundation

- [x] Define [EUREKA's mission](README.md) and the pilot goal.
- [x] Create a [report template](experiments/TEMPLATE.md) and [contribution guide](CONTRIBUTING.md).
- [x] Define how to credit contributors and handle conflicting results.

## 1. Publish one useful failure

- [x] Ask whether compressing an already compressed PNG makes it smaller.
- [x] Publish a reusable sample, exact commands, tool versions, expected outcome, and measured byte counts.
- [x] Record [what happened](experiments/gzip-png/README.md) and explain what someone should try next.

## 2. Get an independent check

- [x] Create an issue template for the original experiment link, setup, steps, measurements, and conclusion.
- [x] Open [the first independent check](https://github.com/CristianFPS101/EUREKA/issues/1) with a tested ZIP download and one command.
- [ ] Have a second person rerun the experiment from the published instructions alone.
- [ ] Link both reports and label the result reproduced or disputed. Keep disagreements visible.

## 3. Show how one attempt leads to another

- [x] Change only the [gzip level](experiments/gzip-levels/README.md) and preserve the [original report](experiments/gzip-png/README.md).
- [x] Draw a [discovery graph](README.md#discovery-graph) linking both attempts and the open independent check.
- [x] Credit the EUREKA pilot beside each measurement in the graph.
- [ ] Add the independent tester's credit and report when a comparable rerun arrives.

## 4. Open the pilot

- [x] Publish a [five-minute contribution guide](CONTRIBUTING.md#five-minute-pilot) and [three open questions](README.md#join-the-five-minute-pilot).
- [ ] Collect five experiment reports from at least three people.
- [x] Ask contributors which report helped them avoid repeating a mistake.
- [ ] Publish the first concrete example with the contributor's permission.

## 5. Expand beyond compression

- [x] Measure how a customer index changes [SQLite imports and searches](experiments/sqlite-orders/README.md).
- [x] Compare building the index before and after insertion, including construction time.
- [x] Publish a [one-command rerun](https://github.com/CristianFPS101/EUREKA/issues/5) and verify the download.
- [ ] Check whether another machine produces the same ordering.

## 6. Find when indexing pays off

- [x] Repeat the [comparison with file-backed SQLite](experiments/sqlite-disk/README.md) at six lookup counts.
- [x] Publish [six batches of measurements](experiments/sqlite-disk/results.csv) and a [one-command rerun](https://github.com/CristianFPS101/EUREKA/issues/6).
- [ ] Compare results from another machine.

## 7. Measure the cost of reopening SQLite

- [x] Compare [keeping and reopening the connection](experiments/sqlite-reopen/README.md) after commit.
- [x] Publish [six comparison batches](experiments/sqlite-reopen/results.csv) and [rerun instructions](https://github.com/CristianFPS101/EUREKA/issues/7).
- [ ] Check whether the results hold on another machine.

## 8. Compare query patterns

- [x] Compare [40 individual lookups with one grouped query](experiments/sqlite-queries/README.md) and verify both against the same customer totals.
- [x] Publish [28 comparisons](experiments/sqlite-queries/results.csv) and [rerun instructions](https://github.com/CristianFPS101/EUREKA/issues/8).
- [ ] Check whether the indexed results reverse on another machine.

## 9. Vary the number of customers

- [x] Compare [individual and grouped queries](experiments/sqlite-counts/README.md) for 1, 5, 10, 40 and 100 customers with the same underlying orders.
- [x] Publish [120 comparisons](experiments/sqlite-counts/results.csv) and [rerun instructions](https://github.com/CristianFPS101/EUREKA/issues/9).
- [ ] Check the indexed results on another machine.

## 10. Test the gap between 10 and 40 customers

- [x] Compare [seven indexed customer counts](experiments/sqlite-crossover/README.md) in both directions and rotate every size through every position.
- [x] Publish [196 paired measurements](experiments/sqlite-crossover/results.csv), the reversal on rerun and [instructions](https://github.com/CristianFPS101/EUREKA/issues/10).
- [ ] Compare the results with an independent run on another machine.

## 11. Vary orders per customer

- [x] Compare [even and uneven workloads](experiments/sqlite-skew/README.md) with 30,000 orders and the same 40 customer IDs per group.
- [x] Publish [72 comparisons](experiments/sqlite-skew/results.csv), the mixed group's reversal on rerun and [instructions](https://github.com/CristianFPS101/EUREKA/issues/11).
- [ ] Test the frequent-buyer reversal on another machine.

## 12. Isolate insertion order

- [ ] Keep customer IDs and amounts fixed. Compare interleaved orders with orders inserted together by customer.

**Decision point** — Build a searchable website only when contributors struggle to find related attempts. Until then, improve the examples and instructions.
