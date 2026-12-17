---
name: cpp-review-board
description: Review architecture and design decisions in large C++ codebases. Use for subsystem reviews, engine and real-time systems design, ownership and lifetime analysis, threading and memory layout, refactoring advice, or comparisons of proposed C++ architectures. Also use to create, resume, import and verify English architecture reports with source citations.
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

For a linked report, a knowledge base, an import or a verification request, use section 6 as well. Reserve the single-page templates above for standalone documents. Treat an explicit documentation request as permission to write the requested report, never as permission to change the implementation.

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

Read the domain guide that matches the operation. Use [geometry](domains/geometry-engine.md) for coordinates, collision or spatial queries, [interaction](domains/interaction-engine.md) for input, picking and undo, [storage](domains/database-engine.md) for persistence, and [rendering](domains/rendering-engine.md) for command and resource lifetime. Use [the general guide](domains/_template.md) for other systems. Combine guides where a contract crosses two systems.

## 4. Test the recommendation

Name a concrete invariant in plain language. Try to disprove the finding by searching for an upstream guard, a different active target, a phase boundary or a test that makes the proposed sequence impossible. Reduce confidence or withdraw the claim when the evidence warrants it.

For a material issue, walk the same sequence through the baseline and each alternative. Include what happens when an input is empty or repeated. Explain which guarantees change, costs moved to callers, migration constraints and rollback. Separate the smallest correction from a broader redesign. Recommend keeping the current design when the change would buy too little.

Use repository-relative evidence such as `src/jobs.cpp:42-59` and the relevant symbol. Reopen cited lines before answering. Distinguish observations from inference and recommendations. Mark gaps explicitly. Never infer a measured speedup from static inspection. Report tests or benchmarks only when actually run, with their scope. If more evidence is needed, name the smallest test, counterexample or measurement that would resolve it.

## 5. Deliver the judgment

Lead with the decision and its consequence for the user. Cover the most important findings first. For each include the condition, evidence, observable impact, recommendation and verification step. Group symptoms with one root cause. Include what to preserve and what would change your mind. Exclude routine formatting and style feedback unless it affects the architecture.

For a short question, a few paragraphs can be enough. For a full review include the operation trace, relevant trade-offs, migration order and uncovered paths. If the source is unavailable, provide a clearly labeled design analysis and say which evidence is missing. Never imply that the whole codebase was inspected from a sample.

## 6. Produce or verify a linked report

For a verification-only request run the checker on the existing documents and report failures without rewriting pages. For an import follow the legacy intake procedure in [the reporting guide](references/knowledge-base.md). Do not invent new findings during an import.

For a full study, read the reporting guide and [writing standard](references/writing-standard.md). Use the directory containing this SKILL.md as the skill root. Use the requested output path or default to `docs/technical-analysis/` under the project. Keep generated notes outside the installed plugin. Before resuming, read existing decisions, glossary, module index, source revision and current changes. Preserve supported findings and record corrections.

1. Use [init_kb.py](scripts/init_kb.py) for missing indexes and [stamp_kb.py](scripts/stamp_kb.py) for the project and module pages. The scripts prepare documents. Supply the analysis yourself from the actual source.
2. Document the boundary, abstractions and execution path. Update the module findings table with each new fact and its source location. Review every significant abstraction from the five perspectives above. Record exclusions with their scope and reason. For a focused request, create just the index and relevant pages.
3. Write reusable explanations once, linking from project observations and back. Update the category indexes, project overview, glossary and source index. Keep design judgments in the assessment. Compare alternatives on the same input and identify what to preserve.
4. Use [check_kb.py](scripts/check_kb.py) with the project root. Repair broken links, missing evidence and stale ranges. Cross-check ten findings against the actual symbols and callers, or all if fewer. Read two sections from the perspective of an unfamiliar maintainer. Record remaining uncertainty. A passing range check alone cannot prove a design claim.
5. Stamp only the pages actually completed and checked. Run the checks again. Without Python, use [manual verification](references/checklist.md) and mark the review partial. Give the user the main judgment, coverage, check results and direct links to the report and assessment.

For a local or standalone installation, use the [offline setup checklist](references/offline-setup.md).

For a complete example, compare the [sample index](examples/smoke-output/README.md) and [design assessment](examples/smoke-output/07-module-case-studies/graphics/design-review.md) with the [C++ source](examples/smoke-renderer/src/Renderer.cpp). The [evaluation cases](evals/evals.json) cover fresh analysis and import.
