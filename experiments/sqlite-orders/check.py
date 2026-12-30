"""Measure the cost of loading orders and looking up customer totals."""

import argparse
import platform
import sqlite3
from contextlib import closing, nullcontext
from itertools import permutations
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns

ORDERS = [(i % 1000, 100 + (i * 37) % 9901) for i in range(30_000)]
CUSTOMERS = [(i * 73) % 1000 for i in range(40)]
EXPECTED = [sum(cents for owner, cents in ORDERS if owner == customer) for customer in CUSTOMERS]
INDEX = "CREATE INDEX by_customer ON orders(customer)"
QUERY = "SELECT SUM(cents) FROM orders WHERE customer = ?"
CHECKPOINTS = (0, 1, 5, 10, 20, 40)


def measure(strategy, disk=False):
    with TemporaryDirectory() if disk else nullcontext() as folder:
        target = Path(folder) / "orders.sqlite" if disk else ":memory:"
        with closing(sqlite3.connect(target)) as db:
            return run_trial(db, strategy, disk)


def run_trial(db, strategy, disk):
    if disk:
        db.execute("PRAGMA journal_mode=DELETE")
        db.execute("PRAGMA synchronous=FULL")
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

    times = [loaded]
    totals = []
    for customer in CUSTOMERS:
        totals.append(db.execute(QUERY, (customer,)).fetchone()[0])
        if disk and len(totals) in CHECKPOINTS:
            times.append(perf_counter_ns())
    if not disk:
        times.append(perf_counter_ns())
    if totals != EXPECTED or db.execute("SELECT COUNT(*) FROM orders").fetchone()[0] != len(ORDERS):
        raise RuntimeError(f"Incorrect row count or customer totals for {strategy}")
    if disk:
        return tuple((timestamp - start) / 1e6 for timestamp in times)
    return (loaded - start) / 1e6, (times[-1] - loaded) / 1e6


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disk", action="store_true", help="Use fresh temporary files and time load plus lookups.")
    args = parser.parse_args()
    samples = {"none": [], "before": [], "after": []}
    for strategy in samples:
        measure(strategy, args.disk)
    # Each strategy runs first, second and last twice.
    for order in permutations(samples):
        for strategy in order:
            samples[strategy].append(measure(strategy, args.disk))

    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    if args.disk:
        print("File-backed SQLite (DELETE, FULL) | median load + lookups in ms, 6 runs")
        print("Lookups |       none |     before |      after")
        for i, count in enumerate(CHECKPOINTS):
            values = [median(run[i] for run in runs) for runs in samples.values()]
            print(f"{count:7}" + "".join(f" | {value:10.3f}" for value in values))
    else:
        print("Median of 6 runs (ms) | Load 30000 orders | 40 customer lookups")
        for strategy, runs in samples.items():
            loads, lookups = zip(*runs)
            print(f"{strategy:20} | {median(loads):17.3f} | {median(lookups):19.3f}")
