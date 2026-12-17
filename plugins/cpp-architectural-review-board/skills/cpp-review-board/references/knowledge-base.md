# Maintaining the architecture knowledge base

Keep project observations, reusable principles and design judgments distinct. The documentation root defaults to `docs/technical-analysis`. Use UTF-8 with LF line endings, English headings and lowercase hyphenated names. One project can have many module studies.

## Create or resume a study

Run the following from the project root with the complete skill available. Set `skill` to the actual installation path. Capture the source revision before creating reports. If Git is unavailable use `none`. Include `-dirty` when relevant local changes exist.

```sh
skill=/absolute/path/to/skills/cpp-review-board
docs=docs/technical-analysis
python3 "$skill/scripts/init_kb.py" "$docs"
python3 "$skill/scripts/stamp_kb.py" "$docs" --project . --module project --init --scope "Simulation and worker boundaries"
python3 "$skill/scripts/stamp_kb.py" "$docs" --project . --module simulation --init --scope "State ownership across one simulation tick"
```

The initializer fills missing files. If a README exists, use `--force` to fill gaps. It never replaces existing documents. Stamping creates missing pages only with `--init`, preserves existing bodies and maintains the module's page listing. Use `--files index,architecture,execution-flow,design-review` for a focused study. Omit `.md`. The supplied templates include managed index blocks. Stamping links module and project pages automatically. Place manual additions outside those blocks. If an older index lacks them, add links manually.

Read the previous module index before resuming. Compare its revision with the current checkout. For a known clean commit use `git diff --name-only OLD_COMMIT HEAD -- MODULE_PATH`. Inspect uncommitted edits and new files too. With a dirty or missing baseline, recheck evidence directly. Use modification times only as a hint. Review affected call sites across module boundaries. If a claim changed, record the correction and the evidence. Stamp new date and revision explicitly on revised pages. Unspecified values are retained.

## Where information belongs

| Directory | Contents |
|---|---|
| `00-project-architecture` | `overall-architecture.md`, `module-overview.md` and `dependency-graph.md`. Cover the actual project and distinguish ownership from calls. |
| `01-architecture-design` | General principles of interfaces, separation of responsibilities and extension. |
| `02-design-patterns` | `creational`, `structural`, `behavioral` or `cpp-specific`. |
| `03-data-structures` | `fundamental`, `spatial`, `graph`, `cache` or `memory-layout`. |
| `04-algorithms` | `geometry`, `spatial`, `graph`, `rendering` or `optimization`. |
| `05-modern-cpp` | `templates`, `generic-programming`, `memory-management`, `concurrency` or `language-features`. |
| `06-technical-domains` | Subject directories such as `graphics`, `geometry`, `interaction`, `database` or `simulation`. |
| `07-module-case-studies` | One directory per module. Pick a stable short name. |
| `99-references` | `glossary.md` and `source-index.md`. |

Each numbered directory has an `index.md` linked from the root README. Every other page needs a Markdown link from its nearest enclosing index. A module index is linked from the case category index. Add subdirectories only as needed. Use README as the sole Markdown file at the root. Published reports can live outside the source tree. Always pass the correct source root with `--project`.

A complete module study has nine pages. Start with `index.md`, `architecture.md`, `core-abstractions.md` and `execution-flow.md`. Add `design-patterns.md`, `algorithms.md`, `data-structures.md` and `cpp-design.md`. Finish with `design-review.md`. Use the corresponding templates under `assets/`. The index records progress and a running findings table with one row per claim. Use these fields.

| # | Finding | Perspective | Evidence | Problem solved | Cost or risk | Confidence | Details |
|---|---|---|---|---|---|---|---|

Use Architecture, Patterns, Algorithms, Data structures or C++ in the perspective column. Cite `path/to/file.cpp:15-28` and the symbol. Use `Observed` or `[Inference]`. Link the relevant page in Details when it exists. Escape table pipes. For each open question, identify the missing evidence.

### Three placement questions

1. Would the statement hold in a different project? Put general explanations in 01–06. Put project-specific facts in 00 or 07.
2. Does the statement evaluate a choice? Record the evaluation in the module's design review, linked to the evidence.
3. Does the principle already exist under another name? Check the glossary and category indexes. Extend its project examples or create a page from `assets/theory-template.md`. Keep source code in the case documents. Use small independent illustrations for principles.

Every case link to a principle needs a link from that principle back to the exact referring case page. List these in “Uses in this project”. Link directly to files with relative paths.

## Metadata and labels

Stamp the three project pages and every module page including the module index. Use `project` for the project pages. A typical header looks like this.

```yaml
---
module: simulation
analysis_status: in-progress
analysis_date: 2026-01-15
source_revision: "abc1234"
analysis_scope: "One tick from job submission through state publication"
verification_status: unverified
---
```

Allowed progress values are `not-started`, `in-progress`, `complete` and `not-requested`. For source revision use a short Git hash with any dirty suffix, or `none`. Supply `--revision` and `--date` when refreshing earlier work. Set `analysis_scope` to one concrete, nonempty sentence.

Use `> Type: Implementation` directly under the title for 00 and 07, except `design-review.md` which takes `> Type: Assessment`. Use `> Type: Principle` for 01–06. Indexes, README and 99 need no type. Cite real project-relative files with forward slashes and one-based line numbers outside code fences. File names alone do not count. Wrap paths with spaces in backticks. Use `src/My File.cpp:4-9` for a range. Put historical references that no longer resolve in a fenced block, clearly marked as historical. The checker skips fenced text and HTML comments.

## Check and finish

```sh
python3 "$skill/scripts/check_kb.py" "$docs" --project .
python3 "$skill/scripts/stamp_kb.py" "$docs" --module simulation --project . --status complete --verification verified
python3 "$skill/scripts/stamp_kb.py" "$docs" --module project --project . --status complete --verification verified
python3 "$skill/scripts/check_kb.py" "$docs" --project .
```

For a partial review, repeat the same `--files` selection when stamping. Pass `--project .` when marking pages verified. The stamp command checks the report before applying that label. Stamp only completed, checked pages. A structural pass without the source root, or a manual inspection, warrants `partial`. Use `unverified` if unchecked. Use `verified` only after all seven checks pass. The checker validates document structure and citation coordinates. It cannot establish the meaning of the code, coverage of every path or runtime performance.

## Import legacy notes

Work on a copy unless asked to reorganize the originals. Identify old numbered directories outside the table above. Initialize the new layout in a separate root when the input uses incompatible labels.

1. For each module create only its index with `--init --files index --status not-started --scope "Imported notes"`. Register it in the category and README.
2. Check every old claim against the named symbol and lines. Record a matching claim as observed. For stale citations retain the old location as historical text, flag the claim as inferred and add an open question about the stale source. For missing citations search the repository for the exact symbol. Record a unique supporting match as “located during import”. If the claim cannot be substantiated, record what was searched and mark “source needed”. An assertion contradicted by current code stays explicitly disputed.
3. Carry across only the old claims. Write “Not documented in the original” for missing fields. Use plain names for pending detail pages. Link them when created.
4. Route principles into 01–06, adding a type and a backlink to the imported index. Preserve original qualifications. Archive completed old directories with a `.migrated` suffix if migration was requested. Never overwrite an existing archive or delete original material.
5. Check with `--project` and stamp the verification level. Keep status `not-started` until substantive review begins. The checker skips hidden paths and names ending in `.migrated` or `.bak`.

When changing the report format or scripts, rerun both cases in `evals/evals.json` and refresh the example.
