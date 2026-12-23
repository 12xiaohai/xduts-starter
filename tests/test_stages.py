import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stages
import thesis


class Stages(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "论文 demo"
        thesis.create(self.root, thesis.BUILTIN, "main.tex")
        self.base = self.root / stages.BASE

    def test_profiles(self):
        for name, code in stages.CODES.items():
            thesis.select_degree(self.root, name)
            self.assertEqual(stages.degree(self.root), name)
            for item, (_, cls, _, _) in stages.SOURCES.items():
                entry = stages.render(self.root, name, item, cls, "references/thesis")
                self.assertIn(f"[{code}]{{{cls}}}", entry)
        shutil.copytree(stages.ASSETS.parent / "undergraduate", self.root, dirs_exist_ok=True)
        stages.init(self.root)
        self.assertEqual(stages.degree(self.root), "undergraduate")
        self.assertIn("非学校提交表", stages.read(self.base / "midterm/body.tex"))
        self.assertIn("xduugtp", stages.render(self.root, "undergraduate", "proposal", "", "lib"))

    def test_reuse_and_protection(self):
        main = (self.root / "main.tex").read_bytes()
        stages.init(self.root)
        goals = self.base / "materials/goals.tex"
        goals.write_text("first")
        for item in stages.SOURCES:
            self.assertIn(r"\material{goals}", stages.read(self.base / item / "body.tex"))
        with self.assertRaises(FileExistsError):
            stages.init(self.root)
        stages.export(self.root, "goals")
        goals.write_text("second")
        with self.assertRaises(FileExistsError):
            stages.export(self.root, "goals")
        self.assertEqual(stages.read(self.root / "chapters/reused/goals.tex").strip(), "first")
        self.assertEqual(main, (self.root / "main.tex").read_bytes())
        with self.assertRaises(ValueError):
            stages.check(self.root, "academic-doctor")

    def test_configuration(self):
        config = self.root / "config"
        for stem in ("shared", "local"):
            shutil.copyfile(config / (stem + ".example.tex"), config / (stem + ".tex"))
        values = stages.metadata(self.root)
        self.assertEqual(values["title"], "论文标题")
        self.assertIn("student-id", values)
        self.assertEqual(stages.bibliography(self.root), "references/thesis")
        (self.root / "private").mkdir(exist_ok=True)
        (self.root / "private/bbt.bib").write_text("@book{x,author={A},title={X},year={2020}}")
        self.assertEqual(stages.bibliography(self.root), "references/thesis,private/bbt")

    def test_reject_unverified_class(self):
        stages.init(self.root)
        with patch("urllib.request.urlopen", return_value=io.BytesIO(b"wrong")):
            with self.assertRaises(ValueError):
                stages.fetch(self.root, "proposal", True)
        self.assertFalse((self.base / "classes/xdupgtp.cls").exists())
