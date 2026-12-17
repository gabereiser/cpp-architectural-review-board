"""Exercise the reporting helpers on copies and compile the sample schedule."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/cpp-architectural-review-board/skills/cpp-review-board"
SAMPLE = SKILL / "examples/smoke-renderer"
REPORT = SKILL / "examples/smoke-output"
LEGACY = SKILL / "examples/legacy-kb"
CASES = Path("07-module-case-studies")
MODULE = CASES / "graphics"


def append(page, text):
    with page.open("a", encoding="utf-8") as output:
        output.write("\n" + text + "\n")


class ReportTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "module reports"

    def tool(self, name, *args, ok=True):
        proc = subprocess.run(
            [sys.executable, SKILL / "scripts" / (name + "_kb.py"), self.root, *args],
            text=True, capture_output=True, timeout=20, encoding="utf-8")
        log = proc.stdout + proc.stderr
        self.assertEqual(proc.returncode == 0, ok, log)
        self.assertNotIn("Traceback", log)
        return log

    def test_package_resources(self):
        for folder, count in (("scripts/*.py", 4), ("assets/*-template.md", 17),
                              ("domains/*.md", 5), ("examples/smoke-output/**/*.md", 35)):
            self.assertEqual(len(list(SKILL.glob(folder))), count, folder)
        cases = json.loads((SKILL / "evals/evals.json").read_text(encoding="utf-8"))
        self.assertEqual(cases["skill_name"], SKILL.name)
        self.assertEqual({v["name"] for v in cases["evals"]},
                         {"fresh-module-analysis", "legacy-intake"})
        for case in cases["evals"]:
            for item in case["files"]:
                self.assertTrue((SKILL / item).is_dir(), item)
        for page in SKILL.rglob("*"):
            if page.is_file() and page.suffix in (".md", ".py", ".json", ".cpp", ".h", ".txt"):
                self.assertNotRegex(page.read_text(encoding="utf-8"), r"[\u3400-\u9fff]", str(page))

    def test_worked_report(self):
        shutil.copytree(REPORT, self.root)
        self.assertEqual(self.tool("check").count("[PASS]"), 6)
        result = self.tool("check", "--project", SAMPLE)
        self.assertEqual(result.count("[PASS]"), 7)
        self.assertRegex(result, r"Source ranges: [1-9]\d+")
        self.assertEqual(len(list((self.root / MODULE).glob("*.md"))), 9)

    def test_fresh_study_and_resume(self):
        self.tool("init")
        self.assertEqual(len(list(self.root.rglob("*.md"))), 12)
        self.tool("stamp", "--module", "project", "--init", "--scope", "Sample target")
        self.tool("stamp", "--module", "graphics", "--init", "--scope", 'Review "handoff" | CPU')
        self.assertEqual(len(list(self.root.rglob("*.md"))), 24)
        self.assertIn("graphics/index.md", (self.root / "README.md").read_text())
        self.assertIn("Evidence", self.tool("check", "--project", SAMPLE, ok=False))
        for page in self.root.rglob("*.md"):
            if "> Type: Implementation" in page.read_text(encoding="utf-8"):
                append(page, "See `src/Renderer.cpp:18-36` for submission.")
        page = self.root / MODULE / "architecture.md"
        self.tool("stamp", "--module", "graphics", "--status", "complete",
                  "--verification", "verified", "--project", SAMPLE)
        before = page.read_bytes()
        self.tool("init", "--force")
        self.tool("stamp", "--module", "graphics", "--init")
        self.assertEqual(before, page.read_bytes())
        self.assertIn("verification_status: verified", page.read_text(encoding="utf-8"))
        self.tool("stamp", "--module", "graphics", "--revision", "rev2", "--files", "architecture")
        self.assertIn("verification_status: unverified", page.read_text(encoding="utf-8"))
        self.assertIn("src/Renderer.cpp:18-36", page.read_text(encoding="utf-8"))
        self.tool("check", "--project", SAMPLE)

    def test_partial_study_and_ranges(self):
        self.tool("init")
        self.tool("stamp", "--module", "graphics", "--init", "--scope", "Fixture",
                  "--files", "architecture")
        folder = self.root / MODULE
        self.assertEqual(sorted(f.name for f in folder.iterdir()), ["architecture.md", "index.md"])
        page = folder / "architecture.md"
        source = self.root.parent / "project"
        source.mkdir()
        (source / "One File.cpp").write_text("int a;\nint b;\n")
        append(page, "`One File.cpp:1-2`\n\n```cpp\n// missing.cpp:350\n```")
        self.tool("check", "--project", source)
        append(page, "`One File.cpp:3` and `absent.hpp:1` and `One File.cpp:2-1`")
        issues = self.tool("check", "--project", source, ok=False)
        self.assertEqual(issues.count("[FAIL] Source ranges"), 3)
        self.tool("stamp", "--module", "graphics", "--project", source,
                  "--verification", "verified", ok=False)
        self.assertIn("verification_status: unverified", page.read_text(encoding="utf-8"))

    def test_bad_documents(self):
        shutil.copytree(REPORT, self.root)
        arch = self.root / MODULE / "architecture.md"
        arch.write_text(arch.read_text(encoding="utf-8").replace(
            "> Type: Implementation", "> Type: Principle").replace(
            "analysis_status: complete", "analysis_status: unknown"), encoding="utf-8")
        append(arch, "[Wrong](missing.md)")
        append(self.root / MODULE / "index.md",
               "[Related](../../01-architecture-design/command-queue-decoupling.md)")
        (self.root / "01-architecture-design/extra.md").write_text("# More\n> Type: Principle\n")
        issues = self.tool("check", ok=False)
        for name in ("Links", "Indexes", "Page types", "Metadata", "Backlinks"):
            self.assertIn("[FAIL] " + name, issues)

    def test_import_only(self):
        # Simulate a maintainer's intake of the supplied notes. Classification and
        # interpretation of arbitrary prose are agent tasks, not parser features.
        shutil.copytree(LEGACY, self.root)
        self.tool("init")
        self.tool("stamp", "--module", "graphics", "--scope", "Imported notes",
                  "--files", "index", "--init", "--status", "not-started")
        index = self.root / MODULE / "index.md"
        old = self.root / "07-graphics-case-study"
        claims = [line[2:] for p in sorted(old.glob("*.md")) for line in p.read_text().splitlines()
                  if line.startswith("- ")]
        self.assertEqual(len(claims), 9)
        rows = []
        for i, claim in enumerate(claims, 1):
            locations = re.findall(r"`([^`]+:\d+-\d+)`", claim)
            label = "Observed" if locations else "[Inference]"
            evidence = locations[0] if locations else "Source needed"
            rows.append(f"| {i} | {claim} | Architecture | {evidence} | — | — | {label} | — |")
        self.assertEqual(sum("[Inference]" in r for r in rows), 1)
        text = index.read_text(encoding="utf-8").replace(
            "## Open questions", "\n".join(rows) + "\n\n## Open questions\n\nSource needed for scheduling priority.")
        index.write_text(text.replace(" | — |", " | Not documented in the original |"), encoding="utf-8")
        topics = {"spsc-ring-buffer": "03-data-structures/fundamental",
                  "packed-sort-key": "04-algorithms/rendering"}
        for name, area in topics.items():
            file = self.root / area / (name + ".md")
            file.parent.mkdir(parents=True, exist_ok=True)
            notes = (self.root / "06-opengl" / file.name).read_text()
            file.write_text(notes.replace("\n", "\n> Type: Principle\n", 1)
                            + "\n## Uses in this project\n\n[Notes](../../07-module-case-studies/graphics/index.md)\n")
            append(file.parent.parent / "index.md", f"[{name}]({file.parent.name}/{file.name})")
            append(index, f"[{name}](../../{area}/{file.name})")
        for folder in (old, self.root / "06-opengl"):
            folder.rename(folder.with_suffix(".migrated"))
        self.tool("stamp", "--module", "graphics", "--project", SAMPLE, "--verification", "verified")
        self.tool("check", "--project", SAMPLE)
        self.assertIn("analysis_status: not-started", index.read_text(encoding="utf-8"))
        self.assertEqual(list(index.parent.iterdir()), [index])
        for original in LEGACY.glob("*/*.md"):
            archived = self.root / (original.parent.name + ".migrated") / original.name
            self.assertEqual(archived.read_bytes(), original.read_bytes())

    def test_invalid_module_and_missing_scope(self):
        self.tool("init")
        self.tool("stamp", "--module", "../bad", "--init", "--scope", "Fake", ok=False)
        self.tool("stamp", "--module", "jobs", "--init", ok=False)
        self.assertFalse((self.root / CASES / "jobs").exists())

    @unittest.skipUnless(shutil.which("c++"), "Requires a C++17 compiler")
    def test_renderer_trace(self):
        exe = self.root.parent / "trace"
        subprocess.run(["c++", "-std=c++17", "-Wall", "-Wextra", "-pedantic", "-I", SAMPLE / "include",
                        ROOT / "tests/renderer_trace.cpp", *sorted((SAMPLE / "src").glob("*.cpp")),
                        "-o", exe], check=True)
        run = subprocess.run([exe], capture_output=True, text=True, check=True, timeout=10)
        self.assertIn("13 draws in batch 3", run.stdout)


if __name__ == "__main__":
    unittest.main()
