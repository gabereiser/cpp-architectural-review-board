# LRU history with a list and a hash table
> Type: Principle

## In one sentence

A list records recency while a hash table finds the node associated with each key.

## Problem

Looking up an arbitrary item and removing the least recent one require different access patterns.

## How it works

With capacity two, touch A, B, A, C. The second A moves it to the front. The insertion of C evicts B. Keep exactly one node per key and remove its lookup entry before destroying it.

## Costs and limits

Lookups are constant time on average. The list adds pointer traffic and node storage. Failure while updating the second structure must preserve the invariant.

## Variants

A small flat array with a linear scan may cost less for tiny capacities. A clock policy trades precise recency for cheaper bookkeeping.

## Uses in this project

Four material IDs are retained. This models access history without compiling shaders. See the [graphics study](../../07-module-case-studies/graphics/data-structures.md).

## Further reading

[Terminology](../../99-references/glossary.md)
