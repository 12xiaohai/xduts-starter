"""Add research tools to an existing XDUTS Starter project."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import webbrowser
import zipfile

import thesis
import zotero

CONNECTOR_URL = "https://www.zotero.org/download/"


def connector_url():
    if sys.platform == "win32":
        import winreg
        key = r"Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\UserChoice"
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as handle:
                browser = winreg.QueryValueEx(handle, "ProgId")[0].lower()
        except OSError:
            return CONNECTOR_URL
        if browser.startswith("chromehtml"):
            return "https://chromewebstore.google.com/detail/zotero-connector/ekhagklcjbdpajgpjgmbionohlpdbjgc"
        if browser.startswith("msedgehtm"):
            return "https://microsoftedge.microsoft.com/addons/detail/nmhdhpibnnopknkmonacoephklnflpho"
    return CONNECTOR_URL


def connector(open_page=True):
    url = connector_url()
    print(f"Zotero Connector: {url}")
    if open_page and not webbrowser.open_new_tab(url):
        raise ValueError("Browser unavailable. Open the printed URL in your research browser.")
    print("Manual check pending: choose Zotero Connector for your browser and confirm."
          " Safari: enable it in Settings > Extensions. Test saving an article to your collection.")


def ensure_git(install):
    if not shutil.which("git") and install:
        if os.name == "nt":
            subprocess.run(["winget", "install", "--id", "Git.Git", "--exact",
                            "--source", "winget"], check=True)
            for key in ("ProgramW6432", "ProgramFiles", "LOCALAPPDATA"):
                for sub in ("Git/cmd", "Programs/Git/cmd"):
                    if key in os.environ:
                        folder = Path(os.environ[key]) / sub
                        if (folder / "git.exe").is_file():
                            os.environ["PATH"] = str(folder) + os.pathsep + os.environ.get("PATH", "")
                            return
        elif sys.platform == "darwin" and shutil.which("brew"):
            subprocess.run(["brew", "install", "git"], check=True)
        elif shutil.which("apt-get"):
            sudo = [] if os.geteuid() == 0 else ["sudo"]
            subprocess.run([*sudo, "apt-get", "install", "git"], check=True)
    if not shutil.which("git"):
        raise ValueError("Install Git and restart your terminal.")


def research(root, collection, install=False, open_page=True):
    if not (root / "main.tex").is_file() or not (root / "config/metadata.tex").is_file():
        raise ValueError("Expected an existing XDUTS Starter project.")

    def version_control():
        ensure_git(install)
        thesis.snapshot(root, "Save XDUTS thesis sources")

    def bibliography():
        if install and os.name == "nt":
            from install_zotero import install as bootstrap
            bootstrap(zotero.ready)
        else:
            zotero.ready(5)
        zotero.configure(root, collection, 20)

    failed = []
    for name, operation in [("Git", version_control), ("Zotero / Better BibTeX", bibliography),
                            ("Connector", lambda: connector(open_page))]:
        try:
            print(f"[{name}]", flush=True)
            operation()
        except (OSError, ValueError, subprocess.SubprocessError, webbrowser.Error,
                zipfile.BadZipFile, KeyError) as exc:
            failed.append(name)
            print(getattr(exc, "stderr", None) or str(exc), file=sys.stderr)
    if failed:
        raise ValueError("Incomplete: " + ", ".join(failed) +
                         ". Keep this project and retry the missing steps. See README.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path)
    parser.add_argument("--collection", default="//XDUTS")
    parser.add_argument("--install", action="store_true")
    parser.add_argument("--no-browser", action="store_true", help="Print Connector URL only")
    parser.add_argument("--connector-only", action="store_true")
    args = parser.parse_args()
    if args.connector_only:
        connector(not args.no_browser)
    elif args.project:
        research(args.project.resolve(strict=True), args.collection, args.install, not args.no_browser)
    else:
        parser.error("Specify a project directory or --connector-only")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, webbrowser.Error) as exc:
        raise SystemExit(str(exc))
