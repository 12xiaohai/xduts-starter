"""Optional writing tools for XDUTS Starter, Python 3.9+."""
import argparse
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from thesis import BUILTIN, linked

PLANS = {
    "experiment": ["理论基础与研究假设", "实验装置与测量方法", "实验方案与误差控制", "结果分析与讨论"],
    "algorithm": ["问题定义与相关方法", "算法设计与复杂度分析", "数据与评价指标", "对比实验与消融分析"],
    "engineering": ["需求分析与技术指标", "总体方案设计", "关键模块实现", "系统测试与应用评价"],
    "simulation": ["物理模型与假设", "边界条件与求解方法", "收敛性与模型验证", "参数分析与讨论"],
    "theory": ["定义与基本假设", "理论模型与推导", "性质分析与验证", "适用范围与局限"],
}
DEGREE = {
    "undergraduate": "说明个人完成的设计、实现和验证。",
    "academic-master": "说明研究问题、方法依据和对照证据。",
    "professional-master": "说明实际工程约束、验收指标和验证环境。",
    "academic-doctor": "逐项列出拟验证的创新点、已有工作和证据缺口。",
    "professional-doctor": "对照复杂工程问题说明技术贡献和应用证据。",
}


def safe(root, rel):
    path = root
    for part in Path(rel).parts:
        if part == ".." or Path(part).anchor or ":" in part:
            raise ValueError("仅允许工程内的相对路径")
        path = path / part
        if path.is_symlink() or (path.exists() and linked(path)):
            raise ValueError("不写入链接路径")
    return path


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        f.write(text)


def tex(text):
    escapes = {"\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(escapes.get(c, "\\" + c if c in "&%$#_{}" else c) for c in text.strip())


def record(root, done, todo):
    path = safe(root, ".thesis/progress.md")
    if not done.strip() or not todo.strip():
        raise ValueError("请同时填写已完成工作与下一步")
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(f"\n## {datetime.now().astimezone().isoformat(timespec='seconds')}\n\n"
                f"- 已完成　{done.strip()}\n- 下一步　{todo.strip()}\n")
    print(path)


def outline(root, topic, kind, chapters):
    if not topic.strip():
        raise ValueError("请提供研究方向")
    degree = "undergraduate"
    if "xduugthesis" not in (root / "main.tex").read_text(encoding="utf-8"):
        line = (root / "config/degree.tex").read_text(encoding="utf-8")
        degree = next((d for d in DEGREE if d in line), "")
    if not degree:
        raise ValueError("无法确认学位，请检查 config/degree.tex")
    titles = chapters or ["绪论", topic.strip() + "的" + PLANS[kind][0], *PLANS[kind][1:], "总结与展望"]
    if len(titles) < 2 or any(not t.strip() or "\n" in t for t in titles):
        raise ValueError("请提供至少两个非空单行章标题")
    dest = safe(root, "chapters/plan")
    if dest.exists():
        raise ValueError("已有 chapters/plan，请保留已有章节并单独编辑")
    plan = safe(root, ".thesis/outline.md")
    if plan.exists():
        raise ValueError("已有大纲，未覆盖")
    dest.mkdir()
    lines = []
    for i, title in enumerate(titles, 1):
        path = f"chapters/plan/ch{i:02d}"
        lines.append(r"\input{" + path + "}")
        body = ("% !TeX root = ../../main.tex\n" + r"\chapter{" + tex(title) + "}\n"
                + f"% 研究方向　{tex(topic)}\n% {DEGREE[degree]}\n% TODO 补充本章依据和待验证内容。\n")
        put(root / (path + ".tex"), body)
    put(dest / "index.tex", "\n".join(lines) + "\n")
    put(plan, f"# {topic.strip()}\n\n{degree} · {kind}\n\n{DEGREE[degree]}\n\n" +
        "\n".join(f"{i}. {title}" for i, title in enumerate(titles, 1)) + "\n")
    print(plan, "\n大纲和独立章节已生成，未替换正文。确认后使用 activate。")


def activate(root):
    main = safe(root, "main.tex")
    if not safe(root, "chapters/plan/index.tex").is_file():
        raise ValueError("先生成大纲")
    standard = BUILTIN
    if "xduugthesis" in main.read_text(encoding="utf-8"):
        standard = BUILTIN.parent / "undergraduate"
    content = main.read_text(encoding="utf-8")
    if content != (standard / "main.tex").read_text(encoding="utf-8"):
        raise ValueError("主文件已修改，请手动合并大纲")
    for path in (BUILTIN / "chapters").glob("*.tex"):
        if (root / "chapters" / path.name).read_text(encoding="utf-8") != path.read_text(encoding="utf-8"):
            raise ValueError("已有正文修改，请手动合并大纲")
    new = re.sub(r"(?:\\include\{chapters/[^}]+\}\s*)+", lambda _: "\\input{chapters/plan/index}\n", content)
    if new == content:
        raise ValueError("未识别示例章节")
    put(safe(root, ".thesis/main.before-plan.tex"), content)
    with tempfile.NamedTemporaryFile(dir=root, mode="w", delete=False, encoding="utf-8") as f:
        f.write(new)
    Path(f.name).replace(main)
    print("已启用大纲。原入口保存在 .thesis/main.before-plan.tex")


def git(root, *args):
    if any(os.getenv(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")):
        raise ValueError("请先取消 Git 目录覆盖")
    return subprocess.run(["git", "--no-pager", "--literal-pathspecs", *args], cwd=root,
                          check=True, stdout=subprocess.PIPE).stdout


def history(root, args):
    if not (root / ".git").exists():
        raise ValueError("需要论文工程自己的 Git 仓库")
    if args.action == "history":
        print(git(root, "log", "-20", "--oneline").decode("utf-8", "replace"))
        return
    def commit(rev):
        return git(root, "rev-parse", "--verify", "--end-of-options", rev + "^{commit}").decode().strip()
    rev = commit(args.rev)
    if args.action == "diff":
        print(git(root, "diff", "--no-ext-diff", "--no-textconv", rev,
                  *([commit(args.to)] if args.to else []), "--").decode("utf-8","replace"))
        return
    rel = args.file
    if not re.fullmatch(r"(?:chapters|frontmatter|backmatter)/[\w./-]+\.tex", rel):
        raise ValueError("仅导出章节目录内的 .tex 文件")
    safe(root, rel)
    data = git(root, "show", rev + ":" + rel)
    out = safe(root, ".thesis/recovered/" + rev[:12] + "/" + rel)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("xb") as f:
        f.write(data)
    print(out)


def plot(root, args):
    if not re.fullmatch("[a-z][a-z0-9-]{0,48}", args.name):
        raise ValueError("图名请用小写字母开头，限小写字母、数字、连字符")
    target = safe(root, f"figures/{args.name}.tex")
    if args.kind == "flow":
        if not args.step or not 2 <= len(args.step) <= 8:
            raise ValueError("流程图需要 2 到 8 个 --step")
        lines = [r"\begin{tikzpicture}[every node/.style={draw,rounded corners,fill=blue!5,text width=.6\linewidth,align=center,inner sep=5pt}]"]
        for i, label in enumerate(args.step):
            lines.append(r"\node (n%d) at (0,%s) {%s};" % (i, -1.6*i, tex(label)))
            if i:
                lines.append(r"\draw[->,thick] (n%d) -- (n%d);" % (i-1, i))
        lines.append(r"\end{tikzpicture}")
    else:
        if not args.csv or not args.x or not args.y:
            raise ValueError("数据图需要 --csv、--x、--y（列名）")
        points = []
        with args.csv.open(encoding="utf-8-sig", newline="") as f:
            rows = csv.DictReader(f)
            if not rows.fieldnames or any(rows.fieldnames.count(k) != 1 for k in (args.x,args.y)):
                raise ValueError("列名缺失或重复")
            for row in rows:
                try:
                    pair = [Decimal(row[k]) for k in (args.x,args.y)]
                    if not all(v.is_finite() for v in pair):
                        raise InvalidOperation
                except (InvalidOperation, TypeError):
                    raise ValueError(f"CSV 第 {rows.line_num} 行缺值或含非有限数值")
                points.append(f"({pair[0]},{pair[1]})")
        if not points:
            raise ValueError("没有数据行")
        style = {"line":"mark=*, thick", "scatter":"only marks, mark=*", "bar":"ybar, fill=blue!35"}[args.kind]
        lines = [r"\begin{tikzpicture}",r"\begin{axis}[width=.85\linewidth,grid=major,xlabel={%s},ylabel={%s}]" % (tex(args.x),tex(args.y)),
                 r"\addplot[blue!65!black,"+style+"] coordinates {", *points, "};",
                 r"\end{axis}", r"\end{tikzpicture}"]
    if target.exists():
        raise ValueError("图源已存在，请选择新图名")
    settings = safe(root, "config/plots.tex")
    if "config/plots.tex" in (root/"main.tex").read_text(encoding="utf-8"):
        if not settings.exists():
            put(settings, "\\usepackage{tikz,pgfplots}\n\\pgfplotsset{compat=1.18}\n")
    else:
        print(r"旧版工程请在导言区加载 \usepackage{tikz,pgfplots} 和 \pgfplotsset{compat=1.18}")
    put(target, "\n".join([r"\begin{figure}[htbp]",r"\centering",*lines,
        r"\caption{"+tex(args.caption)+"}",r"\label{fig:"+args.name+"}",r"\end{figure}"])+"\n")
    print(target, r"\input{figures/"+args.name+"}", r"\ref{fig:"+args.name+"}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("note","resume","outline","activate","history","diff","recover","plot"):
        p = sub.add_parser(action)
        p.add_argument("project", type=Path)
        if action == "note":
            p.add_argument("--done", required=True)
            p.add_argument("--next", required=True)
        elif action == "outline":
            p.add_argument("--topic", required=True)
            p.add_argument("--kind", choices=PLANS, required=True)
            p.add_argument("--chapter", action="append")
        elif action in ("diff","recover"):
            p.add_argument("rev")
            if action == "diff":
                p.add_argument("--to")
            else:
                p.add_argument("file")
        elif action == "plot":
            p.add_argument("kind", choices=("flow","line","bar","scatter"))
            p.add_argument("name")
            p.add_argument("--caption",required=True)
            p.add_argument("--csv",type=Path)
            p.add_argument("--x")
            p.add_argument("--y")
            p.add_argument("--step",action="append")
    args = parser.parse_args()
    root = args.project.resolve(strict=True)
    if not (root / "main.tex").is_file() or not (root / "config/metadata.tex").is_file():
        parser.error("请指定独立的 XDUTS Starter 论文目录")
    if root in (BUILTIN.resolve(), (BUILTIN.parent / "undergraduate").resolve()):
        parser.error("请在独立论文工程使用，勿修改原始模板")
    if args.action == "note":
        record(root, args.done, args.next)
    elif args.action == "resume":
        for name in ("outline.md","progress.md"):
            path = safe(root, ".thesis/" + name)
            print(path.read_text(encoding="utf-8") if path.exists() else f"暂无 {name}")
    elif args.action == "outline":
        outline(root,args.topic,args.kind,args.chapter)
    elif args.action == "activate":
        activate(root)
    elif args.action == "plot":
        plot(root,args)
    else:
        history(root,args)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError, csv.Error) as exc:
        sys.exit(str(exc))
