#!/usr/bin/env python3
"""Create a report outline without replacing user-authored pages."""
import argparse
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import kb_common as kb


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--force", action="store_true", help="Fill gaps even if README exists")
    args = parser.parse_args()
    root = args.root.resolve()
    if (root / "README.md").exists() and not args.force:
        print("[SKIP] README exists. Use --force to add missing files.")
        return
    files = {}
    categories = []
    for name in kb.CATEGORIES:
        title = name[3:].replace("-", " ").capitalize().replace("cpp", "C++")
        categories.append(f"- [{title}]({name}/index.md)")
        kind, field, rows = "Page", "Source module", ""
        if name == kb.CASES:
            kind, field = "Module", "Scope"
        if name == kb.REFERENCES:
            rows = ("| [Glossary](glossary.md) | Terminology | All |\n"
                    "| [Source index](source-index.md) | Files and responsibilities | All |")
        files[name + "/index.md"] = kb.render("category-index", title=title, kind=kind,
                                              field=field, rows=rows)
    for category in (kb.PROJECT, kb.CASES):
        files[category + "/index.md"] = (
            f"# {category[3:].replace('-', ' ').capitalize()}\n\n"
            "<!-- pages:start -->\n<!-- pages:end -->\n"
        )
    for stem in ("glossary", "source-index"):
        files[f"{kb.REFERENCES}/{stem}.md"] = kb.render(stem)
    files["README.md"] = kb.render("kb-readme", categories="\n".join(categories))
    added = 0
    for rel, body in files.items():
        path = root / rel
        if not path.exists():
            kb.write(root, path, body, create=True)
            added += 1
            print("[INIT]", rel)
    print(f"[DONE] Added {added} files")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"[FAIL] {error}")
