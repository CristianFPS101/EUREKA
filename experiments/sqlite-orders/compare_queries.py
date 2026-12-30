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
CROSSOVER = tuple(range(10, 41, 5))


def timed(db, query, reference):
    db.execute("BEGIN")
    start = perf_counter_ns()
    totals = query(db)
    elapsed = perf_counter_ns() - start
    db.commit()
    if totals != reference:
        raise RuntimeError(f"{query.__name__} returned incorrect customer totals")
    return elapsed / 1e6


def compare(db, customers, orders=ORDERS):
    reference = dict.fromkeys(customers, 0)
    for owner, cents in orders:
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


def crossover(db):
    # Rotate each size through every position in both directions.
    for offset in range(len(CROSSOVER)):
        order = CROSSOVER[offset:] + CROSSOVER[:offset]
        directions = (("forward", order), ("reverse", order[::-1]))
        for direction, sizes in (directions if offset % 2 == 0 else directions[::-1]):
            for position, count in enumerate(sizes, 1):
                separate, combined = compare(db, customer_ids(count))
                yield offset, direction, position, count, separate, combined


def report_crossover(rows):
    print("Indexed queries, 14 passes | median ms | grouped wins out of 7 per direction")
    print("Customers | Individual | Grouped | Forward | Reverse | Ties")
    for count in CROSSOVER:
        pairs = [(direction, a, b) for _, direction, _, n, a, b in rows if n == count]
        individual = median(a for _, a, _ in pairs)
        grouped = median(b for _, _, b in pairs)
        forward = sum(b < a for direction, a, b in pairs if direction == "forward")
        reverse = sum(b < a for direction, a, b in pairs if direction == "reverse")
        ties = sum(a == b for _, a, b in pairs)
        print(f"{count:9} | {individual:10.4f} | {grouped:7.4f} | {forward:7} | {reverse:7} | {ties:4}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--sweep", action="store_true", help="Compare 1, 5, 10, 40 and 100 customers.")
    modes.add_argument("--crossover", action="store_true", help="Rotate indexed tests from 10 to 40 customers.")
    args = parser.parse_args()
    counts = COUNTS if args.sweep else (len(CUSTOMERS),)
    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}")
    if args.crossover:
        with TemporaryDirectory() as folder:
            with closing(sqlite3.connect(Path(folder) / "after.sqlite")) as db:
                load_orders(db, "after", disk=True)
                report_crossover(list(crossover(db)))
        raise SystemExit(0)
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
