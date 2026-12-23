"""Configure local Better BibTeX automatic export for an XDUTS project."""
import argparse
import json
from pathlib import Path
import subprocess
import time
import urllib.request

from thesis import project_file, sync


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def rpc(method, params):
    body = json.dumps(dict(jsonrpc="2.0", id=1, method=method, params=params)).encode()
    req = urllib.request.Request("http://127.0.0.1:23119/better-bibtex/json-rpc", body,
                                 {"Content-Type": "application/json", "Accept": "application/json"})
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with client.open(req, timeout=3 if method == "api.ready" else 45) as response:
        reply = json.load(response)
    if not isinstance(reply, dict) or reply.get("id") != 1 or "result" not in reply:
        raise ValueError(f"{method}: {reply}")
    return reply["result"]


def ready(seconds):
    end = time.monotonic() + seconds
    while True:
        try:
            version = rpc("api.ready", [])
            if not isinstance(version, dict) or not all(version.get(k) for k in ("zotero", "betterbibtex")):
                raise ValueError("Unexpected Better BibTeX response")
            print(version)
            return
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            if time.monotonic() >= end:
                raise ValueError(f"Start Zotero with Better BibTeX enabled: {exc}") from exc
            time.sleep(1)


def signature(path):
    try:
        info = path.stat()
        return info.st_mtime_ns, info.st_size, info.st_ino
    except FileNotFoundError:
        return None


def configure(root, collection, wait, expected=None):
    if not collection.startswith("//") or any(not part.strip() or part in (".", "..")
                                               for part in collection[2:].split("/")):
        raise ValueError("Use a personal collection like //Thesis")
    metadata = project_file(root, "config/metadata.tex").read_text(encoding="utf-8")
    if "references/thesis.bib,private/bbt.bib" not in metadata:
        raise ValueError("Update config/metadata.tex first. See README.")
    if not project_file(root, "references/thesis.bib").is_file():
        raise ValueError("Missing references/thesis.bib")
    local = project_file(root, "config/local.tex")
    if local.exists() and "bib-resource" in local.read_text(encoding="utf-8"):
        raise ValueError("Check the local bib-resource override first.")
    (root / "private").mkdir(exist_ok=True)
    export = project_file(root, "private/bbt.bib")
    record = project_file(root, "private/bbt.json")
    spec = {"collection": collection, "path": str(export)}
    if record.exists():
        if json.loads(record.read_text(encoding="utf-8")) != spec:
            raise ValueError("Different collection or moved project. Review existing BBT exports first.")
        print("Rechecking registered export.")
    else:
        if export.exists() or project_file(root, "private/combined.bib").exists():
            raise ValueError("Existing bibliography protected. See README for migration.")
    before = signature(export)
    result = rpc("autoexport.add", [collection, "Better BibTeX", str(export),
                                   {"exportNotes": False, "useJournalAbbreviation": False}, False])
    if not isinstance(result, dict) or not result.get("key"):
        raise ValueError(f"Check Zotero registration: {result}")
    if not record.exists():
        with record.open("x", encoding="utf-8") as f:
            json.dump(spec, f, ensure_ascii=False)
        print(f"Registered {collection} -> {export}")
    end = time.monotonic() + wait
    while True:
        state = signature(export)
        if state and state != before:
            time.sleep(0.25)
            if signature(export) == state:
                sync(root)
                import bibcheck
                keys = bibcheck.parse(export.read_text(encoding="utf-8-sig"), export, warn=False)
                if expected and expected not in keys:
                    raise ValueError("本次导出未找到指定引用键，请检查分类和引用键。")
                print(f"观察到导出文件更新，共 {len(keys)} 条。" if keys else "文件已更新，分类为空，尚未验证真实文献。")
                return
        if time.monotonic() >= end:
            raise ValueError("Export pending：未观察到新导出，旧文件不代表最新状态。检查 Automatic exports 或添加文献后重试。")
        time.sleep(0.5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path)
    parser.add_argument("--collection", default="//XDUTS")
    parser.add_argument("--wait", type=int, default=0)
    parser.add_argument("--install", action="store_true", help="Windows: install and launch Zotero with BBT")
    parser.add_argument("--expect-key", help="Require this citation key in the refreshed export")
    args = parser.parse_args()
    if args.expect_key and not args.project:
        parser.error("--expect-key requires a project")
    if args.install:
        from install_zotero import install
        install(ready)
    else:
        ready(args.wait)
    if args.project:
        configure(args.project.resolve(strict=True), args.collection, 20, args.expect_key)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        raise SystemExit(str(exc))
