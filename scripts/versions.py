"""Inspect the active TeX tools without installing or updating anything."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess


def query(name, *args):
    exe = shutil.which(name)
    if not exe:
        return ""
    try:
        proc = subprocess.run([exe, *args], capture_output=True, text=True,
                              errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(exc)
        return ""
    if proc.returncode:
        print(proc.stderr.strip() or proc.stdout.strip())
        return ""
    return proc.stdout.strip()


def class_version(text):
    clean = re.sub(r"%[^\n]*", "", text)
    match = re.search(r"\\ProvidesExplClass\s*\{xdu(?:pg|ug)thesis\}\s*\{([^}]+)\}\s*\{([^}]+)\}", clean)
    if match:
        return f"{match[2]} ({match[1]})"
    match = re.search(r"\\ProvidesClass\s*\{xdu(?:pg|ug)thesis\}\s*\[([^\]]+)\]", clean)
    return match[1] if match else None


def inspect(updates=False, undergraduate=False):
    engine = query("xelatex", "--version")
    print("XeLaTeX:", engine.splitlines()[0] if engine else "not detected")
    manager = query("tlmgr", "--version")
    year = re.search(r"TeX Live(?:\s+[^\n]*?version)?\s+(20\d\d)", engine or manager, re.I)
    if not year:
        year = re.search(r"TeX Live[^\n]*?\b(20\d\d)\b", manager, re.I)
    print("TeX Live:", year[1] if year else "unknown")
    location = query("kpsewhich", "xduugthesis.cls" if undergraduate else "xdupgthesis.cls")
    version = None
    if location:
        try:
            version = class_version(Path(location).read_text(encoding="utf-8-sig", errors="replace"))
        except OSError as exc:
            print(exc)
    print("XDUTS active class:", version or "unknown", location or "not detected")
    if manager:
        info = query("tlmgr", "info", "--only-installed", "xduts")
        for line in info.splitlines():
            if line.startswith(("cat-version:", "revision:", "installed:")):
                print("xduts", line)
    if updates:
        listing = query("tlmgr", "--machine-readable", "update", "--list") if manager else ""
        if "end-of-updates" not in listing:
            print("Update status unknown. Check tlmgr, repository and TeX Live release compatibility.")
            return False
        for package in ("xduts", "texlive.infra"):
            row = re.search(r"^" + re.escape(package) + r"\s+.*$", listing, re.M)
            print(row[0] if row else f"{package}: no change listed in this repository")
    return bool(engine and version and year)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--updates", action="store_true", help="Query configured TeX Live repository")
    parser.add_argument("--undergraduate", action="store_true", help="Check xduugthesis.cls")
    args = parser.parse_args()
    raise SystemExit(0 if inspect(args.updates, args.undergraduate) else 1)
