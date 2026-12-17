---
module: graphics
analysis_status: complete
analysis_date: 2026-12-16
source_revision: "bundled-1.1.0"
analysis_scope: "From scene mutation to the last packet consumed"
verification_status: verified
---
# Which side owns the batch boundary?
> Type: Implementation

## What does the subsystem guarantee?

`Scene` owns mutable state. One caller updates objects and submits a batch, while another pumps completed packets into the same sink. The contract in `include/smoke/Renderer.h:6-18` forbids callback reentry and requires both callers to stop before destruction.

## Who owns each decision?

The producer chooses which objects qualify and in which order to enqueue them at `src/Renderer.cpp:18-25`. The pipe admits a packet at a time in `src/FrameRingBuffer.h:11-18`. The consumer decides when to open and close a batch at `src/RenderThread.cpp:4-15`.

## Callers, contracts and failure paths

`Scene::submit` combines two results. One describes the data sends and the other describes the closing marker. A false return can follow successful sends. There is no rollback at `src/Renderer.cpp:27-36`. A caller cannot infer from that Boolean how many packets the sink will see.

## Lifetime and thread access

The consumer uses copies of batch and material identifiers. It never needs to follow a pointer into mutable scene storage. Read the [C++ analysis](cpp-design.md) for the publication protocol.

## Build boundaries and runtime flow

The [project diagram](../../00-project-architecture/dependency-graph.md) distinguishes the linked target from these runtime relationships. The [command queue principle](../../01-architecture-design/command-queue-decoupling.md) explains why submission and completion can diverge.

## Coverage and open questions

The interface gives no maximum batch size or retry policy. Inspect real producers and the host's scheduling contract before assuming either exists.
