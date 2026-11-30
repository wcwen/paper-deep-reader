# Paper Deep Reader

[简体中文](README.md) | **English**

> A dual-track Skill for close reading and presenting academic papers. It handles research papers and review papers separately, uses a three-pass reading process to produce structured reading cards with PDF page evidence, and can derive presentation outlines and scripts from the same evidence base.

## Overview

Generic paper-reading templates often conflate research papers with review papers. Research papers require close scrutiny of the problem, contributions, methods, and experimental evidence. Review papers require careful reconstruction of the taxonomy, representative approaches, literature coverage, and open problems.

**Paper Deep Reader** separates these two reading tracks. It answers a track-specific set of 15 core questions after reading the paper, while maintaining clear boundaries among paper content, reader interpretation, and external sources. This prevents personal evaluations from being presented as author claims and prevents open problems reported in older surveys from being treated as current research gaps without verification.

Designed for agent environments that support the `SKILL.md` convention, the project can be used for:

- Close reading and structured literature notes;
- Analysis of methods, contributions, and experimental evidence chains;
- Reconstruction of survey taxonomies, representative approaches, and literature maps;
- Critical reading and analysis of limitations;
- Course or lab-meeting presentation outlines and scripts;
- Evidence-grounded connections between a paper and the reader's own research.

## Key Features

### 1. Separate Tracks for Research and Review Papers

| Dimension | Research paper | Review paper |
|---|---|---|
| Primary object | A new problem, method, model, dataset, or experimental finding | The collection, classification, comparison, and evaluation of prior work |
| Reading path | Problem → Challenge → Contribution → Method → Experiments → Limitations | Field → Taxonomy → Approaches → Comparison → Coverage → Open problems |
| Contribution analysis | Distinguish existing techniques, core contributions, and supporting designs | Distinguish taxonomic contributions from lists of individual methods |
| Evidence focus | Data splits, baselines, metrics, main results, ablations, and variability | Classification criteria, category relationships, representative studies, search process, and coverage |
| Presentation path | Problem—Challenge—Contribution—Evidence—Limitations—Implications | Field—Taxonomy—Approaches—Comparison—Open problems—Recent progress |

For hybrid papers, the Skill selects a track according to the paper's primary contribution and the user's reading goal. The user may explicitly override this choice.

### 2. Three-Pass Reading with 15 Questions

| Reading depth | Coverage | Intended use |
|---|---|---|
| Pass 1: Locate | Q1–Q5 | Identify the topic, research problem, central idea, and value of further reading |
| Pass 2: Understand | Q1–Q10 | Understand the method or taxonomy and make an initial assessment of credibility and research value |
| Pass 3: Examine | Q1–Q15 | Examine equations, experiments, ablations, literature coverage, limitations, and research implications |

“Read this paper closely” defaults to Pass 3, while “summarize this paper” defaults to Pass 1. Information not reported in the paper must be identified as such rather than inferred merely to complete the template.

### 3. Explicit Evidence Boundaries

Reading cards use three labels:

```text
【原文｜PDF第N页】  Facts, numerical results, and author claims from the paper
【推断】             Reader interpretations, evaluations, critiques, and research connections
【外部】             Information outside the paper, accompanied by a verifiable source
```

The labels are retained in Chinese because the bundled validator checks these exact markers. Additional rules include:

- Record PDF page numbers according to the pages actually read, adding printed page numbers when useful;
- Preserve data splits, metric definitions, experimental conditions, and numerical scopes;
- Write “not reported in the paper” when information is unavailable;
- Do not claim to have examined figures, tables, equations, or code that were not actually inspected;
- Distinguish author-acknowledged limitations from reader-inferred limitations;
- Verify open problems from older surveys against recent literature before describing them as current.

## Project Structure

```text
paper-deep-reader/
├── SKILL.md
├── README.md
├── README.en.md
├── example.md             # Real task, quantitative baseline, limitations, and reuse scenarios
├── cycle-log.md           # Iteration ledger and next-version levers
├── assets/                # Workflow diagram and visual rendering of actual terminal logs
├── examples/              # Dual-track cards, a negative example, and original logs
├── references/
│   ├── research-paper.md  # Three-pass framework and 15 questions for research papers
│   ├── review-paper.md    # Three-pass framework and 15 questions for review papers
│   ├── reading-card.md    # Seven-section structured reading-card template
│   └── presentation.md    # Track-specific presentation and script derivation rules
└── scripts/
    └── check_reading_card.py
```

`SKILL.md` contains only the core workflow. Detailed reading frameworks are loaded on demand to reduce unnecessary context usage.

## Quick Start

### 1. Clone the repository and reproduce the validation results

```bash
git clone https://github.com/wcwen/paper-deep-reader.git
cd paper-deep-reader

python3 scripts/check_reading_card.py examples/misa_research_reading_card.md --type research --depth 3
python3 scripts/check_reading_card.py examples/mml_survey_reading_card.md --type review --depth 3
```

Both positive checks should print `PASS`. You can also run a deliberately invalid example with missing page evidence and inference markers:

```bash
python3 scripts/check_reading_card.py examples/invalid_reading_card.md --type research --depth 3
```

This command should report two `ERROR` lines, print `FAIL`, and exit with status `1`. The original terminal outputs are preserved in [`examples/logs/`](examples/logs/).

### 2. Use the Skill in an agent

This repository publishes the Skill as source files. Import the complete `paper-deep-reader` directory in a client that supports local `SKILL.md` skills. Do not copy only `SKILL.md` while omitting `references/` and `scripts/`. The import interface, skill directory, and automatic triggering behavior depend on the client and should be verified during first use.

### 3. Inspect the course assessment materials

- [Field-test report](example.md)
- [Research-paper reading card](examples/misa_research_reading_card.md)
- [Review-paper reading card](examples/mml_survey_reading_card.md)
- [Iteration ledger](cycle-log.md)

## Usage

After importing the Skill, upload the full paper and use prompts such as:

```text
Read this paper closely. First determine whether it is a research paper or a review paper, then produce a Pass 3 reading card using the corresponding framework.
```

```text
Use the research-paper track for this article, focusing on its core contributions, experimental evidence, and ablation studies.
```

```text
Use the review-paper track to reconstruct this article's taxonomy, compare its technical approaches, and explain the boundaries of its literature coverage.
```

```text
Create a course presentation outline and a slide-by-slide script from this reading card. Keep all numerical results, terminology, and conclusions consistent.
```

If only a title or abstract is available, the Skill should provide an explicitly labeled preliminary reading rather than claim to have completed a full-paper analysis.

## Reading-Card Structure

Each reading card contains seven sections:

1. Bibliographic information and reading scope;
2. Pass 1 reading;
3. Pass 2 reading;
4. Pass 3 reading;
5. Limitations and critical assessment;
6. Research implications and next actions;
7. Evidence and source statement.

Only the questions for the selected track are retained. The two templates are not mechanically combined in a single reading card.

## Automated Validation

The project includes a validator that uses only the Python standard library. It checks required sections, paper type, PDF page evidence, source and inference markers, track-specific keywords, placeholders, and external-source statements.

Run the following commands from the skill directory:

```bash
# Research paper, Pass 3
python3 scripts/check_reading_card.py <reading-card.md> --type research --depth 3

# Review paper, Pass 3
python3 scripts/check_reading_card.py <reading-card.md> --type review --depth 3
```

A successful check ends with:

```text
PASS
```

Structural or evidence-marker problems are reported explicitly. The process exits with status `1` and ends with:

```text
FAIL
```

The validator checks basic structure and evidence conventions. It does not replace human assessment of reading accuracy, experimental interpretation, or whether a citation genuinely supports a conclusion.

## Tests Completed

| Test case | Type | Result |
|---|---|---|
| Hazarika et al., *MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis* | Research paper | Pass 3 reading card generated with 14 PDF page-evidence markers; validation passed |
| Baltrusaitis et al., *Multimodal Machine Learning: A Survey and Taxonomy* | Review paper | Pass 3 reading card generated with 25 PDF page-evidence markers; validation passed |
| Invalid sample with page evidence and inference markers deliberately removed | Negative test | Correctly reported two errors and returned `FAIL` |
| Independent smoke test after archive extraction | Package test | Both positive cases passed; the negative case was rejected as expected |

YAML frontmatter fields, skill-directory naming, internal Markdown links, and archive integrity were also checked. The test workflow did not run the paper authors' code, so reported results are not described as locally reproduced findings.

## Publishing on GitHub

To use the skill directory itself as the repository root, run:

```bash
git init
git add .
git commit -m "Initial release of paper-deep-reader"
git branch -M main
git remote add origin https://github.com/<your-github-username>/paper-deep-reader.git
git push -u origin main
```

Replace `<your-github-username>` with your GitHub username and confirm that the remote URL matches the repository you created. If the remote repository already contains commits, inspect them before proceeding; do not force-push over existing work.

## Scope and Limitations

- This project provides a reading workflow and quality controls; it does not replace the original paper.
- Generated facts, numerical results, and page references should still be spot-checked by the user.
- Recent progress and current research gaps require additional retrieval and cannot be inferred from an older paper alone.
- Automated validation covers structure and evidence markers, not academic peer review.
- The reading workflow and scripts have been tested. Import behavior and automatic triggering depend on the client environment and should be verified there.
