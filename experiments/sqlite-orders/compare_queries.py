"""Time 40 individual customer totals versus one grouped SQLite query."""

import platform
import sqlite3
from contextlib import closing
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns

from check import CUSTOMERS, EXPECTED, QUERY, load_orders

PLACEHOLDERS = ",".join("?" for _ in CUSTOMERS)
GROUPED = f"SELECT customer, SUM(cents) FROM orders WHERE customer IN ({PLACEHOLDERS}) GROUP BY customer"
REFERENCE = dict(zip(CUSTOMERS, EXPECTED))


def individual(db):
    return {c: db.execute(QUERY, (c,)).fetchone()[0] for c in CUSTOMERS}


def grouped(db):
    return dict(db.execute(GROUPED, CUSTOMERS))


def timed(db, query):
    db.execute("BEGIN")
    start = perf_counter_ns()
    totals = query(db)
    elapsed = perf_counter_ns() - start
    db.commit()
    if totals != REFERENCE:
        raise RuntimeError(f"{query.__name__} returned incorrect customer totals")
    return elapsed / 1e6


def compare(db):
    queries = (individual, grouped)
    samples = {query: [] for query in queries}
    for query in queries:
        timed(db, query)
    for i in range(12):
        for query in (queries if i % 2 == 0 else queries[::-1]):
            samples[query].append(timed(db, query))
    return median(samples[individual]), median(samples[grouped])


if __name__ == "__main__":
    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    print("Median of 12 runs (ms) | 40 queries | 1 grouped query")
    with TemporaryDirectory() as folder:
        for strategy in ("none", "after"):
            with closing(sqlite3.connect(Path(folder) / f"{strategy}.sqlite")) as db:
                load_orders(db, strategy, disk=True)
                separate, combined = compare(db)
                print(f"{strategy:22} | {separate:10.4f} | {combined:15.4f}")
