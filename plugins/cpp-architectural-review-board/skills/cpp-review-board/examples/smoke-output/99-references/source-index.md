# Source index

Paths are relative to the example source directory. Start at the [module index](../07-module-case-studies/graphics/index.md).

| Source path | Key symbols | Responsibility | Related study |
|---|---|---|---|
| `CMakeLists.txt` | `frame_sample` | Library configuration | [Target](../00-project-architecture/dependency-graph.md) |
| `include/smoke/Renderer.h` | `Scene` | Public operations | [Ownership](../07-module-case-studies/graphics/cpp-design.md) |
| `include/smoke/RenderObject.h` | `Item`, `Key`, `Packet` | Value types | [Types](../07-module-case-studies/graphics/core-abstractions.md) |
| `include/smoke/IRenderBackend.h` | `Sink` | Output callback contract | [Patterns](../07-module-case-studies/graphics/design-patterns.md) |
| `include/smoke/RenderSignal.h` | `Notice` | Admission callbacks | [Patterns](../07-module-case-studies/graphics/design-patterns.md) |
| `src/Renderer.cpp` | `Scene::submit` | Producer | [Flow](../07-module-case-studies/graphics/execution-flow.md) |
| `src/RenderThread.cpp` | `Consumer::step` | Consumer | [Flow](../07-module-case-studies/graphics/execution-flow.md) |
| `src/FrameRingBuffer.h` | `Pipe` | Single-packet publication | [Storage](../07-module-case-studies/graphics/data-structures.md) |
| `src/ObjectPool.h` | `Slots` | Identity and reuse | [Storage](../07-module-case-studies/graphics/data-structures.md) |
| `src/ShaderCache.h` | `Recent` | Material history | [Storage](../07-module-case-studies/graphics/data-structures.md) |
| `src/RenderQueue.h`, `src/RenderQueue.cpp` | `Entry`, `project`, `arrange` | Ordering | [Algorithms](../07-module-case-studies/graphics/algorithms.md) |
| `src/Frustum.h` | `visible` | Early exclusion | [Algorithms](../07-module-case-studies/graphics/algorithms.md) |
| `src/OpenGLBackend.cpp` | `NullSink` | Test double | [Modules](../00-project-architecture/module-overview.md) |
