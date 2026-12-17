---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Work per submission
> Type: Implementation

## Inputs and invariants

Let S be the number of allocated cells and V the number of visible live items. `Slots::each` inspects all S cells, including holes, at `src/ObjectPool.h:39-41`. `Item` expects finite coordinates and a nonnegative radius at `include/smoke/RenderObject.h:8-11`.

## Steps and a worked example

### Frustum culling

`visible` expands the unit cube by the radius and checks each axis at `src/Frustum.h:5-10`. A sphere centered at x = 5 with radius zero is rejected. A center at x = 1.1 and y = 1.1 with radius 0.1 can pass the per-axis test even though the sphere misses the corner. This is a conservative [bounds test](../../04-algorithms/rendering/frustum-culling.md).

### Packed sort key

`project` maps depth from the interval −1 to 1 into the unsigned 32-bit range. The top sixteen bits hold layer, the next sixteen material, and the low thirty-two depth. `arrange` compares keys using a stable sort at `src/RenderQueue.cpp:5-13`. In one layer, material 2 precedes material 3 even when material 3 is nearer. See [packed keys](../../04-algorithms/rendering/packed-sort-key.md) and [draw order](../../06-technical-domains/graphics/draw-order-sorting.md).

### LRU eviction

`Recent::touch` moves a hit to the front. A new ID goes to the front and the fifth distinct resident evicts the last at `src/ShaderCache.h:14-26`. Touching 1, 2, 3, 4, 1, 5 evicts 2. This history includes entries even when the subsequent send fails, because all touches precede admission at `src/Renderer.cpp:24-29`.

## Time and space costs

Traversal takes O(S). Building the visible list takes amortized O(V) additional work. In C++17, stable sort uses O(V log V) comparisons when enough auxiliary storage is available and may use O(V log² V) otherwise. The scratch vector retains capacity across clears. The history has a fixed entry limit. Failed admission still pays collection, ordering and history costs.

## Degenerate inputs and determinism

Distinct depths can quantize to the same value. Exact key ties retain slot traversal order, which can change after slot reuse. No sequence number records insertion order. An empty scene still attempts the end marker.

## Evidence and open questions

The fixture provides no timings. Hold V fixed while increasing S to isolate sparse traversal cost. Separately vary material count and the fraction of rejected batches before optimizing sort or cache policy.
