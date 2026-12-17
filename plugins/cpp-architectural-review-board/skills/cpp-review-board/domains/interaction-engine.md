# Input and interaction systems

Follow an input gesture from its source to an observable state change. Trace press, motion, release, cancellation and loss of focus. Include a case where the target disappears.

## What to inspect

- Identify event producers, filters, capture, dispatch order, priority and consumption. Track the active tool, state transitions and the owner of input focus.
- Distinguish temporary preview state from committed edits. Find who pushes an undo entry, how repeated input coalesces and who owns data needed by redo.
- Trace screen, viewport, world and local coordinates. Inspect hit testing, picking, selection and snap priority. Check whether a cached result corresponds to the same simulation tick as the input.
- Follow state changes into observers, dirty-region collection, layout and repaint. Identify subscription lifetime, reentrant dispatch, queued callbacks and thread affinity.
- Check what survives a tool switch, resize, modal interruption or canceled drag. Confirm who releases capture and revokes pending callbacks.

## Decisions and evidence

Compare explicit state transitions with distributed flags by enumerating valid states. Weigh command history against snapshots using actual retained data. Compare CPU geometry queries with cached IDs using latency and freshness requirements. Evaluate incremental refresh against full redraw under input bursts.

Record the links to geometry, simulation and presentation. Put reusable interaction concepts in `06-technical-domains/interaction`.
