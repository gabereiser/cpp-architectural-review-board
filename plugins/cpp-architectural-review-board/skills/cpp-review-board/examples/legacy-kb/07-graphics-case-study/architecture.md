# Graphics team notes

- `Scene::State` holds the object pool, temporary entries, material history, pipe and consumer at `src/Renderer.cpp:7-13`.
- `Sink` provides virtual begin, draw and finish operations at `include/smoke/IRenderBackend.h:4-9`.
- `Consumer::step` polls a single packet per invocation at `src/RenderThread.cpp:4-6`.
- The consumer thread always runs at higher priority than the producer.
