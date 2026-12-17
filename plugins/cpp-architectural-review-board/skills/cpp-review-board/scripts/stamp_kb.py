#!/usr/bin/env python3
"""Create selected case pages or update their English analysis metadata."""
import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import kb_common as kb


def revision(project):
    def git(*args):
        return subprocess.run(["git", "-C", str(project), *args], text=True, timeout=10,
                              check=True, capture_output=True).stdout.strip()
    try:
        sha = git("rev-parse", "--short", "HEAD")
        return sha + ("-dirty" if git("status", "--porcelain") else "")
    except (OSError, subprocess.SubprocessError):
        return "none"


def table(root, index, columns, rows):
    kb.inside(root, index)
    if not index.is_file():
        return
    text = index.read_text(encoding="utf-8")
    start, end = "<!-- pages:start -->", "<!-- pages:end -->"
    prefix, marker, rest = text.partition(start)
    _, closed, suffix = rest.partition(end)
    if not marker or not closed:
        return  # Preserve hand-written tables without explicit markers.
    lines = [start, "| " + " | ".join(columns) + " |", "|---|---|---|"]
    lines.extend(rows)
    new_text = prefix + "\n".join(lines + [end]) + suffix
    if new_text != text:
        kb.write(root, index, new_text)


def summary(root, path, base):
    kb.inside(root, path)
    meta, _ = kb.unpack(path.read_text(encoding="utf-8"))
    if not all(meta.get(k) for k in kb.KEYS):
        raise ValueError(f"Check metadata in {path}")
    scope = " ".join(meta["analysis_scope"].split()).replace("|", r"\|")
    label = meta["module"] if path.name == "index.md" else path.stem.replace("-", " ")
    link = f"[{label}]({path.relative_to(base).as_posix()})"
    return f"| {link} | {scope} | {meta['analysis_status']} |"


def sync(root, folder):
    if folder == root / kb.PROJECT:
        rows = [summary(root, path, folder) for path in sorted(folder.glob("*.md"))
                if path.stem in kb.PROJECT_DOCS]
        table(root, folder / "index.md", ("Page", "Scope", "Status"), rows)
        return
    lines = []
    for name, question in kb.QUESTIONS.items():
        path = kb.inside(root, folder / (name + ".md"))
        if path.is_file():
            meta, _ = kb.unpack(path.read_text(encoding="utf-8"))
            status = meta.get("analysis_status", "not-started")
            lines.append(f"| [{name}.md]({name}.md) | {question} | {status} |")
    table(root, folder / "index.md", ("Page", "Question", "Status"), lines)
    modules = sorted(p for p in folder.parent.glob("*/index.md")
                     if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p.parent.name))
    for target in (root / "README.md", folder.parent / "index.md"):
        table(root, target, ("Module", "Scope", "Status"),
              [summary(root, path, target.parent) for path in modules])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path, help="Initialized documentation directory")
    p.add_argument("--module", required=True, help="A lowercase module name or project")
    p.add_argument("--project", type=Path, help="Source directory for revision detection")
    p.add_argument("--init", action="store_true", help="Create absent pages from templates")
    p.add_argument("--files", help="Comma-separated page names without .md")
    p.add_argument("--scope", help="One sentence describing coverage")
    p.add_argument("--status", choices=kb.STATES)
    p.add_argument("--verification", choices=kb.LEVELS)
    p.add_argument("--date", help="YYYY-MM-DD")
    p.add_argument("--revision", help="Source revision, or none")
    a = p.parse_args()
    root = a.root.resolve()
    if not root.is_dir() or not (root / "README.md").is_file():
        p.error("Initialize the report directory first")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", a.module):
        p.error("Use a lowercase hyphenated module name")
    if a.date and datetime.date.fromisoformat(a.date).isoformat() != a.date:
        p.error("Expected YYYY-MM-DD")
    is_project = a.module == "project"
    folder = root / kb.PROJECT if is_project else root / kb.CASES / a.module
    names = kb.PROJECT_DOCS if is_project else kb.MODULE_DOCS
    wanted = {v.strip() for v in a.files.split(",")} if a.files else set(names)
    if not is_project and a.init and not (folder / "index.md").exists():
        wanted.add("index")
    if a.verification == "verified":
        if a.init or not a.project:
            p.error("Verify existing pages with --project and without --init")
        check = Path(__file__).resolve().with_name("check_kb.py")
        result = subprocess.run([sys.executable, str(check), str(root), "--project", str(a.project)])
        if result.returncode:
            p.error("Verification failed. Metadata was left unchanged.")
    if not wanted.issubset(names):
        p.error("Allowed pages: " + ", ".join(names))
    defaults = dict(zip(kb.KEYS, (a.module, "in-progress", datetime.date.today().isoformat(),
                                 a.revision or revision(a.project or root.parent.parent),
                                 "", "unverified")))
    changes = dict(analysis_status=a.status, analysis_date=a.date, analysis_scope=a.scope,
                   source_revision=a.revision, verification_status=a.verification)
    work = []
    for name in names:
        if name not in wanted:
            continue
        path = kb.inside(root, folder / (name + ".md"))
        new = not path.exists()
        if new and not a.init:
            print("[SKIP]", path.name, "is missing. Use --init to create it.")
            continue
        if new:
            tpl = "module-index" if name == "index" else name
            old, body = {}, kb.render(tpl, module=a.module)
        else:
            old, body = kb.unpack(path.read_text(encoding="utf-8"))
        meta = {**defaults, **old, "module": a.module}
        meta.update({k: v for k, v in changes.items() if v is not None})
        if old and a.verification is None and any(
            meta[k] != old.get(k) for k in ("analysis_scope", "source_revision", "analysis_date")
        ):
            meta["verification_status"] = "unverified"
        if not meta["analysis_scope"].strip() or not meta["source_revision"].strip():
            p.error("Provide a nonempty --scope and revision for new pages")
        work.append((path, kb.pack(meta, body), new))
    if not work:
        p.error("No pages selected or available")
    for path, text, new in work:
        kb.write(root, path, text, create=new)
        print("[INIT]" if new else "[STAMP]", path.relative_to(root))
    sync(root, folder)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"[FAIL] {error}")
