---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Which collaborations change independently?
> Type: Implementation

## Collaborations at a glance

| Mechanism | Participants | Evidence | Cost |
|---|---|---|---|
| [Private implementation](../../02-design-patterns/cpp-specific/pimpl-idiom.md) | `Scene` owns an opaque `State` | `include/smoke/Renderer.h:8-13` and `src/Renderer.cpp:7-15` | One allocation and an out-of-line destructor |
| [Backend abstraction](../../02-design-patterns/structural/backend-abstraction.md) | `Consumer` invokes `Sink` | `include/smoke/IRenderBackend.h:4-9` and `src/RenderThread.cpp:7-14` | The sink and caller must agree on sequencing |
| [Observer](../../02-design-patterns/behavioral/observer-pattern.md) | `Scene::submitted` invokes stored callables | `include/smoke/RenderSignal.h:5-10` and `src/Renderer.cpp:34-36` | Inline listener work and lifetime constraints |

## Participants and selection

The host chooses the output object by passing a reference into `Scene::pump`. The library includes a no-op implementation at `src/OpenGLBackend.cpp:4-8`. A second implementation can record every callback without changing the producer. The presence of this interface alone does not establish independently varying abstraction hierarchies.

## A worked interaction

When a closing marker fails, `Notice::publish` immediately delivers false to its listeners. A later poll can still call the sink with previously accepted packets. The listener has information about the submission attempt. It cannot infer that the consumer dropped all work or finished executing it.

## What each pattern costs

Removing the private state would expose more implementation types in the header. A direct sink call from the producer would change scheduling and eliminate the queue. Replacing the observer list with the return value preserves admission feedback to the caller but changes how other consumers learn about attempts.

## Evidence and open questions

The fixture provides no unsubscribe token or callback exception policy. Inspect the host before assuming that captures outlive the scene or that all listeners run after an exception.
