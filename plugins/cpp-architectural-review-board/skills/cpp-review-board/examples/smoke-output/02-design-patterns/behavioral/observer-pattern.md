# Observer callbacks
> Type: Principle

## In one sentence

A publisher notifies registered listeners about an event.

## Problem

A producer may need to report a change to multiple consumers without embedding their behavior.

## How it works

Define registration lifetime, dispatch thread and what the event guarantees. If listener A removes listener B while iterating the list, decide whether B should still run.

## Costs and limits

Inlined callbacks add to producer latency. A captured reference can outlive its target. Reentry or mutation can invalidate the current traversal.

## Variants

An immutable subscription snapshot permits changes during notification. Queued callbacks require an explicit payload lifetime and cancellation policy.

## Uses in this project

Listeners run synchronously when the producer reports its admission result. See the [graphics study](../../07-module-case-studies/graphics/design-patterns.md).

## Further reading

[Terminology](../../99-references/glossary.md)
