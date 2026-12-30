"""Measure the size of one PNG before and after gzip compression."""

import gzip
import hashlib
import platform
import zlib
from pathlib import Path

data = Path(__file__).with_name("sunset.png").read_bytes()
if hashlib.sha256(data).hexdigest() != "b93b592e5e677bef75ea8687b1f94046dcbe76a0cf9e7de3c16a5fdcaf281afd":
    raise SystemExit("Input differs from the original sunset.png. Restore it before comparing results.")

packed = gzip.compress(data, compresslevel=9, mtime=0)
if gzip.decompress(packed) != data:
    raise SystemExit("Round trip failed. The decompressed bytes differ from the input.")

print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, zlib {zlib.ZLIB_RUNTIME_VERSION}")
print(f"PNG {len(data)} bytes, gzip {len(packed)} bytes, change {len(packed) - len(data):+d} bytes")
