"""Windows bootstrap. Never edit a running profile or replace an installed XPI."""
import configparser
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import urllib.request
import zipfile


REPO = "retorquere/zotero-better-bibtex"
PLUGIN = "better-bibtex@iris-advies.com"


def download(url, limit):
    request = urllib.request.Request(url, headers={"User-Agent": "xduts-starter"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Oversized download")
    return data


def fetch_plugin():
    release = json.loads(download(f"https://api.github.com/repos/{REPO}/releases/latest", 2000000))
    assets = [a for a in release["assets"]
              if re.fullmatch(r"zotero-better-bibtex-[\d.]+\.xpi", a["name"])]
    if len(assets) != 1:
        raise ValueError("Check the official Better BibTeX release assets.")
    asset = assets[0]
    url = asset["browser_download_url"]
    if not url.lower().startswith(f"https://github.com/{REPO}/releases/download/"):
        raise ValueError("Unexpected release URL")
    data = download(url, 64 * 1024 * 1024)
    if asset.get("digest") != "sha256:" + hashlib.sha256(data).hexdigest():
        raise ValueError("Missing or mismatched GitHub SHA-256 digest")
    with zipfile.ZipFile(io.BytesIO(data)) as xpi:
        manifest = json.loads(xpi.read("manifest.json"))
        if manifest["applications"]["zotero"]["id"] != PLUGIN:
            raise ValueError("Unexpected Zotero plugin ID")
    return data


def profile(ini):
    config = configparser.ConfigParser(interpolation=None)
    config.read(ini, encoding="utf-8-sig")
    profiles = [config[s] for s in config if re.fullmatch("Profile[0-9]+", s)]
    if len(profiles) != 1 or profiles[0].get("IsRelative") != "1":
        return None
    folder = (ini.parent / profiles[0]["Path"]).resolve()
    if ini.parent.resolve() not in folder.parents or not folder.is_dir():
        return None
    return folder


def find_app():
    for env in ("ProgramW6432", "ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
        if env in os.environ:
            for sub in ("Zotero", "Programs/Zotero"):
                exe = Path(os.environ[env]) / sub / "zotero.exe"
                if exe.is_file():
                    return exe
    return shutil.which("zotero.exe")


def running():
    listing = subprocess.check_output(["tasklist.exe", "/FI", "IMAGENAME eq zotero.exe", "/FO", "CSV"])
    return b'"zotero.exe"' in listing.lower()


def stage(folder, data):
    extensions = folder / "extensions"
    extensions.mkdir(exist_ok=True)
    if extensions.resolve().parent != folder.resolve():
        raise ValueError("Unexpected extensions directory")
    target = extensions / (PLUGIN + ".xpi")
    if not target.exists():
        with target.open("xb") as f:
            f.write(data)


def install(ready):
    if os.name != "nt":
        raise ValueError("--install supports Windows only.")
    try:
        ready(0)
        return
    except ValueError:
        pass
    app = find_app()
    if not app:
        if not shutil.which("winget"):
            raise ValueError("Install Windows App Installer (winget) first.")
        subprocess.run(["winget", "install", "--id", "DigitalScholar.Zotero", "--exact",
                        "--source", "winget"], check=True)
        app = find_app()
    if not app:
        raise ValueError("Zotero executable not found after installation.")
    ini = Path(os.environ["APPDATA"]) / "Zotero/Zotero/profiles.ini"
    if running():
        try:
            ready(10)
            return
        except ValueError:
            raise ValueError("Exit Zotero normally, then rerun --install. No profile was modified.")
    if not ini.exists() and not any((ini.parent / "Profiles").glob("*")):
        subprocess.run([app, "-CreateProfile", "default"], timeout=45, check=True)
    folder = profile(ini)
    fallback = None
    if folder is None or not (folder / "extensions" / (PLUGIN + ".xpi")).exists():
        data = fetch_plugin()
        fallback = Path(tempfile.mkdtemp(prefix="xduts-")) / "better-bibtex.xpi"
        fallback.write_bytes(data)
        print(f"Verified plugin file: {fallback}", flush=True)
        if folder and not running():
            stage(folder, data)
    if not running():
        subprocess.Popen([app])
    try:
        ready(90)
    except ValueError as exc:
        hint = f"Tools > Plugins > Install Plugin From File: {fallback}" if fallback else "Check plugin compatibility and enable Better BibTeX."
        raise ValueError(f"{exc}\n{hint}\nRetry once enabled.") from exc
    if fallback:
        fallback.unlink()
        fallback.parent.rmdir()
