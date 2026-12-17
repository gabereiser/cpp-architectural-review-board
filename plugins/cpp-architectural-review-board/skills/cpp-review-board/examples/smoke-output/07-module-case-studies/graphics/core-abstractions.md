---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Who can still use an object?
> Type: Implementation

## Responsibilities and public operations

| Type | Controls | Borrowing rule |
|---|---|---|
| `Scene` | The lifetime of the implementation | Both callers stop before destruction, `include/smoke/Renderer.h:6-18` |
| `Slots` | Each optional item and its version | The traversal sees an item only while visiting a live cell, `src/ObjectPool.h:39-41` |
| `Entry` | A sort key and material copy | Rebuilt at the next submit, `src/RenderQueue.h:6-9` and `src/Renderer.cpp:20-24` |
| `Packet` | Values crossing the queue | No reference to a scene cell, `include/smoke/RenderObject.h:12-16` |
| `Consumer` | One active flag | Borrows the caller's sink during a step, `src/RenderQueue.h:13-16` |

## Construction, mutation and destruction

`Scene::State` owns its members by value at `src/Renderer.cpp:7-15`. Construction allocates the implementation. Erasing a scene item cannot change an already copied material ID. It also cannot revoke a packet already sent.

## Invariants and invalidation

The generation in a key protects a request to erase a reused slot. It does not pin an address. The active flag records whether the sink has an open batch. It stores no batch identifier, so the next data packet cannot establish that the previous marker was lost.

## Extension points and caller obligations

The host implements the sink and installs notification callbacks. Neither path transfers sink ownership. Listener registration must finish before submission and callbacks must leave the list intact at `include/smoke/RenderSignal.h:5-10`.

## Evidence and open questions

The [execution trace](execution-flow.md) exercises the active flag under saturation. No sample code establishes whether a production sink can recover from a missing finish call.
