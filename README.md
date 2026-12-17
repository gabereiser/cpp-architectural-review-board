<img src="plugins/cpp-architectural-review-board/assets/icon.png" width="80" alt="C++">

# C++ Architectural Review Board

A Codex plugin for reviewing large C++ systems, especially custom game engines and real-time code. Start with a design question. Get a recommendation grounded in the path that real data takes through your code, with file and line references, trade-offs and a way to test the decision.

**See a full review** · [Nine-page subsystem study](plugins/cpp-architectural-review-board/skills/cpp-review-board/examples/smoke-output/07-module-case-studies/graphics/index.md) · [Design assessment](plugins/cpp-architectural-review-board/skills/cpp-review-board/examples/smoke-output/07-module-case-studies/graphics/design-review.md) · [All 35 report pages](plugins/cpp-architectural-review-board/skills/cpp-review-board/examples/smoke-output/README.md)

The example tracks a failed submission across two batches. Its seven data packets fit, but the end marker does not. The [execution trace](plugins/cpp-architectural-review-board/skills/cpp-review-board/examples/smoke-output/07-module-case-studies/graphics/execution-flow.md) shows how the consumer merges two batches. A [shorter example](examples/frame-queue/review.md) shows why retrying a failed operation can duplicate an event.

## Install in Codex

Use a current Codex CLI with plugin support.

```sh
codex plugin marketplace add gabereiser/cpp-architectural-review-board
codex plugin add cpp-architectural-review-board@cpp-review-board
```

Start a new session in your C++ project. Select **C++ Architectural Review Board** from the plugin picker or invoke its `$cpp-architectural-review-board:cpp-review-board` skill. To install from a downloaded release, extract the marketplace archive and replace the first command's GitHub slug with the path to the extracted folder containing `.agents/`.

### Upgrade from 1.0.0

```sh
codex plugin marketplace upgrade cpp-review-board
codex plugin add cpp-architectural-review-board@cpp-review-board
codex plugin list -m cpp-review-board --json
```

Verify that Codex reports version `1.1.0` as enabled and open a new session. For an offline checkout or standalone skill, see the [local installation checklist](plugins/cpp-architectural-review-board/skills/cpp-review-board/references/offline-setup.md).

## Ask a design question

> $cpp-architectural-review-board:cpp-review-board Review our job system. Follow a frame allocation through enqueue, cancellation, worker completion and arena reset. Who can safely reclaim it? Give me the smallest change that would make the contract explicit.

> $cpp-architectural-review-board:cpp-review-board Survey this engine. Trace a world unload while streaming jobs are in flight. Identify which decisions belong to which subsystem, rank the risks and tell me what to keep.

> $cpp-architectural-review-board:cpp-review-board Should we replace virtual dispatch in the animation update with a tagged union? Compare both designs against our actual callers, memory layout, extension requirements and frame budget. Flag anything that needs measurement.

## What a review covers

| Question | Evidence the skill looks for |
|---|---|
| Who owns the decision? | Callers, invariants, authoritative state and recovery paths |
| Is an abstraction earning its cost? | What changes when an implementation is added, removed or replaced |
| Where does work accumulate? | Work per tick, queue depth, retries, amortized costs and worst cases |
| What can become stale? | Storage reuse, allocation, invalidation, handles and borrowed views |
| Which C++ guarantees matter? | Lifetime, thread handoffs, dispatch, error policy and ABI constraints |

The board is one structured review with five perspectives. It gives a single judgment and explains what evidence could change it. For a large repository it identifies the targets and paths sampled. Ask for a saved assessment, coverage table or decision record when you want to continue across sessions.

## Generate a linked report

> $cpp-architectural-review-board:cpp-review-board Create a full linked architecture report for the job system in docs/technical-analysis. Trace allocation, scheduling, cancellation and teardown. Cover all five perspectives, compare alternatives and verify the source citations.

A full report has a project overview, nine pages per subsystem, reusable design notes, a glossary and a source index. The review records the source revision and separates observations, uncertain design intent and proposed changes. Use the [reporting guide](plugins/cpp-architectural-review-board/skills/cpp-review-board/references/knowledge-base.md) for partial studies, revision tracking, older documentation and manual commands.

> $cpp-architectural-review-board:cpp-review-board Resume the existing job-system report. Recheck changed call sites, update affected findings and tell me which conclusions changed.

> $cpp-architectural-review-board:cpp-review-board Verify the reports under docs/technical-analysis against this checkout. Report stale citations and broken links without editing anything.

## What runs

Reviews default to read-only inspection and a chat answer. The plugin registers no hooks, servers or external services. For linked reports, the optional Python 3.9+ helpers create the outline, maintain indexes and verify references. They use the standard library. Codex reads the source and writes the analysis. The checker validates file paths and line ranges. A maintainer still needs to judge whether a citation supports the claim.

[Manual checks](plugins/cpp-architectural-review-board/skills/cpp-review-board/references/checklist.md) are available without Python. Building either example requires a C++17 compiler.

[Read the skill](plugins/cpp-architectural-review-board/skills/cpp-review-board/SKILL.md) · [Check the package](docs/verification.md) · [MIT license](LICENSE)
