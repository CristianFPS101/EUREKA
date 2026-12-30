"""Compare two whitespace layouts of the same 100 synthetic readings."""

import gzip
import json
import platform
import zlib

readings = [{"sensor": i % 5, "minute": i, "value": 20 + i % 7} for i in range(100)]
layouts = {
    "Indented": json.dumps(readings, indent=2),
    "Compact": json.dumps(readings, separators=(",", ":")),
}

print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}, zlib {zlib.ZLIB_RUNTIME_VERSION}")
for name, text in layouts.items():
    data = text.encode("utf-8")
    packed = gzip.compress(data, compresslevel=9, mtime=0)
    restored = gzip.decompress(packed)
    if restored != data or json.loads(restored) != readings:
        raise SystemExit(f"{name} JSON failed the round trip.")
    print(f"{name} JSON {len(data)} bytes, gzip {len(packed)} bytes")
