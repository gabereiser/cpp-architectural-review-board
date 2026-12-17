# Backend interfaces
> Type: Principle

## In one sentence

A caller specifies operations while a supplied object implements their effects.

## Problem

A subsystem should be testable without requiring a device, service or platform implementation.

## How it works

Give a recording backend the same callbacks as a production backend. Feed it a short input. Check ordering as well as the arguments to each call.

## Costs and limits

An interface with an implicit protocol still requires agreement on legal transitions, errors, lifetime and thread affinity.

## Variants

Virtual dispatch permits runtime substitution. A compile-time policy can enable specialization but places more representation in headers.

## Uses in this project

A borrowed sink receives begin, draw and finish. A recording implementation exposes missing boundaries. See the [graphics study](../../07-module-case-studies/graphics/design-patterns.md).

## Further reading

[Terminology](../../99-references/glossary.md)
