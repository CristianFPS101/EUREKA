# Does gzip make this PNG smaller?

**By** EUREKA pilot · **Status** Awaiting independent check

## Prediction

The storage goal was to save at least one byte while preserving every byte of the original PNG.

## Repeat the test

Use the included [320 × 160 sunset](sunset.png). The [test](check.py) checks the input's SHA-256 digest, compresses it in memory with gzip level 9 and timestamp 0, then decompresses it and compares every byte.

From the repository root, run with Python 3.10 or newer.

```sh
python experiments/gzip-png/check.py
```

On the original Windows machine, PowerShell used an existing Python installation via uv.

```powershell
& (uv python find --offline) experiments/gzip-png/check.py
```

## Measurements

```text
Windows AMD64, Python 3.13.18, zlib 1.4
PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
```

Automated checks on the same Windows machine produced identical byte counts and passed the round trip with Python 3.12.16 and Node.js 26.15.0. We still need a second person to run the test.

## Interpretation

The round trip preserved the file. Gzip added 33 bytes, so keeping this PNG alone saves space. Other images and compression settings remain untested.

**Agreement rule** — A successful round trip with the same input and settings agrees if the change is zero or positive. A negative change disputes the finding. Report the exact byte counts either way.

## Related work

This is the pilot's first attempt. [Issue #1](https://github.com/CristianFPS101/EUREKA/issues/1) has a fixed copy of the experiment and instructions for reporting an independent check.

## Next question

Does changing only the gzip level from 9 to 1 affect the size of the result?

[The EUREKA pilot tested levels 1 through 9](../gzip-levels/README.md). Every level produced the same byte count for this PNG.
