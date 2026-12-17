# Install and verify a local copy

## Prepare a transfer

- [ ] Download a tagged release. Extract the whole directory, including `.agents/plugins/marketplace.json`. Keep the MIT license, examples, templates, guides and scripts together.
- [ ] If you have a previous checkout, retain it in a separate directory until the replacement passes its checks. Archive the previous report or make sure it is committed before importing older notes.
- [ ] Transfer the files through an approved channel. Local installation and the report checks need no remote server. Your assistant still needs its normally configured model access.

## Install

From the extracted release root, use the following commands with a Codex CLI that supports plugins.

```sh
codex plugin marketplace add .
codex plugin add cpp-architectural-review-board@cpp-review-board
codex plugin list -m cpp-review-board --json
```

You can also use the skill by itself. Copy `plugins/cpp-architectural-review-board/skills/cpp-review-board/` into your agent's skill directory, such as `.agents/skills/` in a Codex project. Keep one active copy to avoid ambiguous invocation. Start a new session and check that the review skill appears.

## Test the installation

- [ ] From the directory containing `SKILL.md`, check Python with `python3 --version`. The helpers use the standard library and require Python 3.9 or later. Use `py -3` on Windows if appropriate.
- [ ] Run `python3 scripts/check_kb.py examples/smoke-output --project examples/smoke-renderer`. Expect seven passes and exit status zero. Without Python use the [manual checklist](checklist.md) and record partial verification.
- [ ] For old notes, follow the [import procedure](knowledge-base.md). Verify that originals remain recoverable. Reconcile any unsupported claims with someone familiar with the code.
- [ ] Request a linked study of a named module. A review in chat alone intentionally creates no files. For an external report, specify its path and keep the source root separate.
- [ ] Read the overview without prior context. Check ten source references and two passages for clarity. Confirm that the module index lists all requested pages and their status.

## Resume work

If an analysis stops, reopen the module index and compare the stored revision to the current sources. Revisit any changed paths. A missing file or out-of-range citation often indicates the source moved. Locate the symbol and recheck the claim before updating it. If two candidate modules share a name, give a directory or build target to disambiguate them.

Keep project-specific vocabulary and search terms with the report. Do not modify the installed package to store knowledge from a private project.
