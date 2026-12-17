# Rendering as a C++ subsystem

Start with a frame request. Trace the C++ representation and its owners through collection, preparation, submission, completion and reclamation. Use the selected backend only where its contract affects the design.

## Reconstruct one frame

1. Identify the thread that owns the window, surface or context. Trace initialization, handoff, resize, loss and teardown. Check which state belongs to a view and which is shared.
2. Follow an object's geometry and material. Who owns the original data, the upload payload and the resident resource? What gets rebuilt after one small edit?
3. Find the visibility filter and ordering policy. Identify the coordinate convention, sort fields, identifier widths, tie handling, transparent ordering and criteria for batching.
4. Check state tracking, program selection, caching, invalidation and eviction. Does an external consumer have permission to change state behind the cache?
5. Trace a command from production to execution. Separate submission success, worker consumption, device completion and presentation. Look for stale references to transient storage.
6. Check the end of a frame with no objects, a full queue, a missing command, a disabled pass or shutdown while work remains. Determine what restores the next frame's invariants.
7. Follow destruction through deferred cleanup. Distinguish wrapper destruction, enqueuing a release and the final safe reuse of storage. Verify cleanup when the backend changes or becomes unavailable.

## Compare designs

| Choice | Question to resolve |
|---|---|
| Immediate execution or retained commands | What can be culled, reordered or batched without changing visible results? |
| Shared scene or immutable snapshot | Which mutations can race processing and what does copying cost? |
| State reset or cache | Who invalidates cached assumptions and how is drift detected? |
| Direct reference or generation-checked handle | Does the chosen representation outlive every asynchronous reader? |
| Caller thread or worker | What are the latency, queue capacity, overload and shutdown contracts? |
| Hierarchy or flat storage | How do update frequency and traversal order affect work? |

Check how input picking and multiple views interact with shared state. Identify the real measurement points for CPU work, waiting and completion. A stub cannot establish device cost. Put domain explanations in `06-technical-domains/graphics`, sorting and culling in 04, and ownership or concurrency mechanisms in 05.
