"""Shared conventions for English C++ architecture reports. Python 3.9+."""
import json
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CATEGORIES = [
    "00-project-architecture",
    "01-architecture-design",
    "02-design-patterns",
    "03-data-structures",
    "04-algorithms",
    "05-modern-cpp",
    "06-technical-domains",
    "07-module-case-studies",
    "99-references"
]
PROJECT, CASES, REFERENCES = CATEGORIES[0], CATEGORIES[7], CATEGORIES[8]
PROJECT_DOCS = ("overall-architecture", "module-overview", "dependency-graph")
QUESTIONS = {
    "architecture": "Which decisions belong here?",
    "core-abstractions": "Who owns and changes each object?",
    "execution-flow": "What happens to one request?",
    "design-patterns": "How do the participants collaborate?",
    "algorithms": "What determines the work and the result?",
    "data-structures": "How does storage affect access and updates?",
    "cpp-design": "Which C++ choices shape the contract?",
    "design-review": "What should change or stay the same?",
}
MODULE_DOCS = ("index", *QUESTIONS)
KEYS = ("module", "analysis_status", "analysis_date", "source_revision",
        "analysis_scope", "verification_status")
STATES = ("not-started", "in-progress", "complete", "not-requested")
LEVELS = ("verified", "partial", "unverified")


def render(template, **values):
    body = (ASSETS / (template + "-template.md")).read_text(encoding="utf-8")
    for key, value in values.items():
        body = body.replace("{{" + key + "}}", value)
    return body.rstrip() + "\n"


def inside(root, path):
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path outside the selected directory: {path}")
    return path


def write(root, path, body, create=False):
    inside(root, path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x" if create else "w", encoding="utf-8", newline="\n") as stream:
        stream.write(body.rstrip() + "\n")


def unpack(text):
    """Read the simple, single-line YAML subset emitted by pack()."""
    if not text.startswith("---\n"):
        return {}, text
    header, separator, body = text[4:].partition("\n---\n")
    if not separator:
        raise ValueError("Unclosed metadata block")
    values = {}
    for line in header.splitlines():
        key, sep, value = line.partition(":")
        if not sep or key in values or not re.fullmatch(r"[A-Za-z_][\w-]*", key):
            raise ValueError("Expected unique, single-line metadata fields")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1].replace("''", "'")
        if not isinstance(value, str):
            raise ValueError("Expected a text field")
        values[key] = value
    return values, body


def pack(values, body):
    lines = ["---"]
    for key, value in values.items():
        if key not in ("module", "analysis_status", "analysis_date", "verification_status"):
            value = json.dumps(value, ensure_ascii=False)
        lines.append(f"{key}: {value}")
    return "\n".join(lines + ["---", body])


def case_page(parts):
    return (parts[0] == PROJECT and len(parts) == 2 and parts[-1] != "index.md"
            or parts[0] == CASES and len(parts) == 3)


def pages(root):
    for path in sorted(root.rglob("*.md")):
        pieces = path.relative_to(root).parts
        if any(p.startswith(".") or p.endswith((".bak", ".migrated")) for p in pieces):
            continue
        yield inside(root, path)
