# Private implementation in C++
> Type: Principle

## In one sentence

An owning pointer can keep private representation out of a public header.

## Problem

Changing a private member type can force clients of a widely included class to recompile.

## How it works

Forward-declare a private state type. Put the definition and the owning destructor in a translation unit that sees the complete type. Explicitly decide whether copies or moves are supported.

## Costs and limits

An allocation and indirection can matter for many tiny objects. A hidden representation alone cannot guarantee binary compatibility across every toolchain.

## Variants

A value member exposes the layout but can improve locality. An opaque handle can centralize storage and lifetime in another system.

## Uses in this project

The public scene hides its slot vector, history, buffer and consumer. See the [graphics study](../../07-module-case-studies/graphics/design-patterns.md).

## Further reading

[Terminology](../../99-references/glossary.md)
