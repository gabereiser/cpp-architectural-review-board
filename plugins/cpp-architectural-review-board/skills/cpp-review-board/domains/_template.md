# Domain guide for another subsystem

Use this guide to direct a close reading. Add project-specific notes to the report. Keep the installed skill unchanged.

- **Purpose.** Which input becomes which output, and who observes a successful operation?
- **Vocabulary.** Record the domain terms and their source symbols. Identify competing meanings.
- **Trace.** Follow one common path and one boundary case. Identify authority, lifetime, scheduling, error propagation and resource budgets.
- **Choices.** Compare at least two plausible approaches against the same input, correctness constraints and cost model. Separate evidence from inference.
- **Neighbors.** Check the actual contract with callers and adjacent systems. Identify who detects and handles invalidation.
- **Documentation.** Put domain fundamentals in 06. Link algorithms, data structures and C++ mechanisms to the corresponding principles in 01–05. Keep project facts and judgments in the case study.

For a job system, trace enqueue, ownership transfer, worker wakeup, cancellation, completion and memory reuse. For a simulation, trace one tick and replay it. Locate the authority for time, ordering, random state, structural changes and snapshot publication.
