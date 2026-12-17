#!/usr/bin/env python3
"""Check report structure and optionally validate case citations against source."""
import argparse
import datetime
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit
sys.dont_write_bytecode = True
import kb_common as kb

CHECKS = ("Links", "Indexes", "Page types", "Metadata", "Evidence", "Backlinks", "Source ranges")
CITE = re.compile(
    r"((?:(?<=`)[\w.+/ -]+|(?<![\w./-])[\w.+/-]+)\.(?:h|hh|hpp|hxx|inl|ipp|ixx|tpp|c|cc|cpp|cxx|cppm|"
    r"m|mm|s|asm|cu|cuh|glsl|vert|frag|geom|comp|hlsl|txt|cmake|json|xml|vcxproj|props|pro|pri|"
    r"qml|ui|rc|idl|proto|py|lua)):L?(\d+)(?:-L?(\d+))?(?![\w-])", re.I)
LINK = re.compile(r"\[[^]\n]+\]\(([^)\n]+)\)")


def prose(text):
    """Ignore fenced snippets and instructions in template comments."""
    fence = ""
    lines = []
    for line in text.splitlines():
        mark = line.lstrip()[:3]
        if not fence and mark in ("```", "~~~"):
            fence = mark
        elif fence and mark == fence:
            fence = ""
        elif not fence:
            lines.append(line)
    return re.sub(r"<!--.*?-->", "", "\n".join(lines), flags=re.S)


def metadata_ok(data, module):
    if not all(data.get(k, "").strip() for k in kb.KEYS):
        return False
    try:
        date = datetime.date.fromisoformat(data["analysis_date"])
    except ValueError:
        return False
    return (date.isoformat() == data["analysis_date"] and data["module"] == module
            and data["analysis_status"] in kb.STATES and data["verification_status"] in kb.LEVELS)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("--project", type=Path, help="Source root for file and line checks")
    a = p.parse_args()
    root = a.root.resolve()
    project = a.project.resolve() if a.project else None
    if not root.is_dir() or (project and not project.is_dir()):
        p.error("Expected existing report and source directories")
    checks = CHECKS if project else CHECKS[:-1]
    seen, failures, lines, links = Counter(), Counter(), {}, {}

    def test(kind, page, condition, reason):
        seen[kind] += 1
        if not condition:
            failures[kind] += 1
            print(f"[FAIL] {CHECKS[kind]} | {page.relative_to(root)} | {reason}")

    readme = root / "README.md"
    test(1, readme, readme.is_file(), "Missing README")
    for category in kb.CATEGORIES:
        idx = root / category / "index.md"
        test(1, idx, idx.is_file(), "Missing category index")
    for path in kb.pages(root):
        parts = path.relative_to(root).parts
        section = parts[0]
        raw = path.read_text(encoding="utf-8")
        try:
            meta, body = kb.unpack(raw)
        except ValueError as exc:
            test(3, path, False, str(exc))
            meta, body = {}, raw
        text = prose(body)
        links[path] = set()
        for value in LINK.findall(text):
            parsed = urlsplit(value.strip().strip("<>"))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            test(0, path, target.is_relative_to(root) and target.is_file(), f"Check link to {value}")
            links[path].add(target)
        if path == readme:
            continue
        test(2, path, section in kb.CATEGORIES, "Unexpected top-level path")
        is_case = section in (kb.PROJECT, kb.CASES)
        if kb.case_page(parts):
            module = "project" if section == kb.PROJECT else parts[1]
            test(3, path, metadata_ok(meta, module), "Check scope, date, module, revision and status fields")
        citations = list(CITE.finditer(text)) if is_case else []
        if path.name != "index.md" and section != kb.REFERENCES:
            role = "Implementation" if is_case else "Principle"
            if section == kb.CASES and path.name == "design-review.md":
                role = "Assessment"
            test(2, path, f"> Type: {role}" in body.splitlines()[:6], f"Expected type {role}")
            if role == "Implementation":
                test(4, path, bool(citations), "Cite a source file with its line number")
        if project:
            for match in citations:
                filename, begin, end = match.groups()
                source = (project / filename).resolve()
                if source not in lines:
                    if source.is_relative_to(project) and source.is_file():
                        with source.open(encoding="utf-8", errors="replace") as stream:
                            lines[source] = sum(1 for _ in stream)
                    else:
                        lines[source] = 0
                test(6, path, 0 < int(begin) <= int(end or begin) <= lines[source],
                     f"Invalid citation {match.group()} ({lines[source]} lines available)")
    for path, targets in links.items():
        if path == readme:
            continue
        rel = path.relative_to(root)
        parent = path.parent.parent if path.name == "index.md" else path.parent
        while parent != root and parent.is_relative_to(root) and not (parent / "index.md").is_file():
            parent = parent.parent
        index = readme if parent == root else parent / "index.md"
        test(1, path, path in links.get(index, set()), f"Add a link from {index.name} in {parent.name}")
        if rel.parts[0] in (kb.PROJECT, kb.CASES):
            for target in targets:
                if target in links and target.relative_to(root).parts[0] in kb.CATEGORIES[1:7]:
                    test(5, path, path in links[target], f"Missing return link in {target.name}")
    for i, label in enumerate(checks):
        if not failures[i]:
            print(f"[PASS] {label}: {seen[i]}")
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(f"[FAIL] {error}")
