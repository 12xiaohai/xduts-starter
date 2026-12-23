import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import install_zotero as installer
import zotero
import thesis


class ZoteroTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "论文 demo"
        thesis.create(self.root, thesis.BUILTIN, "main.tex")
        self.export = self.root / "private/bbt.bib"

    def test_registration(self):
        def register(method, params):
            self.assertEqual(method, "autoexport.add")
            self.assertEqual(params[:3], ["//论文", "Better BibTeX", str(self.export)])
            self.assertFalse(params[-1])
            self.export.write_text("@article{first, year={2025}}")
            return {"key": "ABCD", "id": 2, "libraryID": 1}

        with patch.object(zotero, "rpc", side_effect=register) as api:
            zotero.configure(self.root, "//论文", 0)
            zotero.configure(self.root, "//论文", 0)
            with self.assertRaises(ValueError):
                zotero.configure(self.root, "//other", 0)
            self.assertEqual(api.call_count, 2)
        self.export.write_text("@article{second, year={2026}}")
        thesis.sync(self.root)
        self.export.write_text("")
        thesis.sync(self.root)
        self.assertFalse((self.root / "private/combined.bib").exists())
        self.export.write_text("@article{lamport1994latex, year={2026}}")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            thesis.sync(self.root)

    def test_protect_existing_and_invalid(self):
        self.export.parent.mkdir()
        self.export.write_text("personal")
        with patch.object(zotero, "rpc") as api:
            for name in ("//", "/Group/foo", "//Thesis"):
                with self.assertRaises(ValueError):
                    zotero.configure(self.root, name, 0)
            api.assert_not_called()
        self.assertEqual(self.export.read_text(), "personal")

    def test_pending(self):
        with patch.object(zotero, "rpc", return_value={"key": "A"}):
            with self.assertRaisesRegex(ValueError, "pending"):
                zotero.configure(self.root, "//Paper", 0)
        self.assertTrue(self.export.with_suffix(".json").exists())

    def test_profile_safety(self):
        ini = self.base / "profiles.ini"
        single = "[Profile0]\nIsRelative=1\nPath=default\n"
        ini.write_text(single)
        folder = self.base / "default"
        folder.mkdir()
        self.assertEqual(installer.profile(ini), folder)
        installer.stage(folder, b"original")
        installer.stage(folder, b"replacement")
        self.assertEqual(next((folder / "extensions").glob("*.xpi")).read_bytes(), b"original")
        ini.write_text(single + "[Profile1]\nIsRelative=1\nPath=second\n")
        self.assertIsNone(installer.profile(ini))

    def test_package(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("manifest.json", json.dumps({"applications":{"zotero":{"id":installer.PLUGIN}}}))
        data = buf.getvalue()
        asset = {"name":"zotero-better-bibtex-8.0.1.xpi",
                 "browser_download_url":f"https://github.com/{installer.REPO}/releases/download/8/a.xpi",
                 "digest":"sha256:" + hashlib.sha256(data).hexdigest()}
        info = json.dumps({"assets":[asset]})
        with patch.object(installer, "download", side_effect=[info, data, info, data+b"x"]):
            self.assertEqual(installer.fetch_plugin(), data)
            with self.assertRaisesRegex(ValueError, "digest"):
                installer.fetch_plugin()

    def test_windows_bootstrap(self):
        ini = self.base / "Zotero/Zotero/profiles.ini"
        folder = ini.parent / "Profiles/test"
        folder.mkdir(parents=True)
        ini.write_text("[Profile0]\nIsRelative=1\nPath=Profiles/test\n")
        from unittest.mock import Mock
        ready = Mock(side_effect=[ValueError("not running"), None])
        with patch.dict(installer.os.environ, {"APPDATA":str(self.base)}), \
             patch.object(installer, "find_app", side_effect=[None, "zotero.exe"]), \
             patch.object(installer, "running", return_value=False), \
             patch.object(installer, "fetch_plugin", return_value=b"fixture"), \
             patch.object(installer.shutil, "which", return_value="winget"), \
             patch.object(installer.subprocess, "run") as run, \
             patch.object(installer.subprocess, "Popen") as launch, \
             patch.object(installer, "os", name="nt", environ=installer.os.environ) as system:
            system.name = "nt"
            installer.install(ready)
            self.assertIn("DigitalScholar.Zotero", run.call_args.args[0])
            launch.assert_called_once_with(["zotero.exe"])
            ready.assert_called_with(90)
        self.assertTrue((folder / "extensions" / (installer.PLUGIN + ".xpi")).is_file())
