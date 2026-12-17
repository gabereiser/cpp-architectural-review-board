<img src="plugins/cpp-architectural-review-board/assets/icon.png" width="80" alt="C++">

# C++ Architectural Review Board

A Codex plugin for reviewing large C++ systems, especially custom game engines and real-time code. Start with a design question. Get a recommendation grounded in the path that real data takes through your code, with file and line references, trade-offs and a way to test the decision.

**Example** A queue reports that a batch failed. Can the caller safely retry it? The [worked review](examples/frame-queue/review.md) follows two ticks, reproduces a duplicate event and compares three designs.

## Install in Codex

Use a current Codex CLI with plugin support.

```sh
codex plugin marketplace add gabereiser/cpp-architectural-review-board
codex plugin add cpp-architectural-review-board@cpp-review-board
```

Start a new session in your C++ project. Select **C++ Architectural Review Board** from the plugin picker or invoke its `$cpp-architectural-review-board:cpp-review-board` skill. To install from a downloaded release, extract the marketplace archive and replace the first command's GitHub slug with the path to the extracted folder containing `.agents/`.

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

## What runs

The plugin contains instructions, reference guides, templates and artwork. It registers no hooks, servers or external services. It uses the tools and permissions of the Codex session. Reviews default to read-only inspection and an answer in chat. Compiling the optional example requires a C++17 compiler.

[Read the skill](plugins/cpp-architectural-review-board/skills/cpp-review-board/SKILL.md) · [Check the package](docs/verification.md) · [MIT license](LICENSE)
