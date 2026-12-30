"""Measure the cost of loading orders and looking up customer totals."""

import platform
import sqlite3
from contextlib import closing
from itertools import permutations
from statistics import median
from time import perf_counter_ns

ORDERS = [(i % 1000, 100 + (i * 37) % 9901) for i in range(30_000)]
CUSTOMERS = [(i * 73) % 1000 for i in range(40)]
EXPECTED = [sum(cents for owner, cents in ORDERS if owner == customer) for customer in CUSTOMERS]
INDEX = "CREATE INDEX by_customer ON orders(customer)"
QUERY = "SELECT SUM(cents) FROM orders WHERE customer = ?"


def measure(strategy):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE orders(customer INTEGER, cents INTEGER)")
        start = perf_counter_ns()
        db.execute("BEGIN")
        if strategy == "before":
            db.execute(INDEX)
        db.executemany("INSERT INTO orders VALUES (?, ?)", ORDERS)
        if strategy == "after":
            db.execute(INDEX)
        db.commit()
        loaded = perf_counter_ns()

        totals = [db.execute(QUERY, (customer,)).fetchone()[0] for customer in CUSTOMERS]
        finished = perf_counter_ns()
        if totals != EXPECTED or db.execute("SELECT COUNT(*) FROM orders").fetchone()[0] != len(ORDERS):
            raise RuntimeError(f"Incorrect row count or customer totals for {strategy}")
        return (loaded - start) / 1e6, (finished - loaded) / 1e6


if __name__ == "__main__":
    samples = {"none": [], "before": [], "after": []}
    for strategy in samples:
        measure(strategy)
    # Each strategy runs first, second and last twice.
    for order in permutations(samples):
        for strategy in order:
            samples[strategy].append(measure(strategy))

    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    print("Median of 6 runs (ms) | Load 30000 orders | 40 customer lookups")
    for strategy, runs in samples.items():
        loads, lookups = zip(*runs)
        print(f"{strategy:20} | {median(loads):17.3f} | {median(lookups):19.3f}")
