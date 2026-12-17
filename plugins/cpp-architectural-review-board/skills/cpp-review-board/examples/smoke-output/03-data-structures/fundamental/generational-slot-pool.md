# Versioned slot pools
> Type: Principle

## In one sentence

An index identifies a storage position and a generation distinguishes successive occupants.

## Problem

A late command can reach a new object that happens to occupy a deleted object’s slot.

## How it works

Erase (5, 8), then insert another item in slot 5. Issue (5, 9). Check both the version and liveness before accepting a command.

## Costs and limits

Version wraparound needs a policy. If the cells move during growth, a retained address can still become invalid. A successful check alone does not protect a later concurrent use.

## Variants

Retire slots at the last generation, delay reuse until readers leave, or use stable unique IDs with a separate lookup.

## Uses in this project

The pool retires slots at the maximum generation and rejects old keys. See the [graphics study](../../07-module-case-studies/graphics/data-structures.md).

## Further reading

[Terminology](../../99-references/glossary.md)
