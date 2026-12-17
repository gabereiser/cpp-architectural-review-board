---
module: project
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "Packet admission and consumption in the C++17 sample"
verification_status: verified
---
# Subsystem guide
> Type: Implementation

The [graphics module](../07-module-case-studies/graphics/index.md) is the only module in the sample. The following responsibilities live inside the same library.

| Responsibility | Owner | Public effect | Evidence |
|---|---|---|---|
| Object identity | `Slots` | Reject stale keys on erase | `src/ObjectPool.h:16-38` |
| Submission | `Scene` | Collect, sort, update recent materials and attempt delivery | `src/Renderer.cpp:18-36` |
| Transport | `Pipe` | Accept or reject a single packet | `src/FrameRingBuffer.h:7-24` |
| Batch boundaries | `Consumer` | Invoke sink callbacks on the polling side | `src/RenderThread.cpp:4-15` |
| Output | Host-supplied `Sink` | Receive begin, draw and finish | `include/smoke/IRenderBackend.h:4-9` |

## Test double

The included `NullSink` has empty overrides at `src/OpenGLBackend.cpp:3-8`. The library accepts a sink by reference. The verification test injects a recording sink to observe call order. No production backend was analyzed.
