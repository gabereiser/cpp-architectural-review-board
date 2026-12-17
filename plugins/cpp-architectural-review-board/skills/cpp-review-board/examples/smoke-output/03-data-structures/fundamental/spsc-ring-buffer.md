# Single-producer, single-consumer ring
> Type: Principle

## In one sentence

Two positions allow one writer and one reader to reuse a fixed array.

## Problem

The consumer needs to distinguish available data from space that can be overwritten.

## How it works

Reserve one position. With four entries, publishing three records leaves the next write position equal to the read position after increment, so a fourth send fails. Advance the read position only after copying a record.

## Costs and limits

The usable capacity is N−1. The producer and consumer must agree on visibility and slot reuse. A failed operation needs a caller policy.

## Variants

Monotonic counters can use the full array with a carefully defined wrap rule. Supporting several producers needs a different reservation protocol.

## Uses in this project

Eight entries support seven simultaneous packets. A separate end marker consumes one of them. See the [graphics study](../../07-module-case-studies/graphics/data-structures.md).

## Further reading

[Terminology](../../99-references/glossary.md)
