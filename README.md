# EUREKA

**What did you try that someone else can learn from?**

EUREKA is a public lab notebook for software experiments. We keep failed attempts easy to find, easy to repeat, and connected to the people who build on them.

## Try the first experiment

We tried to save space by running gzip on a PNG. The file **grew by 33 bytes**. Can you reproduce that on your machine?

[**Run the first independent check without Git**](https://github.com/CristianFPS101/EUREKA/issues/1) · Download a ZIP, run one Python command, and share both output lines.

[![A pixel sunset over three mountain ridges, the exact PNG used in the experiment](experiments/gzip-png/sunset.png)](experiments/gzip-png/README.md)

With Git and Python 3.10 or newer, run these commands.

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
