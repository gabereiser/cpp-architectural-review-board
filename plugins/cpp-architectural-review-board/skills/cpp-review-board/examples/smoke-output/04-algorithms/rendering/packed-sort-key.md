# Packed sort keys
> Type: Principle

## In one sentence

An unsigned integer can encode several priorities in a fixed order.

## Problem

A hot sort repeatedly compares the same fields. A precomputed key moves conversion work out of the comparison.

## How it works

Allocate distinct bits from most to least important. Widen before shifting. For two four-bit fields, (1, 15) becomes 31 and (2, 0) becomes 32. Verify input bounds and tie behavior.

## Costs and limits

Widths constrain future values. Quantized depths can collide. A stable sort preserves incoming order, which may differ between frames.

## Variants

A tuple comparator preserves original field precision. A radix pass can exploit fixed widths when its scratch storage and workload justify it.

## Uses in this project

The key orders layer, material and quantized depth. See the [graphics study](../../07-module-case-studies/graphics/algorithms.md).

## Further reading

[Terminology](../../99-references/glossary.md)
