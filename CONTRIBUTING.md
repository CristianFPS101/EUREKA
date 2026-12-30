# Contributing to EUREKA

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

Before merging, check that the input is available, the commands work, and the claim stays within the measurements. A missed target is a valid result.

Start each report at **Awaiting independent check**. A maintainer links each reviewable rerun under **Related work**, credits the tester, and updates the status.

- **Reproduced** means another person met the report's agreement rule using the same test.
- **Disputed** means a comparable rerun disagreed. Keep both results visible while the discrepancy remains open.
- **Blocked** describes a rerun that could not finish. It does not change the report's status.

An author rerunning their own test is a self-check. A changed experiment gets its own report.
