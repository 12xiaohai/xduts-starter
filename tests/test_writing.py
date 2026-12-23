import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1] / "scripts"


class Writing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "论文 demo"
        self.env = dict(os.environ, PYTHONUTF8="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_AUTHOR_NAME="Example", GIT_COMMITTER_NAME="Example",
                        GIT_AUTHOR_EMAIL="test@example.org", GIT_COMMITTER_EMAIL="test@example.org")
        self.cli("create", "--degree", "academic-master", tool="thesis")

    def cli(self, action, *args, tool="writing", fail=False):
        cmd = [sys.executable, BASE / (tool + ".py")]
        if action:
            cmd.append(action)
        p = subprocess.run([*cmd,self.root,*args],env=self.env,capture_output=True,encoding="utf8")
        self.assertEqual(p.returncode!=0,fail,p.stdout+p.stderr)
        if fail:
            self.assertNotIn("Traceback",p.stderr)
        return p.stdout+p.stderr

    def test_progress_plan(self):
        self.cli("note","--done","第一章","--next","测试")
        self.cli("note","--done","第二章","--next","复核")
        self.cli("outline","--topic","传热","--kind","experiment","--chapter","材料","--chapter","结果")
        text=self.cli("resume")
        for term in ["第一章","第二章","传热","材料","academic-master"]:
            self.assertIn(term,text)
        self.cli("activate")
        self.assertTrue((self.root/".thesis/main.before-plan.tex").exists())
        self.assertIn("chapters/plan/index",(self.root/"main.tex").read_text())
        self.cli("",tool="preflight")
        self.cli("activate",fail=True)

    def test_protect_existing(self):
        path=self.root/"chapters/introduction.tex"
        path.write_text("custom")
        self.cli("outline","--topic","测试","--kind","engineering")
        self.cli("activate",fail=True)
        self.assertEqual(path.read_text(),"custom")
        self.assertIn("chapters/introduction",(self.root/"main.tex").read_text())

    def test_recovery(self):
        self.cli("note","--done","one","--next","two")
        self.cli("snapshot","-m","initial",tool="thesis")
        path=self.root/"chapters/results.tex"
        old=subprocess.check_output(["git","show","HEAD:chapters/results.tex"],cwd=self.root,env=self.env)
        path.write_text("changed")
        self.assertIn("initial",self.cli("history"))
        self.assertIn("changed",self.cli("diff","HEAD"))
        self.cli("recover","HEAD","chapters/results.tex")
        self.assertEqual(next((self.root/".thesis/recovered").rglob("results.tex")).read_bytes(),old)
        self.assertEqual(path.read_text(),"changed")
        self.cli("recover","HEAD","chapters/results.tex",fail=True)
        self.cli("recover","HEAD","chapters/../main.tex",fail=True)

    def test_plots(self):
        data=self.root/"实验.csv"
        data.write_text("x,y\n1,2\n2,3\n")
        for kind in ("line","bar","scatter"):
            self.cli("plot",kind,kind,"--caption","效率 50%","--csv",data,"--x","x","--y","y")
            body=(self.root/f"figures/{kind}.tex").read_text(encoding="utf8")
            self.assertIn("(2,3)",body)
            self.assertIn(r"50\%",body)
        self.cli("plot","flow","process","--caption","测试","--step","a","--step","b")
        self.assertIn("pgfplots",(self.root/"config/plots.tex").read_text())
        data.write_text("x,y\n1,NaN\n")
        self.cli("plot","line","bad","--caption","bad","--csv",data,"--x","x","--y","y",fail=True)
        self.assertFalse((self.root/"figures/bad.tex").exists())

    def test_review(self):
        self.cli("",tool="preflight")
        with (self.root/"chapters/results.tex").open("a",encoding="utf8") as f:
            f.write("\n"+r"显著提升 \eqref{eq:mean} \ref{broken} \cite{bad} \label{chap:intro} % \ref{ignore}")
        report=self.cli("","--language",tool="preflight",fail=True)
        for term in ["重复标签","broken","bad","基线","results.tex:"]:
            self.assertIn(term,report)
        self.assertNotIn("ignore",report)
        self.assertNotIn("eq:mean",report)
