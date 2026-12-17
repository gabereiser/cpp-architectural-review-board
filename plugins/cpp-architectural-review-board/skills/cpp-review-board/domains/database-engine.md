# Database and storage systems

Trace a write all the way from object identity to durable bytes, then read it through a different client. Identify the promises made to callers at each stage.

## What to inspect

- Follow a key through a record, index, page or object store. Compare scan, tree and hash lookup requirements. Separate stable IDs, page pins and borrowed addresses.
- Find who opens, commits and aborts transactions. Write the same key twice. Trace visibility, lock ordering or snapshot versions, including when old versions may be reclaimed.
- Inspect journaling, write-ahead records, undo, redo, checkpoint and recovery. Distinguish a return from a write call, a flush request and an acknowledged durability guarantee.
- Trace a partial write, interrupted compaction and an older serialized format. Who validates versions, units, alignment and byte order? How does the system recover after an interrupted migration?
- Establish when cache eviction, unmapping or background IO invalidates client data.

## Decisions and evidence

Compare page-based and object-based storage against actual access patterns. Weigh indexed range queries against point lookups, version retention against blocking, and logging against copy-on-write recovery. For group commit check when individual writes are acknowledged. Batching alone does not determine durability.

Document ownership at the serializer, transaction and file boundaries. Place general storage concepts under `06-technical-domains/database` and reusable indexing or eviction mechanisms in 03 or 04.
