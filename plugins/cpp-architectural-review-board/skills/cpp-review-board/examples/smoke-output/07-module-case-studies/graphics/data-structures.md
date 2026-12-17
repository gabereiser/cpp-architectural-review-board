---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# How the scene stores and transfers data
> Type: Implementation

## Representations and owners

`Scene::State` holds three producer structures, a shared pipe and the consumer flag at `src/Renderer.cpp:7-13`. Their lifetimes coincide, but their access rules differ.

## Layout, growth and allocation

### Handle table and object pool

`Slots` stores optional items and versions together in a vector. A separate vector stores reusable indices at `src/ObjectPool.h:8-26`. An append may relocate cells. A key retains an index and version, never a borrowed cell pointer. See [versioned slots](../../03-data-structures/fundamental/generational-slot-pool.md).

### Ring buffer

`Pipe` owns eight packets in one array. The producer and consumer maintain separate atomic positions at `src/FrameRingBuffer.h:7-24`. One position distinguishes full from empty. The [single-producer ring](../../03-data-structures/fundamental/spsc-ring-buffer.md) therefore admits seven packets when empty. There is no individual packet allocation.

### Material history

`Recent` links a hash table of list iterators to an ordered list at `src/ShaderCache.h:7-26`. Hits splice a node to the front without changing its iterator. A miss can allocate even when storage was full. The [LRU structure](../../03-data-structures/cache/lru-cache-list-hash.md) stores IDs only.

## Mutation and index consistency

Erasing key (0, 1) releases the item and advances the version. Reuse creates (0, 2). An erase with the old key now fails. A maximal version causes retirement instead of wraparound at `src/ObjectPool.h:28-37`. A packet queued before erasure still contains its own data.

## Access cost and concurrency

Slot lookup by index is constant time. Appending to either vector has amortized constant cost. Scanning is linear in allocated cells. Only the pipe spans the two roles. Concurrent mutation of the object pool during traversal has no protection in this implementation.

## Evidence and open questions

The code does not establish cache miss rates. Measure slot occupancy, changes to retained vector capacity and allocation counts under realistic churn before adding a dense live index.
