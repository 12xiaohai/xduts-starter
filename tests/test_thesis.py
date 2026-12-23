import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "scripts/thesis.py"


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "论文 demo"
        self.run_cli("create")

    def run_cli(self, action, *args, fail=False):
        env = dict(os.environ, GIT_AUTHOR_NAME="Test", GIT_COMMITTER_NAME="Test",
                   GIT_AUTHOR_EMAIL="test@example.org", GIT_COMMITTER_EMAIL="test@example.org",
                   PYTHONUTF8="1", GIT_CONFIG_GLOBAL=os.devnull)
        p = subprocess.run([sys.executable, CLI, action, self.root, *args],
                           capture_output=True, env=env, encoding="utf8")
        self.assertEqual(p.returncode != 0, fail, p.stderr)
        return p.stdout + p.stderr

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, encoding="utf8")

    def test_import(self):
        self.run_cli("create", fail=True)
        src = self.root
        (src / "main.tex").rename(src / "school.tex")
        (src / "config/local.tex").touch()
        (src / ".git").mkdir()
        self.root = self.base / "second"
        self.run_cli("create", "--template", src, "--entry", "school.tex")
        self.assertTrue((self.root / "school.tex").exists())
        self.assertFalse((self.root / "config/local.tex").exists())
        self.assertFalse((self.root / ".git").exists())

    def test_sync(self):
        private = self.root / "private"
        private.mkdir()
        bib = private / "zotero.bib"
        out = private / "combined.bib"
        manual = self.root / "references/thesis.bib"
        before = manual.read_bytes()
        bib.write_text("@article{abc, title={测试}}", encoding="utf8")
        self.run_cli("sync")
        self.assertIn("测试", out.read_text(encoding="utf8"))
        self.assertIn("lamport1994latex", out.read_text(encoding="utf8"))
        saved = out.read_bytes()
        for bad in ("", "@book{Lamport1994latex, title={Duplicate}}"):
            bib.write_text(bad)
            self.run_cli("sync", fail=True)
            self.assertEqual(out.read_bytes(), saved)
        self.assertEqual(manual.read_bytes(), before)

    def test_history(self):
        for name in ("private/zotero.bib", "build/main.pdf", "config/local.tex", "config/shared.tex", "notes.txt",
                     "chapters/private/secret.tex", "figures/plot.pdf"):
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.touch()
        self.run_cli("snapshot")
        files = self.git("ls-files").splitlines()
        self.assertIn("figures/plot.pdf", files)
        self.assertIn("chapters/method.tex", files)
        self.assertIn("blind.tex", files)
        self.assertIn("config/degrees/academic-master.tex", files)
        self.assertFalse(any(p in " ".join(files) for p in ("private", "local.tex", "shared.tex", "build/", "notes.txt")))
        self.assertIn("No changes", self.run_cli("snapshot"))
        (self.root / "chapters/method.tex").unlink()
        self.run_cli("snapshot", "-m", "second")
        self.assertEqual(self.git("rev-list", "--count", "HEAD").strip(), "2")
        self.git("add", "notes.txt")
        self.assertIn("staged", self.run_cli("snapshot", fail=True))
        self.assertEqual(self.git("diff", "--cached", "--name-only").strip(), "notes.txt")

    def test_build_order(self):
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location("thesis", CLI)
        app = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app)
        private = self.root / "private"
        private.mkdir()
        bib = private / "zotero.bib"
        bib.write_text("@book{newkey, year={2026}}")

        def compile_stub(cmd, cwd, check):
            self.assertEqual(cmd[0], "latexmk")
            self.assertIn("newkey", (cwd / "private/combined.bib").read_text(encoding="utf8"))
            (cwd / "build").mkdir()
            (cwd / "build/main.pdf").touch()

        with patch.object(sys, "argv", [str(CLI), "build", str(self.root)]), patch.object(
                app.subprocess, "run", side_effect=compile_stub) as compiler:
            app.main()
            bib.write_text("")
            with self.assertRaises(ValueError):
                app.main()
            compiler.assert_called_once()

    def test_undergraduate(self):
        root = self.base / "本科"
        subprocess.run([sys.executable, CLI, "create", root, "--degree", "undergraduate"], check=True)
        self.assertIn(r"\documentclass{xduugthesis}", (root / "main.tex").read_text())
        meta = (root / "config/metadata.tex").read_text(encoding="utf8")
        self.assertIn("class-id", meta)
        self.assertIn("private/bbt.bib", meta)
        for key in ("graduate-type", "degree-type", "bio =", "sub-major", "supv-ent-title"):
            self.assertNotIn(key, meta)
        self.assertTrue((root / ".vscode/settings.json").exists())
        for target, degree in ((root, "academic-master"), (self.root, "undergraduate")):
            selector = target / "config/degree.tex"
            before = selector.read_bytes()
            p = subprocess.run([sys.executable, CLI, "degree", target, "--degree", degree], capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(before, selector.read_bytes())
