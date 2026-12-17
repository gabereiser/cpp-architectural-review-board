# Verification guide

## Package

From the repository root, run `python3 -m unittest discover -s tests -v` with Python 3.9 or newer. The tests inspect both manifests, marketplace paths, skill resources, documentation, license and report checks. Two tests build the C++ examples when a compiler named `c++` is present. The reporting helpers use Python 3.9+ and its standard library. Reviews in chat require neither a compiler nor Python.

## Check the included report

Run these commands from the repository root.

```sh
skill=plugins/cpp-architectural-review-board/skills/cpp-review-board
python3 "$skill/scripts/check_kb.py" "$skill/examples/smoke-output" --project "$skill/examples/smoke-renderer"
```

Expect seven passes for links, indexes, page types, metadata, evidence, backlinks and source ranges. Omitting `--project` runs the six structural checks. The source check counts lines and verifies paths. It cannot confirm that a claim follows logically or that the reviewed revision is still current.

The [two evaluation prompts](../plugins/cpp-architectural-review-board/skills/cpp-review-board/evals/evals.json) cover a fresh review and a legacy import. Use a fresh output directory and a copy of the old notes. The tests model the report maintenance steps, including preserving a claim of higher scheduling priority as unverified. Interpretation of arbitrary prose remains a review task.

The [renderer regression](../tests/renderer_trace.cpp) exercises stale handles, an empty submission, sorting, culling, exact capacity and a lost end marker. It deliberately verifies that the documented failure occurs in the fixture. A passing test reproduces the issue.

## Installation

From a directory containing this checkout, use an isolated profile to try a local installation on macOS or Linux.

```sh
export CODEX_HOME="$(mktemp -d)"
codex plugin marketplace add ./cpp-architectural-review-board
codex plugin add cpp-architectural-review-board@cpp-review-board
codex plugin list -m cpp-review-board --json
```

Verify that the entry shows version 1.1.0, installed and enabled. Run the commands in a separate shell so your normal profile stays unchanged.

## Review quality

Try the following in a fresh session. For an independent check, give the agent only the [frame queue source](../examples/frame-queue/frame_queue.cpp), with the final assertions removed, and keep the worked assessment outside its workspace.

| Prompt | A useful result |
|---|---|
| Can input retry a rejected burst? | Follows the two ticks, identifies the partial write, compares count and whole-burst contracts and checks oversize handling. |
| Is this safe with two producers? | Limits the original conclusion to one thread, describes competing mutations and separates reservation from publication. |
| Will switching this container improve frame time? | Explains which accesses change, asks for relevant workload evidence and makes no unsupported timing claim. |
| Which part of our engine owns an unloading world? | Follows an actual request through outstanding jobs and reclamation, names thread and lifetime obligations, and distinguishes observed paths from assumptions. |

Only the package and executable checks are deterministic. Assess the reasoning in generated reports separately.
