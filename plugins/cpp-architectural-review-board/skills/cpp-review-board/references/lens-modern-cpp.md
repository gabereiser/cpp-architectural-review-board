# C++ decisions that shape the architecture

Read the build's language standard and flags. For each material feature trace a real use through declaration, call and destruction. Focus on choices that change the contract or cost.

1. **Ownership and lifetime.** Track value semantics, RAII, custom deleters, raw observers, spans, reference captures, handle reuse and moved-from states. What ends each borrow? Check teardown with queued jobs.
2. **Templates and constraints.** Identify actual instantiations, concepts, policies and specialization boundaries. Check required type properties, generated code and where recompilation spreads.
3. **Dispatch and abstraction.** Compare virtual dispatch, tagged alternatives, function pointers, templates, type erasure and Pimpl for a specific change. Account for ABI, inlining opportunities, binary size, diagnostics and allocation. A template alone establishes no speed advantage.
4. **Failure behavior.** Follow exceptions, assertions, return values, partial initialization and cancellation to the recovery owner. Check the project's actual build settings and destructor behavior.
5. **Concurrency.** Identify the relevant synchronization or ownership transfer. For atomics, describe the writes made visible, the read that observes them and the reuse protocol. Separate visibility, exclusivity, progress and object lifetime.
6. **Resource cost.** Look for hidden copies, allocations, arena resets, custom alignment, aliasing assumptions, object lifetime in raw storage and cache sharing. Check evidence before claiming a hot path.

State which alternative preserves the contract and where its costs appear.
