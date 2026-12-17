# Geometry systems

Follow one query or edit from the caller's coordinate system through candidate selection, precise evaluation and result publication. Identify the representation that is authoritative when a mesh and an analytic shape coexist.

## What to inspect

- Map points, curves, surfaces, faces, edges, vertices and topology. Check how editing one object affects cached bounds, tessellation and identifiers.
- Follow conversions at a third-party kernel. Locate ownership transfers, unit changes, error mapping and result repair. Separate the wrapper's promises from the external library's.
- Establish local and world transforms, handedness, scale and tolerance policies. Check whether a distance threshold is squared consistently. Try coincident points, parallel lines, thin triangles and very large coordinates.
- Trace intersection, nearest point, triangulation or boolean operations. Distinguish the broad phase from the precise test. Identify potential false positives and false negatives.
- Read spatial index construction and invalidation. Check insertions, refits, deletions, rebuild thresholds and concurrent readers during updates.

## Decisions and evidence

Compare analytic and sampled representations for editing accuracy and runtime cost. Contrast robust predicates with tolerance-based tests on the same near-degenerate input. Compare a rebuild with incremental maintenance after both sparse edits and large movement.

Trace the contract with physics, selection and drawing. Record spatial structures in 03, algorithms in 04 and domain explanations under `06-technical-domains/geometry`.
