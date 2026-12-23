import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import thesis
import versions


class Profiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "sample"
        thesis.create(self.root, thesis.BUILTIN, "main.tex")

    def test_four_degrees_and_protection(self):
        selector = self.root / "config/degree.tex"
        self.assertIn("professional-master", selector.read_text())
        for name in thesis.DEGREES:
            thesis.select_degree(self.root, name)
            self.assertIn(name, selector.read_text())
            profile = (self.root / "config/degrees" / (name+".tex")).read_text(encoding="utf8")
            self.assertIn("博士" if "doctor" in name else "硕士", profile)
            self.assertIn("专业" if "professional" in name else "学术", profile)
        selector.write_text("custom")
        with self.assertRaises(ValueError):
            thesis.select_degree(self.root, "academic-master")
        self.assertEqual(selector.read_text(), "custom")

    def test_builds_without_zotero(self):
        local = self.root / "config/local.tex"
        local.write_text("private placeholder")
        def fake(cmd, cwd, check):
            directory = cwd / cmd[-2].split("=")[1]
            directory.mkdir(exist_ok=True, parents=True)
            (directory / Path(cmd[-1]).with_suffix(".pdf")).write_text(cmd[-1])
        with patch.object(thesis.subprocess, "run", side_effect=fake):
            for mode in ["formal", "blind", "formal"]:
                with patch.object(sys, "argv", ["thesis.py","build",str(self.root),"--mode",mode]):
                    thesis.main()
        self.assertEqual(local.read_text(), "private placeholder")
        self.assertEqual((self.root / "build/main.pdf").read_text(), "main.tex")
        self.assertEqual((self.root / "build/blind/blind.pdf").read_text(), "blind.tex")
        self.assertFalse((self.root / "private").exists())

    def test_versions(self):
        cls = self.root / "xdupgthesis.cls"
        cls.write_text(r"\ProvidesExplClass {xdupgthesis} {2025/04/26} {6.2.7.2} {Thesis}")
        output = io.StringIO()
        data = ["XeTeX (TeX Live 2025)", "TeX Live version 2025", str(cls),
                "revision: 123", "end-of-header\nxduts u 123 124 88\nend-of-updates"]
        with patch.object(versions, "query", side_effect=data) as call, contextlib.redirect_stdout(output):
            self.assertTrue(versions.inspect(True))
            self.assertIn("--list", call.call_args.args)
        for value in ["6.2.7.2", "2025", "xduts u 123 124"]:
            self.assertIn(value, output.getvalue())
        with patch.object(versions, "query", return_value="") as call:
            self.assertFalse(versions.inspect())
            self.assertFalse(any("--list" in c.args for c in call.call_args_list))
