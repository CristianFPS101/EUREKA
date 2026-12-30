"""Compare the same 40-customer requests before and after orders become concentrated."""

import platform
import sqlite3
from collections import Counter
from contextlib import ExitStack, closing
from itertools import cycle, permutations
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from check import CUSTOMERS, ORDERS, customer_ids, load_orders
from compare_queries import compare


def skewed_orders():
    frequent = cycle(range(0, 1000, 10))
    occasional = cycle(c for c in range(1000) if c % 10)
    # Give frequent buyers four out of every five orders, preserving the amounts.
    return [(next(frequent if i % 5 else occasional), cents) for i, (_, cents) in enumerate(ORDERS)]


def benchmark():
    ids = customer_ids(1000)
    groups = {
        "frequent": [c for c in ids if c % 10 == 0][:40],
        "mixed": CUSTOMERS,
        "occasional": [c for c in ids if c % 10][:40],
    }
    datasets = {"even": ORDERS, "skewed": skewed_orders()}
    counts = {name: Counter(c for c, _ in orders) for name, orders in datasets.items()}
    if Counter(counts["skewed"].values()) != {240: 100, 7: 600, 6: 300}:
        raise RuntimeError("Unexpected order distribution")

    with TemporaryDirectory() as folder, ExitStack() as stack:
        databases = {}
        for name, orders in datasets.items():
            db = stack.enter_context(closing(sqlite3.connect(Path(folder) / f"{name}.sqlite")))
            load_orders(db, "after", disk=True, orders=orders)
            databases[name] = db

        for batch, order in enumerate(permutations(groups), 1):
            for group in order:
                customers = groups[group]
                for name in (datasets if batch % 2 else reversed(datasets)):
                    a, b = compare(databases[name], customers, datasets[name])
                    matched = sum(counts[name][c] for c in customers)
                    yield batch, name, group, matched, a, b


if __name__ == "__main__":
    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    print("Distribution | Group      | Orders | Individual ms | Grouped ms | Grouped wins")
    results = {}
    for batch, name, group, matched, a, b in benchmark():
        results.setdefault((name, group, matched), []).append((a, b))
    for (name, group, matched), pairs in results.items():
        individual, grouped = map(median, zip(*pairs))
        wins = sum(b < a for a, b in pairs)
        print(f"{name:12} | {group:10} | {matched:6} | {individual:13.4f} | {grouped:10.4f} | {wins}/{len(pairs)}")
