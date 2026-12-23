"""Read-only checks for an XDUTS workstation and project."""
import argparse
import importlib.util
from pathlib import Path
import re
import shutil
import sys
import urllib.request

import bibcheck
from versions import query, class_version

RULES = [
    (r"File .* not found|I couldn't open database file", "缺少文件，请核对路径、大小写和宏包"),
    (r"undefined control sequence", "未定义命令，请检查拼写及所需宏包"),
    (r"undefined (references|citations)|(?:Citation|Reference).*undefined|didn't find a database entry",
     "引用未解析，请核对 cite 键、label 和文献导出，再用 latexmk 编译"),
    (r"Missing character|font .* cannot be found|fontspec error", "缺字或字体不可用，请检查字体配置"),
    (r"multiply defined|Repeated entry", "标签或文献键重复，请重命名并更新引用"),
    (r"Overfull \\[hv]box", "内容超出版心，请检查长公式、表格或图片"),
    (r"Missing \$ inserted", "数学模式分隔符可能不成对"),
    (r"^!|\.tex:\d+:|LaTeX Error|Fatal error|Emergency stop", "请从首条错误开始检查源文件")
]


def diagnose(log):
    messages = []
    for number, line in enumerate(log.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for pattern, hint in RULES:
            if re.search(pattern, line, re.I):
                messages.append(f"{log.name}:{number} {hint} | {line.strip()[:160]}")
                break
    return messages


def doctor(args):
    errors = []
    root = args.project
    def report(label, ok, remedy):
        print(f"[通过] {label}" if ok else f"[需处理] {label} — {remedy}")
        if not ok:
            errors.append(label)

    disk = root if root and root.is_dir() else Path.cwd()
    print(f"当前目录所在分区剩余 {shutil.disk_usage(disk).free / 2**30:.1f} GiB，请另核对安装盘。")
    ug = args.undergraduate
    if root:
        entry = root / "main.tex"
        report("论文入口", entry.is_file(), "选择包含 main.tex 的论文目录")
        if entry.is_file():
            ug = "xduugthesis" in entry.read_text(encoding="utf-8-sig")
    for exe in ("xelatex", "latexmk", "bibtex", "kpsewhich"):
        report(exe, shutil.which(exe), "检查 TeX Live 或 MacTeX 及 PATH，安装后重启终端")
    if shutil.which("xelatex"):
        print(query("xelatex", "--version").split("\n")[0])
    if shutil.which("kpsewhich"):
        for file in ("xduugthesis.cls" if ug else "xdupgthesis.cls", "xdufont.sty", "gbt7714.sty",
                     "gbt7714-numerical.bst", "FandolSong-Regular.otf", "texgyretermes-regular.otf"):
            location = query("kpsewhich", file)
            report(file, location, "Fandol 已归档，请按 README 中文字体兼容性说明补齐" if file.startswith("Fandol") else "检查 xduts、gbt7714、tex-gyre 宏包")
            if location and file.endswith(".cls"):
                print("XDUTS", class_version(Path(location).read_text(encoding="utf8", errors="replace")) or "版本未知")
    if not args.no_editor:
        report("VS Code", shutil.which("code"), "检查 code 命令和编辑器安装路径")
        if shutil.which("code"):
            report("LaTeX Workshop", "james-yu.latex-workshop" in query("code", "--list-extensions").lower().splitlines(),
                   "请在 VS Code 中安装 LaTeX Workshop")
    if args.full:
        report("Git", shutil.which("git"), "安装 Git 并配置提交身份")
        import zotero
        try:
            zotero.ready(0)
            report("Zotero 和 Better BibTeX", True, "")
        except (OSError, ValueError):
            report("Zotero 和 Better BibTeX", False, "启动 Zotero，确认插件已启用并检查 23119 端口")
        print("Connector 需在常用浏览器中实际收藏一篇文章验证。")
    if args.network:
        for url in ("https://mirrors.ctan.org/", "https://github.com/", "https://www.zotero.org/"):
            try:
                with urllib.request.urlopen(url, timeout=6):
                    report(url, True, "")
            except OSError:
                report(url, False, "未能访问，请检查代理或镜像。此项不代表安装包一定可下载")
    if root and root.is_dir():
        paths = [root / "references/thesis.bib"]
        live = root / "private/bbt.bib"
        manual = root / "private/zotero.bib"
        if live.exists() or (root / "private/bbt.json").exists() or args.full:
            paths.append(live)
        elif manual.exists():
            paths.append(manual)
        try:
            count = len(bibcheck.check(paths))
            if live in paths:
                report("自动导出有条目", bibcheck.parse(live.read_text(encoding="utf-8-sig"), live, warn=False),
                       "请在目标分类加入文献并验证导出")
                print("本地副本不能证明同步最新，可用 zotero.py --expect-key 核验。")
            report(f"文献结构检查，共 {count} 条", count, "文献库为空")
        except (OSError, ValueError) as exc:
            report("文献库", False, str(exc))
        for name in ("build/main", "build/blind/blind"):
            for ext in (".log", ".blg"):
                log = root / (name + ext)
                if log.is_file():
                    messages = diagnose(log)
                    report(str(log.relative_to(root)), not messages, f"发现 {len(messages)} 条问题")
                    for line in messages[:10]:
                        print(line)
                elif ext == ".log":
                    print("未检查", name, "尚无编译日志")
    if not importlib.util.find_spec("pypdf"):
        print("可选的 PDF 隐私检查需要 pypdf。")
    print(f"体检完成，需处理 {len(errors)} 项。")
    return int(bool(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, nargs="?")
    for option in ("full", "no-editor", "network", "undergraduate"):
        parser.add_argument("--" + option, action="store_true")
    try:
        sys.exit(doctor(parser.parse_args()))
    except (OSError, ValueError) as exc:
        sys.exit(f"检查未完成：{exc}")
