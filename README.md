# EUREKA

**What did you try that someone else can learn from?**

EUREKA is a public lab notebook for software experiments. We keep failed attempts easy to find, easy to repeat, and connected to the people who build on them.

## Start here · Can you shrink this sunset?

[![A pixel sunset over three mountain ridges, the PNG used in the experiment](experiments/gzip-png/sunset.png)](https://github.com/CristianFPS101/EUREKA/issues/1)

We tried to save space by running gzip on this PNG. **Can you check what happens on your computer?**

1. [Download the fixed test ZIP](https://github.com/CristianFPS101/EUREKA/archive/f97343750b167039469295075e273189468761b8.zip) and extract it. Open a terminal in the folder containing `README.md`.
2. [Review the script](https://github.com/CristianFPS101/EUREKA/blob/f97343750b167039469295075e273189468761b8/experiments/gzip-png/check.py), then run it with Python 3.10 or newer.

   ```sh
   python experiments/gzip-png/check.py
   ```

3. **[Paste your two output lines in issue #1](https://github.com/CristianFPS101/EUREKA/issues/1)**. That’s the whole contribution. If you get stuck, tell us which step failed.

No Git or extra packages needed. Use `py` or `python3` if that’s your Python command. We credit independent checks whether they confirm or challenge the original result.

[Other tests](#join-the-five-minute-pilot) · [Discovery graph](#discovery-graph) · [Submit your own experiment](CONTRIBUTING.md#add-a-new-attempt)

<details>
<summary>Explore the SQLite results</summary>

## SQLite · When does grouping help?

**Same 40 customer IDs, different winner.** Grouping won all 12 comparisons when each frequent buyer had 30 orders. At 240 orders per buyer, it won just two. The reversal repeated on a second run.

| Grouped wins for 40 customers | Even orders | Uneven orders | Uneven rerun |
| --- | ---: | ---: | ---: |
| Frequent buyers | 12/12 | 2/12 | 0/12 |
| Mixed group | 11/12 | 3/12 | 10/12 |
| Occasional buyers | 11/12 | 12/12 | 12/12 |

The mixed group changed direction on the rerun. [Read the results and limitations](experiments/sqlite-skew/README.md) · [Try the uneven workload](https://github.com/CristianFPS101/EUREKA/issues/11)

### Changing the number of customers

**The apparent crossover moved on a rerun.** With a customer index, grouping first won a majority at 25 customers. Repeating the test moved that point to 30. At 35 and 40, both Python versions favored grouping in both rounds.

[See the balanced test and reversal](experiments/sqlite-crossover/README.md) · [Try the seven sizes](https://github.com/CristianFPS101/EUREKA/issues/10)

### Original five-size comparison

We tested 1, 5, 10, 40 and 100 customers. Without an index, grouping won every comparison at the four largest sizes. With an index, the winner varied.

| Customer count | 1 | 5 | 10 | 40 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Grouped wins without an index | 7/12 | 12/12 | 12/12 | 12/12 | 12/12 |
| Grouped wins with an index | 1/12 | 3/12 | 3/12 | 10/12 | 11/12 |

[See all 120 comparisons](experiments/sqlite-counts/README.md) · [Test the five sizes](https://github.com/CristianFPS101/EUREKA/issues/9)

### One query or 40?

We asked for the same 40 customer totals both ways. **Without an index, one grouped query was about 14× faster.** With a customer index, the median gap shrank to about 0.02 ms. Separate queries won one of the 14 indexed comparisons.

[See the benchmark and the reversal](experiments/sqlite-queries/README.md) · [Try it on your machine](https://github.com/CristianFPS101/EUREKA/issues/8)

### When should you build the index?

**One lookup or forty?** In six file-backed batches, skipping the index always won at one lookup. Building it after insertion always won at 20 and 40. The winner varied at 5 and 10. [See all six batches](experiments/sqlite-disk/README.md) or [try the disk test](https://github.com/CristianFPS101/EUREKA/issues/6).

**What if the app reconnects?** Reopening delayed the first result in [all 18 comparisons](experiments/sqlite-reopen/README.md). The same strategies still won at one and 40 lookups.

### Original in-memory experiment

We loaded 30,000 orders, then looked up 40 customer totals. Skipping the index won the import race. The first 40 lookups more than erased that lead.

| Index timing | Load including index | 40 lookups |
| --- | ---: | ---: |
| No index | 11.752 ms | 26.045 ms |
| Before inserts | 24.368 ms | 0.320 ms |
| After inserts | 15.056 ms | 0.305 ms |

These are medians from six in-memory trials per strategy on one Windows machine with Python 3.13.18. [Read the two comparisons](experiments/sqlite-orders/README.md) or [try them on your machine](https://github.com/CristianFPS101/EUREKA/issues/5).

</details>

## Join the five-minute pilot

Pick a question, run one command, and reply on GitHub. You need Python 3.10 or newer. [Follow the five-minute guide](CONTRIBUTING.md#five-minute-pilot).

| Choose a test | Open question |
| --- | --- |
| Change orders per buyer | [Do frequent buyers change which query wins?](https://github.com/CristianFPS101/EUREKA/issues/11) |
| Rotate the test order | [Does the indexed crossover repeat?](https://github.com/CristianFPS101/EUREKA/issues/10) |
| Change the number of customers | [When does grouping start to win?](https://github.com/CristianFPS101/EUREKA/issues/9) |
| Compare SQL queries | [Can one grouped query beat 40 lookups?](https://github.com/CristianFPS101/EUREKA/issues/8) |
| Reopen the database | [Does reconnecting change which strategy wins?](https://github.com/CristianFPS101/EUREKA/issues/7) |
| Try a file-backed database | [How many lookups pay for the index?](https://github.com/CristianFPS101/EUREKA/issues/6) |
| Test a database | [When is it worth building an index for 30,000 orders?](https://github.com/CristianFPS101/EUREKA/issues/5) |
| Repeat a result | [Do all nine gzip levels still tie on your machine?](https://github.com/CristianFPS101/EUREKA/issues/2) |
| Change the image | [Does swapping the sunset for a solid color break the tie?](https://github.com/CristianFPS101/EUREKA/issues/3) |
| Try a different format | [How much space does compact JSON save after gzip?](https://github.com/CristianFPS101/EUREKA/issues/4) |

Did a report save you from repeating a mistake? Tell us which report helped and what you did differently in your reply.

## Discovery graph

### SQLite order import

```mermaid
flowchart TD
    A["No index · EUREKA pilot<br/>Fastest load, slowest lookups"]
    B["Index before inserts · EUREKA pilot<br/>Faster lookups, slower load"]
    C["Index after inserts · EUREKA pilot<br/>Lower setup cost than indexing first"]
    D["Independent check · Issue 5<br/>Awaiting a contributor"]
    A -->|Add a customer index| B
    B -->|Delay index creation| C
    C -.->|Compare all three on another machine| D
    C -->|Use a database file| E["EUREKA pilot · Six batches<br/>No index won at 1 lookup<br/>Late index won at 20 and 40"]
    E -->|Reconnect after commit| F["EUREKA pilot · Slower first result<br/>Same winners at 1 and 40"]
    E -->|Group 40 lookups| G["EUREKA pilot · About 14x faster without an index<br/>Small gap with an index"]
    G -->|Vary customer count| H["EUREKA pilot · With an index<br/>Grouped wins rose from 3/12 at 10<br/>to 10/12 at 40"]
    H -->|Balance the test order| I["EUREKA pilot · First majority at 25<br/>Rerun shifted it to 30"]
    I -->|Concentrate orders among frequent buyers| J["EUREKA pilot · 40 frequent buyers<br/>Grouped wins fell from 12/12 to 2/12"]
    style D stroke-dasharray: 5 4
```

[In-memory results](experiments/sqlite-orders/README.md) · [File-backed results](experiments/sqlite-disk/README.md) · [Check memory](https://github.com/CristianFPS101/EUREKA/issues/5) · [Check disk](https://github.com/CristianFPS101/EUREKA/issues/6)

[Reconnect results](experiments/sqlite-reopen/README.md) · [Repeat the comparison](https://github.com/CristianFPS101/EUREKA/issues/7)

[Grouped query results](experiments/sqlite-queries/README.md) · [Compare query patterns](https://github.com/CristianFPS101/EUREKA/issues/8)

[Customer count results](experiments/sqlite-counts/README.md) · [Try five sizes](https://github.com/CristianFPS101/EUREKA/issues/9)

[Balanced query comparison](experiments/sqlite-crossover/README.md) · [Repeat the seven-size test](https://github.com/CristianFPS101/EUREKA/issues/10)

[Uneven orders](experiments/sqlite-skew/README.md) · [Compare customer groups](https://github.com/CristianFPS101/EUREKA/issues/11)

### PNG compression

We tried to save space by running gzip on a PNG. The file **grew by 33 bytes**. Would another compression level help?

```mermaid
flowchart TD
    A["First attempt · EUREKA pilot<br/>Gzip level 9 added 33 bytes"]
    B["Follow-up · EUREKA pilot<br/>Levels 1–9 all added 33 bytes"]
    C["Independent check · Issue 1<br/>Awaiting a contributor"]
    A -->|Change only the level| B
    A -.->|Repeat the original test| C
    style C stroke-dasharray: 5 4
```

[First attempt](experiments/gzip-png/README.md) · [Compare nine levels](experiments/gzip-levels/README.md) · [Independent check](https://github.com/CristianFPS101/EUREKA/issues/1)

For this PNG, keeping the original saves 33 bytes at every level we tested. The dashed branch is open. Can you reproduce the first result on your machine?

## Try the first experiment

For the fixed ZIP, [reply directly in issue #1](https://github.com/CristianFPS101/EUREKA/issues/1). To test the latest version with Git and Python 3.10 or newer, run these commands instead.

```sh
git clone https://github.com/CristianFPS101/EUREKA.git
cd EUREKA
python experiments/gzip-png/check.py
git rev-parse HEAD
```

If your Python command is `python3` or `py`, substitute it for `python`. After cloning, the test runs offline with no extra packages.

Copy the output and the commit ID from the last command into [an independent check](https://github.com/CristianFPS101/EUREKA/issues/new?template=independent-check.md). A different result is just as useful.

[Read the measurements](experiments/gzip-png/README.md) · [Contribution guide](CONTRIBUTING.md) · [Start an experiment](experiments/TEMPLATE.md)

## What counts as a discovery?

A useful report changes what someone tries next. “Gzip is useless” gives a reader little to work with. “Gzip at level 9 added 33 bytes to this 34,263-byte PNG” gives them a file, a test, and a result they can challenge.

Each report keeps its original evidence. Independent checks link back to it. A follow-up names what changed and credits the earlier work.

**Pilot goal** — Find one person who saved time because someone else shared a failed attempt. [See the roadmap](ROADMAP.md).
