# Can a different gzip level save space on the same PNG?

**By** EUREKA pilot · **Status** Awaiting independent check

## Prediction

The [original attempt](../gzip-png/README.md) added 33 bytes at level 9. We tested whether any level from 1 through 8 could beat level 9. The original storage goal still requires fewer than 34,263 bytes.

## Repeat the test

Use the current repository checkout with Python 3.10 or newer. From the repository root, run the [same script](../gzip-png/check.py) in comparison mode.

```sh
python experiments/gzip-png/check.py --compare-levels
```

Only the gzip level changes. Each run starts from the [original sunset PNG](../gzip-png/sunset.png) with the same timestamp setting of zero. The script checks the input digest and verifies that each compressed file decompresses to the original bytes.

## Measurements

```text
Windows AMD64, Python 3.13.18, zlib 1.4
Level 1 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 2 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 3 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 4 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 5 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 6 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 7 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 8 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
Level 9 | PNG 34263 bytes, gzip 34296 bytes, change +33 bytes
```

## Interpretation

Switching levels saved zero bytes on this sample. Equal sizes tell us nothing about compression speed or whether the compressed bytes are identical.

**Agreement rule** — A rerun agrees if all nine round trips pass and every output has the same size as level 9 on that machine. A size difference disputes the tie. Report any failed round trip as blocked. Include all nine measurements so others can also check the storage goal.

## Related work

The EUREKA pilot proposed this comparison in the [level 9 report](../gzip-png/README.md). [Report a rerun](../../CONTRIBUTING.md) with this follow-up's link and the commit you tested.

## Next question

If we replace the sunset with a flat, single-color PNG of the same dimensions, do the nine levels still tie?
