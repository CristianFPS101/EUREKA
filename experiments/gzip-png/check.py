"""Measure the size of one PNG before and after gzip compression."""

import argparse
import gzip
import hashlib
import platform
import zlib
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--compare-levels", action="store_true", help="Test gzip levels 1 through 9 instead of level 9 alone.")
parser.add_argument("--flat", action="store_true", help="Use the solid-color PNG instead of the sunset.")
args = parser.parse_args()

samples = {
    "sunset.png": "b93b592e5e677bef75ea8687b1f94046dcbe76a0cf9e7de3c16a5fdcaf281afd",
    "flat.png": "59a556476b3244d4d2b9b9e9e26df9082e35b84796cdf6a623a1374647a440dd",
}
sample = "flat.png" if args.flat else "sunset.png"
data = Path(__file__).with_name(sample).read_bytes()
if hashlib.sha256(data).hexdigest() != samples[sample]:
    raise SystemExit(f"Input differs from the original {sample}. Restore it before comparing results.")

print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, zlib {zlib.ZLIB_RUNTIME_VERSION}")
if args.flat:
    print("Sample: flat.png (320 x 160, solid color)")
levels = range(1, 10) if args.compare_levels else (9,)
for level in levels:
    packed = gzip.compress(data, compresslevel=level, mtime=0)
    if gzip.decompress(packed) != data:
        raise SystemExit(f"Round trip failed at gzip level {level}. The decompressed bytes differ from the input.")

    prefix = f"Level {level} | " if args.compare_levels else ""
    print(f"{prefix}PNG {len(data)} bytes, gzip {len(packed)} bytes, change {len(packed) - len(data):+d} bytes")
