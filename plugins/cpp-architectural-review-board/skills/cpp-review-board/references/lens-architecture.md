# Architecture and responsibilities

Start from a real consumer. Describe the request, the decision the module makes and what it hands to its neighbor. Inspect the public interface, implementation types and the target's construction code. Locate startup, ordinary service, failures, cancellation and teardown.

## Separate three questions

| Question | Evidence |
|---|---|
| What must be built together? | Target configuration, public headers, includes and platform selections. |
| Who causes work to happen? | Entry points, calls, callbacks, jobs, scheduling and completion. |
| Who can change or reclaim the data? | Constructors, factories, mutation sites, handoffs, fences, shutdown and destructors. |

Follow one state change through all three. A module can link a library while that library calls back into the module. A thread can hold a valid pointer without permission to mutate the pointee.

For each central type record responsibility, owner, lifetime, thread access, failure contract and caller obligations. Explain what the interface hides and what the caller still has to know. If callers must invalidate a private cache at the right time, the abstraction leaks a scheduling rule.

Trace a representative change such as canceling a job during shutdown. Which systems need to agree? Which single place could enforce the invariant? Look for a second configuration, empty input or a different consumer before declaring a path universal.

Use evidence for each arrow in an execution diagram. Distinguish guaranteed ordering from an order observed in one trace.
