---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# C++ choices that define the contract
> Type: Implementation

## Ownership and lifetime

`Scene` owns its implementation with `std::unique_ptr`. The destructor is defined where `State` is complete at `src/Renderer.cpp:7-15`. The public interface requires callers to stop before destruction at `include/smoke/Renderer.h:6-18`. Destruction releases the members. It cannot finish a borrowed sink that is absent from the state.

## Templates and constraints

`Slots::each` accepts a visitor by value at `src/ObjectPool.h:39-41`. The submission lambda captures locals by reference at `src/Renderer.cpp:21-23`. Its current use is synchronous. Retaining the visitor for a later job would require new lifetime guarantees.

## Dispatch and abstraction

The visitor is a concrete lambda, listeners use `std::function` at `include/smoke/RenderSignal.h:6-10`, and the sink uses virtual dispatch at `include/smoke/IRenderBackend.h:4-9`. These choices put variability at traversal, registration and consumption respectively. No dispatch timings were measured.

## Failure behavior

The history rolls back a newly inserted list element if updating its map throws at `src/ShaderCache.h:20-22`. A full pipe returns false. A listener may throw after publication and before the Boolean returns at `src/Renderer.cpp:34-36`. These paths have different recovery obligations.

## Concurrency

The producer stores the packet before publishing the write position with release. The reader loads that position with acquire before copying. The reverse edge protects slot reuse after the read at `src/FrameRingBuffer.h:11-24`. This [memory ordering protocol](../../05-modern-cpp/concurrency/spsc-memory-ordering.md) applies to one writer and one reader. A group of separately published packets can still be incomplete.

## Resource cost

The ring is fixed size, but sorting, listener storage and the recent-material history can allocate. Moving the scan off-thread would require a stable scene snapshot or equivalent protection. The sample provides no evidence that allocation or dispatch is the limiting cost.
