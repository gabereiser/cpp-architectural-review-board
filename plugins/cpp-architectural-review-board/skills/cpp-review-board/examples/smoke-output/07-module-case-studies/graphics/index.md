---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Graphics submission and consumption

## Ten-minute overview

The producer turns live objects into ordered packets. The consumer translates packets into calls on a borrowed sink. Three decisions explain the architecture. Versioned keys let slots be reused. Value packets detach queued work from mutable scene objects. A separate closing packet makes batch framing depend on spare capacity.

**Start with the [design assessment](design-review.md).** It explains why seven visible objects plus a closing marker can leave two batches sharing one begin call.

## Progress

The study covers the library, default build target and a deterministic saturation trace. Driver behavior and concurrent stress testing remain outside the scope.

## Findings

| # | Finding | Perspective | Evidence | Problem solved | Cost or risk | Confidence | Details |
|---|---|---|---|---|---|---|---|
| 1 | The host drives both sides | Architecture | `include/smoke/Renderer.h:6-18` | Explicit scheduling | Host coordinates teardown | Observed | [Contract](architecture.md) |
| 2 | State lives behind an owning pointer | C++ | `src/Renderer.cpp:7-15` | Hides private layout | Extra allocation | Observed | [C++](cpp-design.md) |
| 3 | A key includes a version | Data structures | `src/ObjectPool.h:28-37` | Detect stale erases | Retired slots remain allocated | Observed | [Storage](data-structures.md) |
| 4 | Sparse traversal visits all slots | Algorithms | `src/ObjectPool.h:39-41` | No live index to maintain | Cost tracks peak slots | Observed | [Traversal](algorithms.md) |
| 5 | Visibility uses an expanded cube | Algorithms | `src/Frustum.h:6-9` | Early rejection | Corner false positives | Observed | [Filter](algorithms.md) |
| 6 | A 64-bit key combines three fields | Algorithms | `src/RenderQueue.cpp:5-13` | Single comparison | Depth ties | Observed | [Order](algorithms.md) |
| 7 | The history retains four IDs | Data structures | `src/ShaderCache.h:14-26` | Tracks recent use | Node and hash storage | Observed | [Cache](data-structures.md) |
| 8 | Publication copies packet values | C++ | `src/FrameRingBuffer.h:11-24` | No scene borrow | Single writer and reader | Observed | [Concurrency](cpp-design.md) |
| 9 | A listener receives the producer result | Patterns | `src/Renderer.cpp:34-36` | Inline notification | Callbacks can throw | Observed | [Observers](design-patterns.md) |
| 10 | The closing marker can fail separately | Architecture | `src/Renderer.cpp:27-36` | Delimits a variable batch | Missing boundary | Observed | [Trace](execution-flow.md) |
| 11 | Only the active flag controls a new begin | Architecture | `src/RenderThread.cpp:7-14` | Minimal consumer state | Cross-batch mixing | Observed | [State](core-abstractions.md) |

## Open questions

May the host drop a complete batch? Is there a maximum visible count? Must shutdown drain pending work? The answers determine the admission policy.

## Module pages

<!-- pages:start -->
| Page | Question | Status |
|---|---|---|
| [architecture.md](architecture.md) | Which decisions belong here? | complete |
| [core-abstractions.md](core-abstractions.md) | Who owns and changes each object? | complete |
| [execution-flow.md](execution-flow.md) | What happens to one request? | complete |
| [design-patterns.md](design-patterns.md) | How do the participants collaborate? | complete |
| [algorithms.md](algorithms.md) | What determines the work and the result? | complete |
| [data-structures.md](data-structures.md) | How does storage affect access and updates? | complete |
| [cpp-design.md](cpp-design.md) | Which C++ choices shape the contract? | complete |
| [design-review.md](design-review.md) | What should change or stay the same? | complete |
<!-- pages:end -->

## Related principles

Follow the links in each study for reusable explanations. The [glossary](../../99-references/glossary.md) defines the vocabulary.
