# Command queues
> Type: Principle

## In one sentence

A producer can prepare an operation before its consumer is ready to run it.

## Problem

Direct calls put the caller and callee on the same schedule. An ordered queue lets them progress separately.

## How it works

Publish a record containing data the consumer can safely use later. Identify the moment ownership changes. For a batch of four records, distinguish acceptance of each record from commitment of all four.

## Costs and limits

Queue space is finite. Define what happens on saturation, cancellation and shutdown. A successful enqueue says little about eventual completion.

## Variants

Immediate dispatch keeps control flow simple. A queue of owned batches makes grouped admission easier at the cost of retaining payloads.

## Uses in this project

The scene submits values into a bounded pipe. A separate marker closes the batch. See the [graphics study](../07-module-case-studies/graphics/architecture.md).

## Further reading

[Terminology](../99-references/glossary.md)
