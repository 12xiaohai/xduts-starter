import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import research


class Research(unittest.TestCase):
    def test_urls(self):
        registry = MagicMock()
        with patch.dict(sys.modules, {"winreg": registry}), patch.object(sys, "platform", "win32"):
            for browser, host in [("ChromeHTML","chromewebstore.google.com"), ("MSEdgeHTM","microsoftedge.microsoft.com"),
                                  ("FirefoxURL","www.zotero.org")]:
                registry.QueryValueEx.return_value = (browser, 1)
                self.assertIn(host, research.connector_url())

    def test_connector_only(self):
        with patch.object(research.webbrowser, "open_new_tab") as launch, patch.object(research, "research") as full:
            with patch.object(sys, "argv", ["research.py","--connector-only","--no-browser"]):
                research.main()
            launch.assert_not_called()
            full.assert_not_called()
            research.connector()
            launch.assert_called_once_with(research.connector_url())

    def test_partial_failure(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t) / "thesis"
            research.thesis.create(root, research.thesis.BUILTIN, "main.tex")
            env = dict(GIT_AUTHOR_NAME="Test", GIT_COMMITTER_NAME="Test", GIT_AUTHOR_EMAIL="test@example.org",
                       GIT_COMMITTER_EMAIL="test@example.org", GIT_CONFIG_GLOBAL=os.devnull)
            run = subprocess.run
            def isolated_run(*args, **kwargs):
                return run(*args, env={**os.environ, **env}, **kwargs)
            with patch.object(subprocess, "run", side_effect=isolated_run), patch.object(research.zotero, "ready", side_effect=ValueError("offline")), \
                    patch.object(research, "connector") as opener:
                with self.assertRaisesRegex(ValueError,"Incomplete: Zotero"):
                    research.research(root, "//Paper")
                opener.assert_called_once_with(True)
                self.assertEqual(subprocess.check_output(["git","rev-list","--count","HEAD"],cwd=root).strip(), b"1")
                self.assertFalse(subprocess.check_output(["git","remote"],cwd=root))

    def test_collection(self):
        with patch.object(research, "ensure_git") as git, patch.object(research.thesis,"snapshot"), \
             patch.object(research.zotero,"ready"), patch.object(research.zotero,"configure") as configure, \
             patch.object(research,"connector") as opener:
            research.research(research.thesis.BUILTIN, "//毕业论文", open_page=False)
            git.assert_called_once_with(False)
            configure.assert_called_once_with(research.thesis.BUILTIN, "//毕业论文", 20)
            opener.assert_called_once_with(False)
