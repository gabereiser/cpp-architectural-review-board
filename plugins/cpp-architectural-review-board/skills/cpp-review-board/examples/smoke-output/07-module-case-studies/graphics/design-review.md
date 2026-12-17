---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Preserve the batch boundary under pressure
> Type: Assessment

## Overall judgment

**Let the transport admit or reject a complete batch.** The current producer reports failure after publishing part of the work. The consumer can then process a later successful batch inside the earlier one. This is a framing problem even when every individual packet moves in the intended order.

## What to preserve

The [value packets](core-abstractions.md) keep the consumer independent of mutable scene objects. The host can drive both sides deterministically and substitute a recording sink. Keep those properties. The [publication protocol](cpp-design.md) already addresses the visibility of individual packets.

## Costs and technical debt

The [overload trace](execution-flow.md) shows seven draws filling the seven usable positions. Their closing marker is lost. The next six draws and marker fit, but the sink sees thirteen draws under a single begin. Retrying the rejected batch could also duplicate accepted work. The interface leaves the recovery policy split between the caller, queue and sink.

## Alternatives under the same workload

| Policy | Seven draws, then six | Price |
|---|---|---|
| Keep the current protocol | Can merge the batches if the consumer is delayed | Only suitable with an enforced external capacity guarantee |
| Admit the entire batch before publishing | Rejects the first group if there is no room for eight packets. The second can open cleanly. | A batch larger than capacity can never fit. The caller needs an oversize policy. |
| Queue an owned batch descriptor | Each operation consumes one descriptor slot. The two groups can remain distinct. | Requires storage for payloads, lifetime management and backpressure when descriptors run out |
| Detect a changed batch ID at the sink | Can recover the next begin if IDs are unique | Cannot undo partial work or close the last failed batch by itself |

## What to change first

Decide whether dropping one complete batch is acceptable. For bounded batches, move the capacity test and all writes into one producer operation. Under the single-producer contract, ensure sufficient free space, fill the slots and publish the final position once. Report an oversize group separately from temporary pressure. With the current eight slots a complete group holds at most six draws plus a marker. If seven draws must succeed, revisit capacity or choose owned batches.

## Verification and remaining uncertainty

Use a recording sink. Repeat empty, six-item and seven-item submissions without polling between packets. Assert one matched begin and finish per accepted nonempty group and zero effects from rejection. Then exercise wraparound, delayed polling and shutdown. The supplied test reproduces the existing defect. These remedies are proposals. The project must still specify whether dropped work, blocking or variable payload storage is acceptable.
