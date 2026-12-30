# Contributing to EUREKA

**First time here?** [Run the sunset test and comment in issue #1](https://github.com/CristianFPS101/EUREKA/issues/1). The fixed ZIP identifies the revision. Paste both lines from your own run and mention any changes. No second issue is needed.

## Five-minute pilot

You need Python 3.10 or newer and a GitHub account to comment. No Git, extra packages, or pull request required.

**Minute 1 — Pick one question.** Open the issue you want to answer. Keep it open for your reply.

| Question | Command |
| --- | --- |
| [Do frequent buyers change which query wins?](https://github.com/CristianFPS101/EUREKA/issues/11) | `python experiments/sqlite-orders/compare_skew.py` |
| [Does the indexed crossover repeat?](https://github.com/CristianFPS101/EUREKA/issues/10) | `python experiments/sqlite-orders/compare_queries.py --crossover` |
| [When does grouping start to win?](https://github.com/CristianFPS101/EUREKA/issues/9) | `python experiments/sqlite-orders/compare_queries.py --sweep` |
| [Can one grouped query beat 40 lookups?](https://github.com/CristianFPS101/EUREKA/issues/8) | `python experiments/sqlite-orders/compare_queries.py` |
| [What changes after reopening SQLite?](https://github.com/CristianFPS101/EUREKA/issues/7) | `python experiments/sqlite-orders/check.py --compare-reopen` |
| [How many lookups pay for a file-backed index?](https://github.com/CristianFPS101/EUREKA/issues/6) | `python experiments/sqlite-orders/check.py --disk` |
| [When should SQLite build an index?](https://github.com/CristianFPS101/EUREKA/issues/5) | `python experiments/sqlite-orders/check.py` |
| [Do the nine levels tie?](https://github.com/CristianFPS101/EUREKA/issues/2) | `python experiments/gzip-png/check.py --compare-levels` |
| [What changes with a solid color?](https://github.com/CristianFPS101/EUREKA/issues/3) | `python experiments/gzip-png/check.py --flat --compare-levels` |
| [How much does compact JSON save?](https://github.com/CristianFPS101/EUREKA/issues/4) | `python experiments/gzip-json/check.py` |

**Minutes 2–3 — Run the test.** Download and extract the ZIP linked in your chosen issue. Each issue points to the version it tests. Open a terminal in the extracted folder containing `README.md`. Review the script linked in the issue. Run the command from your row. If needed, replace `python` with `py` on Windows or `python3` on macOS or Linux.

**Minutes 4–5 — Comment on your chosen issue.** Copy this outline into a comment. Include all the output, even if the result surprised you.

```text
I ran the linked pilot ZIP with these changes (or none):
My command:
My output, including the version line:
My answer to the question:
```

If you got stuck, share the first failing step and error instead. Remove private paths, names, and credentials. If a previous report saved you work, link it and tell us what you skipped.

The issue identifies the exact revision. A maintainer will link useful results back to the experiment and credit the contributor's public handle. One comment is enough for the pilot.

## Repeat an experiment

1. Pick a report, such as [gzip on a PNG](experiments/gzip-png/README.md). Read the code before running it.
2. Use the same input and settings. Save your output, including unexpected results.
3. Open an [Independent check](https://github.com/CristianFPS101/EUREKA/issues/new?template=independent-check.md). Include the report link, the commit ID from `git rev-parse HEAD`, and any differences in your setup.

If the instructions fail, choose **Blocked** and describe the first step that failed. That helps the next reader too.

## Add a new attempt

1. Look through [existing experiments](experiments/). If you changed an input, algorithm, or setting, make a follow-up and link the earlier report.
2. Copy [the template](experiments/TEMPLATE.md) to `experiments/short-descriptive-name/README.md`. Put the smallest useful test and input beside it.
3. Run the instructions from the repository root. Include the exact output, even when it contradicts your prediction.
4. Open a pull request. For a follow-up, add a link in the earlier report's **Related work** section. Leave its measurements intact.

Use public handles for credit. Share only material you have permission to publish. Remove credentials, private paths, and personal data from logs. Keep pilot tests local and safe to run without elevated permissions.

## Reviewing evidence

For a comment on issue #1, confirm that someone other than the original experimenter ran the pinned test. Check the version line, the 34,263-byte input, and the reported size change. Ask about missing details before assigning a status. Link the specific comment under **Related work** in the PNG report. Credit the public handle unless the tester opts out. Record the outcome in the discovery graph and roadmap.

Before merging, check that the input is available, the commands work, and the claim stays within the measurements. A missed target is a valid result.

Start each report at **Awaiting independent check**. A maintainer links each reviewable rerun under **Related work**, credits the tester, and updates the status.

- **Reproduced** means another person met the report's agreement rule using the same test.
- **Disputed** means a comparable rerun disagreed. Keep both results visible while the discrepancy remains open.
- **Blocked** describes a rerun that could not finish. It does not change the report's status.

An author rerunning their own test is a self-check. A changed experiment gets its own report.
