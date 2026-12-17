# Manual verification

When Python is unavailable, copy the matching templates, fill all six metadata fields using the reporting guide and apply the checks below. Record the manual result and use `partial` at most. Inspect Markdown outside code fences. Skip hidden, backup and migrated directories.

1. **Links.** Resolve each local link from its containing file. Ignore anchors and external URLs. Check that every target exists.
2. **Indexes.** Open each category from README. Open each module and page from its nearest parent index. A plain filename is insufficient.
3. **Types.** Check the type under each title. Use Implementation for project and module pages, Assessment for design reviews and Principle for general pages. Exclude README, indexes and 99.
4. **Metadata.** Check the module, progress, real calendar date, revision, nonempty scope and verification level on project and module pages, including module indexes. Match the module to its directory.
5. **Evidence.** Require a source path and line number in every Implementation page. Inspect the surrounding function and caller.
6. **Backlinks.** Follow each case link into a principle and find a link back to the exact case page.
7. **Source ranges.** With source available, check each case citation against that revision, including the findings table. Confirm that line ranges are ordered and in bounds. Read them to confirm that the cited symbols and conclusions agree.

Finally, read two representative sections without previous context and compare at least ten findings to source, or all findings if fewer. Record scope limits and unresolved conflicts. No automated check can replace this step.
