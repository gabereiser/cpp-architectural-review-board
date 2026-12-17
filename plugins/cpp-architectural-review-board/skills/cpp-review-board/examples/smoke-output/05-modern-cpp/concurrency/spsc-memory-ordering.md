# Publication and slot reuse
> Type: Principle

## In one sentence

A single-producer ring has two communication directions even when payloads only travel one way.

## Problem

The reader must see fully written data, and the writer must wait for the reader to finish before reusing storage.

## How it works

First write the payload and release-store the write position. An acquire load observing that publication orders the read. After copying, release-store the read position. The writer checks it with acquire before reuse.

## Costs and limits

These guarantees rely on the actual writer count and a valid wrap rule. They give no transaction across several published records and no lifetime extension for a borrowed pointee.

## Variants

A mutex can express a larger invariant directly. Batched publication can amortize synchronization at the cost of latency.

## Uses in this project

Separate atomic positions guard non-atomic packet slots. The end marker remains independently published. See the [graphics study](../../07-module-case-studies/graphics/cpp-design.md).

## Further reading

[Terminology](../../99-references/glossary.md)
