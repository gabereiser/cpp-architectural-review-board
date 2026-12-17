---
module: project
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "Packet admission and consumption in the C++17 sample"
verification_status: verified
---
# Three different relationships
> Type: Implementation

## Build

`CMakeLists.txt:3-6` compiles four implementation files into one C++17 target. The public include directory exposes the caller interface. The private include directory supplies the internal structures.

## Execution

```mermaid
flowchart LR
    P[Producer] -->|submit| S[Scene]
    S -->|send packet| Q[Pipe]
    S -->|report admission| N[Listeners]
    H[Consumer host] -->|pump| C[Consumer]
    C -->|poll| Q
    C -->|begin, draw, finish| B[Sink]
```

Polling drives the sink. The producer invokes listeners synchronously during submission, as shown by `src/Renderer.cpp:27-38` and `include/smoke/RenderSignal.h:6-10`. The sink calls appear in `src/RenderThread.cpp:4-14`.

## Ownership

`Scene::State` contains the object pool, scratch array, history, pipe and consumer at `src/Renderer.cpp:7-13`. The host provides the sink and decides when both sides stop. Compare the [lifetime rules](../07-module-case-studies/graphics/cpp-design.md) before changing the scheduler.
