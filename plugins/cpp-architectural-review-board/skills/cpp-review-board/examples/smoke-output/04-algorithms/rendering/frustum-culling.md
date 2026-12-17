# Conservative visibility tests
> Type: Principle

## In one sentence

Discard an object early only when its entire bound lies outside the view.

## Problem

Expensive processing of invisible items can dominate a frame. Rejecting a visible item instead causes missing output.

## How it works

For a sphere and a plane with a unit inward normal, reject if the signed center distance is less than negative radius. Repeat for the remaining planes. Equality keeps a touching sphere.

## Costs and limits

The test may retain objects near corners. Bounds, planes, radius and transforms must use compatible spaces and scales.

## Variants

A box support point gives a similar test for an axis-aligned box. Hierarchies can eliminate groups at the cost of maintenance.

## Uses in this project

The sample uses an axis-aligned clip cube, so an absolute-coordinate comparison expresses each pair of planes. See the [graphics study](../../07-module-case-studies/graphics/algorithms.md).

## Further reading

[Terminology](../../99-references/glossary.md)
