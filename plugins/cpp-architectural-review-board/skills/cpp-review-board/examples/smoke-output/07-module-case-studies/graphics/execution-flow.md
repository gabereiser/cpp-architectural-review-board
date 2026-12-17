---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# One missing marker joins two batches
> Type: Implementation

## Entry points and prerequisites

Start with an empty `Pipe`. Use one producer and one consumer, scheduling the consumer only after each call to `submit`. This interleaving requires no simultaneous access. Eight physical entries and one reserved position leave seven usable packets at `src/FrameRingBuffer.h:7-17`.

## Normal path

Six visible items produce six data packets and one marker at `src/Renderer.cpp:18-36`. The first data packet starts a batch. The marker closes it. An empty batch emits only a marker and opens nothing when the consumer is idle, as shown in `src/RenderThread.cpp:7-14`.

## Ordering and synchronization

The producer publishes each write independently. A poll copies one available packet before releasing the slot at `src/FrameRingBuffer.h:19-24`. Correct packet order still permits a partial logical operation.

## Overload, cancellation or failure

| Operation | Queue result | Sink result |
|---|---|---|
| Submit batch 3 with seven items | Data fills every usable position. Marker fails. Submission returns false. | No calls yet. |
| Poll until empty | All seven data packets leave. | `begin(3)`, seven draws, no finish. |
| Submit batch 4 with six items | All six data packets and the marker fit. Submission returns true. | Batch 3 is still active. |
| Poll until empty | The second marker closes the active batch. | Six more draws, one finish, no `begin(4)`. |

The consumer only checks `active` and `last` in `src/RenderThread.cpp:4-15`. The deterministic test in the release reproduces thirteen draws under batch 3. Another schedule can free a slot in time, which explains why light workloads may hide the issue.

## Shutdown and final state

After the second drain the flag is clear. Stopping after the first drain would leave the sink open. The default destructor at `src/Renderer.cpp:14-15` contains no draining protocol.

## Unresolved paths

A sink exception and host cancellation require separate policies. The [assessment](design-review.md) addresses the framing problem under normal callback returns.
