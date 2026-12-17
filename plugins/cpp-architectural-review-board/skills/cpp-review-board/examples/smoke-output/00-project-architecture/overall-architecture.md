---
module: project
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "Packet admission and consumption in the C++17 sample"
verification_status: verified
---
# When a batch reaches the consumer
> Type: Implementation

The sample converts a scene into a bounded stream of packets. The producer can publish individual packets faster than the consumer reads them. That distinction between one packet and one complete batch determines what a successful call means.

## Who runs the simulation?

The host owns the schedule. It creates one `Scene`, makes changes, calls `submit` and drives `pump` on the consumer side. It must stop both callers before destruction. The public contract is in `include/smoke/Renderer.h:6-18`. There is no internal thread launcher in `src/Renderer.cpp:7-17`.

## Trace one update

1. The producer selects live items and builds a sorted temporary queue in `Scene::submit` at `src/Renderer.cpp:18-25`.
2. It emits one packet per accepted entry, then attempts a separate end marker. The return value combines the results at `src/Renderer.cpp:27-36`.
3. A successful poll delivers one packet. The consumer opens a batch lazily and closes it on the marker at `src/RenderThread.cpp:4-15`.

The [execution trace](../07-module-case-studies/graphics/execution-flow.md) shows a schedule that breaks framing. Read the [assessment](../07-module-case-studies/graphics/design-review.md) for alternatives.

## Coverage

This is the small C++17 library supplied with the skill. Paths in this report are relative to `examples/smoke-renderer`. The fixture exercises CPU ownership, ordering and buffering. Its [test double](module-overview.md) makes no driver calls. Device latency and the application's preferred overload policy remain unknown.
