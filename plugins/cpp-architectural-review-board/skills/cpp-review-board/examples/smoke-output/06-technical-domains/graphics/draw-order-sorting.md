# Draw ordering
> Type: Principle

## In one sentence

Choose ordering rules according to which operations can safely trade places.

## Problem

Grouping by material may reduce state changes while changing visible results for order-dependent effects.

## How it works

First identify passes or layers that must preserve order. Sort only inside legal groups. Walk two overlapping objects whose material order and depth order disagree.

## Costs and limits

Quantization introduces ties. Stable input ordering cannot correct an inappropriate priority. Measure the cost of sorting as well as changes in downstream work.

## Variants

Opaque and transparent passes may need different keys. An explicit sequence number can enforce a deterministic final tie break.

## Uses in this project

The sample puts material before depth within a layer. It gives no general contract for transparency. See the [graphics study](../../07-module-case-studies/graphics/algorithms.md).

## Further reading

[Terminology](../../99-references/glossary.md)
