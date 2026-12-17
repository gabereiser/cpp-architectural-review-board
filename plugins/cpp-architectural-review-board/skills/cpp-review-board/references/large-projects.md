# Reviewing a system larger than the context window

## Find a useful starting point

Identify the shipping executable or library, the representative workload and the cost the team cares about. Read construction code and existing architectural decisions. Check target-specific definitions in the build files or compilation database. Treat optional backends and test doubles separately.

| Pass | Inspect | Keep |
|---|---|---|
| Survey | Bootstrap, scheduler, persistent state, public entry points and tests | A short list of subsystems and the decisions each owns |
| Trace | A real call, the data it changes and an alternate path | Source locations for transitions, including failure and reclamation |
| Challenge | A second caller, another supported target or a conflicting requirement | A counterexample or the constraints that rule it out |
| Synthesize | The intended change and the systems forced to move with it | One priority decision, a migration sequence and the most useful next investigation |

Spend context on contracts and evidence. Collapse repetitive implementations into a representative example and state how the sample was chosen. Include generated code only when it controls behavior you need to explain. Resolve macros, indirect calls and templates before claiming reachability. Check the live working tree when a diff or uncommitted changes matter.

## Preserve continuity

When the user wants persistent coverage, maintain a [coverage table](../templates/coverage.md) and one assessment per reviewed boundary in their chosen documentation directory. Use stable names. Link assessments to shared decisions. Keep the table small enough to resume from it without reloading every report.

On a follow-up, compare the previous revision with current changes to the implementation, callers, build flags and tests. Validate earlier evidence before retaining a conclusion. A changed contract can invalidate another module's assumptions even when its own files are untouched. Mark superseded findings and explain what changed.

Do not turn an isolated problem into a project-wide claim. Before recommending a cross-cutting refactor, show the repeated cost in more than one path or explain why a single critical invariant justifies the change.
