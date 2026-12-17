# Data structures and memory layout

Find where durable state and frame-local scratch space live. Read the field declarations, constructor, mutators and actual traversal. Distinguish logical identity, physical address, storage duration and synchronization.

For each important container record the following.

- Keys, values, size, ownership, allocation policy, growth and reclamation. Check empty, peak and churn behavior.
- Contiguity, padding, alignment, allocator, indirection and hot or cold fields. Compare array-of-structures with structure-of-arrays using fields touched in one real pass. Label unmeasured sizes as estimates.
- Invariants across containers. On insertion, erase, move or rollback, track every counter, free list, lookup table, index and cached pointer.
- Iterator and reference stability. Follow one retained view through vector growth, slot reuse and arena reset. Check generation wraparound and stale handles.
- Readers, writers and publication order. For a queue, establish producer count, effective capacity, full policy, payload ownership, wraparound and shutdown. For a cache, find eviction consequences for clients.
- Lookup, insertion, removal and traversal cost including the work to keep indexes consistent. Explain which cost drives the design under the observed workload.

Show one concrete mutation and the affected invariant. A pool can move objects. A contiguous allocation can still have a poor access pattern.
