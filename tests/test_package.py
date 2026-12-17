"""Run from the repository root with python3 -m unittest discover -s tests -v."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "cpp-architectural-review-board"
SKILL = PLUGIN / "skills" / "cpp-review-board"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_target(page, href):
    parts = urlsplit(href)
    if parts.scheme or parts.netloc:
        return
    path = (page.parent / unquote(parts.path)).resolve() if parts.path else page
    boundary = PLUGIN if page.is_relative_to(PLUGIN) else ROOT
    if not path.is_relative_to(boundary) or not path.is_file():
        raise ValueError(f"Missing or out-of-package target in {page}: {href}")
    if parts.fragment.startswith("L") and path.suffix == ".cpp":
        span = re.fullmatch(r"L(\d+)(?:-L(\d+))?", parts.fragment)
        if not span:
            raise ValueError(f"Invalid line fragment: {href}")
        first, last = span.groups()
        if not 1 <= int(first) <= int(last or first) <= len(path.read_text().splitlines()):
            raise ValueError(f"Out-of-range source citation: {href}")


class PackageTests(unittest.TestCase):
    def test_marketplace(self):
        catalog = read_json(ROOT / ".agents/plugins/marketplace.json")
        self.assertEqual(catalog["name"], "cpp-review-board")
        entry, = catalog["plugins"]
        self.assertEqual(entry["name"], PLUGIN.name)
        self.assertEqual(entry["source"]["source"], "local")
        self.assertEqual((ROOT / entry["source"]["path"]).resolve(), PLUGIN)
        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")

    def test_manifest_parity(self):
        portable = read_json(PLUGIN / "plugin.json")
        compatibility = read_json(PLUGIN / ".codex-plugin/plugin.json")
        self.assertEqual(portable["name"], PLUGIN.name)
        self.assertRegex(portable["version"], r"^\d+\.\d+\.\d+$")
        for k in ("name", "version", "description", "license", "author", "repository"):
            self.assertEqual(portable[k], compatibility[k])
        ui = portable["extensions"]["com.openai"]["interface"]
        self.assertEqual(ui, compatibility["interface"])
        self.assertEqual(ui["displayName"], "C++ Architectural Review Board")
        self.assertEqual((PLUGIN / compatibility["skills"]).resolve(), SKILL.parent)
        for key in ("composerIcon", "logo"):
            image = (PLUGIN / ui[key]).read_bytes()
            self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(portable["license"], "MIT")
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (PLUGIN / "LICENSE").read_bytes())

    def test_skill(self):
        body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(body.startswith("---\n"))
        header, _, content = body[4:].partition("\n---\n")
        self.assertIn("name: " + SKILL.name, header.splitlines())
        self.assertIn("description: ", header)
        for folder in ("references", "templates"):
            files = list((SKILL / folder).glob("*.md"))
            self.assertTrue(files)
            for path in files:
                self.assertIn(path.relative_to(SKILL).as_posix(), content)

    def test_documentation_links(self):
        for page in ROOT.rglob("*.md"):
            for href in re.findall(r"\[[^\]]*\]\(([^)\n]+)\)", page.read_text(encoding="utf-8")):
                with self.subTest(page=page.name, href=href):
                    check_target(page, href)

    def test_rejects_incorrect_evidence(self):
        review = ROOT / "examples/frame-queue/review.md"
        for href in ("missing.md", "frame_queue.cpp#L5000", "frame_queue.cpp#L11-L8"):
            with self.assertRaises(ValueError):
                check_target(review, href)

    @unittest.skipUnless(shutil.which("c++"), "A C++17 compiler is required for the example")
    def test_batch_contract(self):
        source = ROOT / "examples/frame-queue/frame_queue.cpp"
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "frame-queue"
            subprocess.run(["c++", "-std=c++17", "-pedantic", "-Wall", "-Wextra",
                            str(source), "-o", str(exe)], check=True)
            result = subprocess.run([str(exe)], capture_output=True, text=True, check=True)
            self.assertEqual([line.split() for line in result.stdout.splitlines()],
                             [["10", "11", "20", "20", "21"], ["10", "11", "20", "21"]])


if __name__ == "__main__":
    unittest.main()
