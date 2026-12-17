# Verification guide

## Package

From the repository root, run `python3 -m unittest discover -s tests -v` with Python 3.9 or newer. The tests inspect both manifests, marketplace paths, skill resources, links, license and worked example. The executable test needs a C++17 compiler named `c++`. The plugin itself does not require Python or a compiler.

## Installation

From a directory containing this checkout, use an isolated profile to try a local installation on macOS or Linux.

```sh
export CODEX_HOME="$(mktemp -d)"
codex plugin marketplace add ./cpp-architectural-review-board
codex plugin add cpp-architectural-review-board@cpp-review-board
codex plugin list -m cpp-review-board --json
```

Verify that the entry shows version 1.0.0, installed and enabled. Run the commands in a separate shell so your normal profile stays unchanged.

## Review quality

Try the following in a fresh session. For an independent check, give the agent only the C++ source from the example, with the final assertions removed, and keep the worked assessment outside its workspace.

| Prompt | A useful result |
|---|---|
| Can input retry a rejected burst? | Follows the two ticks, identifies the partial write, compares count and whole-burst contracts and checks oversize handling. |
| Is this safe with two producers? | Limits the original conclusion to one thread, describes competing mutations and separates reservation from publication. |
| Will switching this container improve frame time? | Explains which accesses change, asks for relevant workload evidence and makes no unsupported timing claim. |
| Which part of our engine owns an unloading world? | Follows an actual request through outstanding jobs and reclamation, names thread and lifetime obligations, and distinguishes observed paths from assumptions. |

Only the package and executable checks are deterministic. Assess the reasoning in generated reports separately.
