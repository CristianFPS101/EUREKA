"""Measure the size of one PNG before and after gzip compression."""

import argparse
import gzip
import hashlib
import platform
import zlib
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--compare-levels", action="store_true", help="Test gzip levels 1 through 9 instead of level 9 alone.")
args = parser.parse_args()

data = Path(__file__).with_name("sunset.png").read_bytes()
if hashlib.sha256(data).hexdigest() != "b93b592e5e677bef75ea8687b1f94046dcbe76a0cf9e7de3c16a5fdcaf281afd":
    raise SystemExit("Input differs from the original sunset.png. Restore it before comparing results.")

print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, zlib {zlib.ZLIB_RUNTIME_VERSION}")
levels = range(1, 10) if args.compare_levels else (9,)
for level in levels:
    packed = gzip.compress(data, compresslevel=level, mtime=0)
    if gzip.decompress(packed) != data:
        raise SystemExit(f"Round trip failed at gzip level {level}. The decompressed bytes differ from the input.")

    prefix = f"Level {level} | " if args.compare_levels else ""
    print(f"{prefix}PNG {len(data)} bytes, gzip {len(packed)} bytes, change {len(packed) - len(data):+d} bytes")
