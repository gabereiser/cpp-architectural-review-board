# Real-time C++ review

Choose the rows that could change the user's decision. Trace the baseline before suggesting replacements.

| Concern | Concrete test of the design |
|---|---|
| Frame phases | Walk tick N while work from N−1 still runs. Which buffers may each phase mutate? What permits the next reset? |
| Job cancellation | Cancel before enqueue, after dequeue and during execution. Distinguish a cancellation request from the point the last reader stops. |
| Arena ownership | Follow a reference through an allocator reset. Check object destruction, storage reuse, captured views, alignment and peak allocation. |
| Handles | Delete an entity, reuse the slot and deliver a late event. Determine how generation checks, snapshots and world IDs affect the result. |
| Backpressure | Saturate the queue exactly before a group boundary. Check whether a failed operation leaves a partial update and what retry does. |
| Determinism | Repeat identical inputs with different worker completion orders. Check reduction order, floating-point settings, iteration order, clocks and random streams. |
| Structural changes | Insert and erase during a traversal. Find the barrier that applies deferred commands and invalidates cached views. |
| Streaming | Unload an asset or region between request and completion. Who owns the result when the initiating world no longer exists? |
| Simulation and presentation | Skip a display update and advance simulation twice. Check which state is authoritative and when interpolated data can be discarded. |
| Shutdown | Stop producers while work is queued. Check draining, final callbacks, joining and destruction order. |

## Compare costs fairly

A design can lower total work and still lengthen the critical path. Separate serialized work, parallel work, waiting and memory traffic. Distinguish capacity from current occupancy and average cost from a rare spike. When proposing a measurement specify the workload, relevant hardware, build configuration, counter and acceptance criterion. Use existing budgets when available.

For a layout change, count the fields actually touched in a hot pass and also check writes, maintenance, random lookups and extra indirection. For a synchronization change, identify the ordering guarantee before comparing throughput. For a new abstraction, show a real caller that becomes simpler and identify where the complexity moves.
