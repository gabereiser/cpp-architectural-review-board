# Write for a C++ maintainer new to the subsystem

State what the system does, how it works and the decision that matters in the opening paragraph. A reader should be able to explain who owns the state, who can mutate it and when it is safe to release.

1. Organize sections around concrete questions. Prefer “When may the arena reset?” to “Memory”.
2. Explain a new term on first use and record aliases in the glossary. Preserve exact source identifiers.
3. Use short sentences with named actors. Distinguish the thread that requests work from the thread that performs it.
4. Follow one concrete input across the boundary. Include an error, overload or teardown example. Describe which result the caller observes.
5. Make all reasoning readable without the code snippets. Use at most 15 lines per excerpt, introduced by the question it answers. Follow it with the implication. Prefer a source citation over a long quotation.
6. Use a small Mermaid flowchart for responsibilities, a sequence diagram for handoffs, a state diagram for transitions or a class diagram for at most ten relevant types. Label arrows precisely. Explain the takeaway in prose.
7. For each decision, name the problem, the benefit and the price. State whether a cost is intrinsic to the contract or specific to this implementation.
8. Label estimates and identify assumptions. Attribute timings and counts to actual data. Distinguish algorithmic work, allocation traffic, cache behavior and wall time.
9. Evaluate competing designs against the same input and constraints. Include empty, duplicate and repeated operations and account for the total work across a frame. Label hypothetical outcomes.
10. Keep observations in the implementation pages and judgment in the assessment. Mark uncertain intent `[Inference]`. State the test or information needed to resolve it. Correct earlier claims explicitly when evidence changes.

A concrete observation reads “The worker retains an index after the producer returns the slot to the free list.” A useful follow-up asks whether generation checks and the reclamation schedule cover every access. The presence of a handle alone cannot answer this.
