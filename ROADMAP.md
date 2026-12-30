# EUREKA roadmap

**First milestone** — A stranger can reproduce a failed experiment, improve it, and credit the original contributor.

Start with one public GitHub repository. Use Markdown, issues, and pull requests until contributors need more.

## 0. Foundation

- [x] Define [EUREKA's mission](README.md) and the pilot goal.
- [x] Create a [report template](experiments/TEMPLATE.md) and [contribution guide](CONTRIBUTING.md).
- [x] Define how to credit contributors and handle conflicting results.

## 1. Publish one useful failure

- [x] Ask whether compressing an already compressed PNG makes it smaller.
- [x] Publish a reusable sample, exact commands, tool versions, expected outcome, and measured byte counts.
- [x] Record [what happened](experiments/gzip-png/README.md) and explain what someone should try next.

## 2. Get an independent check

- [x] Create an issue template for the original experiment link, setup, steps, measurements, and conclusion.
- [x] Open [the first independent check](https://github.com/CristianFPS101/EUREKA/issues/1) with a tested ZIP download and one command.
- [ ] Have a second person rerun the experiment from the published instructions alone.
- [ ] Link both reports and label the result reproduced or disputed. Keep disagreements visible.

## 3. Show how one attempt leads to another

- [ ] Change one variable, such as the input file format. Keep the originals available for comparison.
- [ ] Draw a small Mermaid graph in the README linking the first attempt, independent check, and follow-up.
- [ ] Credit each contributor beside their result.

## 4. Open the pilot

- [ ] Publish a five-minute contribution guide and three open questions.
- [ ] Collect five experiment reports from at least three people.
- [ ] Ask who avoided repeating a mistake and which report helped. Publish the first concrete example.

**Decision point** — Build a searchable website only when contributors struggle to find related attempts. Until then, improve the examples and instructions.
