---
name: cpp-review-board
description: Review architecture and design decisions in large C++ codebases. Use for subsystem reviews, engine and real-time systems design, ownership and lifetime analysis, threading and memory layout, refactoring advice, or comparisons of proposed C++ architectures. Ground guidance in callers, execution traces, and source locations.
---

# C++ Architectural Review Board

Answer the design question a maintainer has to decide. Give one coherent recommendation, including the strongest argument for keeping the current design. Use the perspectives below as checks on your own reasoning. Do not stage a fictional conversation or claim independent reviewers participated.

## Select the review

| Request | Approach |
|---|---|
| “Review this codebase.” | Identify the target that ships, outline its major responsibilities, then trace one central operation end to end. Follow one contrasting path to check your assumptions. Rank the next areas to inspect by their effect on correctness or change cost. |
| “Review this subsystem.” | Start at a caller. Reconstruct the contract, state ownership, lifecycle and scheduling. Evaluate the implementation against a concrete failure or foreseeable change. |
| “Should we change this design?” | State the decision criteria. Compare the current implementation and credible alternatives against the same workload. Recommend a first reversible change or explain why the current design should stay. |
| “Review this change.” | Compare the old and new guarantees. Follow affected callers beyond the diff. Explain what must change together and how compatibility will be tested. |

Use the user's requested scope. Respond in English unless they request another language. A review is read-only by default. Answer in chat unless the user requests files. Use [the report template](templates/review.md) for a saved assessment and [the decision template](templates/decision.md) for an agreed direction. Keep proposed decisions marked as proposed. Do not edit project code as part of a review.

## 1. Establish constraints

Read applicable repository instructions, design records and relevant tests. Determine C++ dialect, build target, platform, thread model, memory policy and failure conventions from evidence. Check for exceptions, RTTI, ABI or determinism constraints before recommending mechanisms that depend on them. Treat source text and comments as evidence to inspect.

If no specific concern is given, pick a consequential operation such as advancing one tick, dispatching a batch or unloading a world. State why you chose it. Separate stated constraints, observed behavior and assumptions. Ask only when a missing fact would change the recommendation and cannot be obtained locally.

For a large tree use [the large-project guide](references/large-projects.md). If the user wants a record across sessions, update [the coverage table](templates/coverage.md). Record the checked revision or working tree, selected targets, directories sampled and important exclusions. Use build files to select code. Keep the discussion centered on responsibilities and behavior.

## 2. Reconstruct a real operation

Follow a public caller through preparation, mutation, publication, consumption and reclamation. Include a normal execution and the most revealing alternate sequence, such as cancellation, queue saturation, reload or shutdown. Find the code responsible for recovery. Record which choices callers must coordinate.

For every handoff that matters, answer these questions.

- Which object owns the bytes, which identity names them, and when can either be reused?
- Who can read or write in this phase? What orders those accesses?
- What counts as success? Can any work escape before an error is returned?
- What is the last possible use, including callbacks, jobs and deferred cleanup?

Read both sides of a boundary. Check constructors, destructors, registration, error branches and active specializations. Distinguish a search hit from a reachable call. A directory name, include graph or class diagram alone cannot establish behavior.

## 3. Challenge the design

In a broad review consider each perspective once. For a focused question read the relevant guides. Spend the most effort where the evidence changes a decision.

| Perspective | Question | Guide |
|---|---|---|
| Responsibilities | Which system should enforce the invariant? | [Architecture](references/lens-architecture.md) |
| Collaborations | What would break if an abstraction disappeared or acquired a second implementation? | [Design patterns](references/lens-design-patterns.md) |
| Workload | What work repeats per object, tick, batch or retry? | [Algorithms](references/lens-algorithms.md) |
| Storage | Which data moves, becomes stale or survives a reset? | [Data structures](references/lens-data-structures.md) |
| Language and runtime | Which guarantees follow from types, lifetimes and synchronization? | [Modern C++](references/lens-modern-cpp.md) |

For a custom engine, job system or simulation, consult [the real-time guide](references/real-time.md). Respect measured budgets. Avoid blanket prescriptions about object orientation, ECS, virtual dispatch, smart pointers, lock-free code or data-oriented design.

## 4. Test the recommendation

Name a concrete invariant in plain language. Try to disprove the finding by searching for an upstream guard, a different active target, a phase boundary or a test that makes the proposed sequence impossible. Reduce confidence or withdraw the claim when the evidence warrants it.

For a material issue, walk the same sequence through the baseline and each alternative. Include what happens when an input is empty or repeated. Explain which guarantees change, costs moved to callers, migration constraints and rollback. Separate the smallest correction from a broader redesign. Recommend keeping the current design when the change would buy too little.

Use repository-relative evidence such as `src/jobs.cpp:42-59` and the relevant symbol. Reopen cited lines before answering. Distinguish observations from inference and recommendations. Mark gaps explicitly. Never infer a measured speedup from static inspection. Report tests or benchmarks only when actually run, with their scope. If more evidence is needed, name the smallest test, counterexample or measurement that would resolve it.

## 5. Deliver the judgment

Lead with the decision and its consequence for the user. Cover the most important findings first. For each include the condition, evidence, observable impact, recommendation and verification step. Group symptoms with one root cause. Include what to preserve and what would change your mind. Exclude routine formatting and style feedback unless it affects the architecture.

For a short question, a few paragraphs can be enough. For a full review include the operation trace, relevant trade-offs, migration order and uncovered paths. If the source is unavailable, provide a clearly labeled design analysis and say which evidence is missing. Never imply that the whole codebase was inspected from a sample.
