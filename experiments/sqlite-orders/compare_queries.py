"""Time individual customer totals versus one grouped SQLite query."""

import argparse
import platform
import sqlite3
from contextlib import closing
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns

from check import CUSTOMERS, ORDERS, QUERY, customer_ids, load_orders

COUNTS = (1, 5, 10, 40, 100)


def timed(db, query, reference):
    db.execute("BEGIN")
    start = perf_counter_ns()
    totals = query(db)
    elapsed = perf_counter_ns() - start
    db.commit()
    if totals != reference:
        raise RuntimeError(f"{query.__name__} returned incorrect customer totals")
    return elapsed / 1e6


def compare(db, customers):
    reference = dict.fromkeys(customers, 0)
    for owner, cents in ORDERS:
        if owner in reference:
            reference[owner] += cents
    placeholders = ",".join("?" for _ in customers)
    sql = f"SELECT customer, SUM(cents) FROM orders WHERE customer IN ({placeholders}) GROUP BY customer"

    def individual(db):
        return {c: db.execute(QUERY, (c,)).fetchone()[0] for c in customers}

    def grouped(db):
        return dict(db.execute(sql, customers))

    queries = (individual, grouped)
    samples = {query: [] for query in queries}
    for query in queries:
        timed(db, query, reference)
    for i in range(12):
        for query in (queries if i % 2 == 0 else queries[::-1]):
            samples[query].append(timed(db, query, reference))
    return median(samples[individual]), median(samples[grouped])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweep", action="store_true", help="Compare 1, 5, 10, 40 and 100 customers.")
    args = parser.parse_args()
    counts = COUNTS if args.sweep else (len(CUSTOMERS),)
    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    if args.sweep:
        print("Medians of 12 runs (ms)")
        print("Index | Customers |      Individual |      Grouped")
    else:
        print("Median of 12 runs (ms) | 40 queries | 1 grouped query")
    with TemporaryDirectory() as folder:
        for strategy in ("none", "after"):
            with closing(sqlite3.connect(Path(folder) / f"{strategy}.sqlite")) as db:
                load_orders(db, strategy, disk=True)
                for count in counts:
                    separate, combined = compare(db, customer_ids(count))
                    if args.sweep:
                        print(f"{strategy:5} | {count:9} | {separate:15.4f} | {combined:12.4f}")
                    else:
                        print(f"{strategy:22} | {separate:10.4f} | {combined:15.4f}")
