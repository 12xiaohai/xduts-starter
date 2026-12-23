"""Independent Xidian reports in an existing XDUTS Starter project (Python 3.9+)."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thesis

ASSETS = thesis.BUILTIN.parent / "stages"
CODES = {"academic-master": "ma", "professional-master": "mp",
         "academic-doctor": "da", "professional-doctor": "dp"}
SOURCES = {
    "proposal": ("note286", "xdupgtp", "95724e420480003bf4ea4dc0faca88488590b655",
                 "d2e4610a204de459470a763a704462de867691232bc58a8c2335e61bfbef86d0"),
    "midterm": ("dlct-wzx", "xdupgtm", "ce034fb1e2967d31f052f65f7d821ea8387997ce",
                "d24096e63a6cf9a73b0639f20403003250023e5baff729c577cb61a6d53de54e"),
}
PARTS = {
    "background": "研究背景及选题意义", "review": "文献综述及出处",
    "goals": "原定研究目标与内容", "methods": "研究方法与技术路线",
    "plan": "开题时的计划和时间节点", "foundation": "已具备的条件和前期积累",
    "completed": "实际完成的工作和可核实的证据", "changes": "与原计划的差异及原因",
    "next": "后续安排和关键问题", "outputs": "已取得和拟取得的成果（分开说明）",
}
BASE = "private/stages"


def safe(root, name):
    path = root
    for part in Path(name).parts:
        path = path / part
        if path.is_symlink() or (path.exists() and thesis.linked(path)):
            raise ValueError(f"拒绝链接路径 {path}")
    return path


def read(path):
    return path.read_text(encoding="utf-8-sig")


def add(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(value.rstrip() + "\n")


def degree(root):
    main = read(safe(root, "main.tex"))
    if not safe(root, "references/thesis.bib").is_file():
        raise ValueError("缺少 references/thesis.bib")
    if r"\documentclass{xduugthesis}" in main:
        return "undergraduate"
    if r"\documentclass{xdupgthesis}" in main:
        cfg = read(safe(root, "config/degree.tex")).strip()
        for name in CODES:
            if cfg == r"\input{config/degrees/" + name + "}":
                return name
    raise ValueError("无法确认学位，请检查 XDUTS Starter 工程。")


def check(root, name):
    if read(safe(root, BASE + "/degree.txt")).strip() != name:
        raise ValueError("阶段资料与论文学位不一致，请在独立新工程中迁移。")


def init(root):
    name = degree(root)
    base = safe(root, BASE)
    # Refuse to mix pre-existing work and newly generated files.
    base.mkdir(parents=True, exist_ok=False)
    add(base / "degree.txt", name)
    for key, label in PARTS.items():
        add(base / "materials" / (key + ".tex"), "待填写" + label + "。")
    kind = "graduate" if name in CODES else name
    for stage in SOURCES:
        add(base / stage / "body.tex", read(ASSETS / f"{kind}-{stage}.tex"))
        add(base / stage / "local.tex", r"""% 只影响本阶段。长题目可以在此分成两行。
\renewcommand{\submitDate}{待填写}
% \renewcommand{\thesisTitleOne}{题目第一行}
% \renewcommand{\thesisTitleTwo}{题目第二行}""")
    fields = ["subjectSource", "entadvisorName", "practiceInst", "practicePost",
              "practiceMode", "practiceTime", "thesisType"]
    add(base / "details.tex", "\n".join(r"\newcommand{" + chr(92) + k + "}{待填写}" for k in fields))
    print(name, base)


def fetch(root, stage, download):
    owner, cls, rev, digest = SOURCES[stage]
    path = safe(root, f"{BASE}/classes/{cls}.cls")
    url = f"https://raw.githubusercontent.com/{owner}/{cls}/{rev}/{cls}.cls"
    if path.exists():
        data = path.read_bytes()
    elif download:
        with urllib.request.urlopen(url, timeout=45) as response:
            data = response.read(1024 * 1024)
    else:
        raise ValueError(f"首次使用请加 --fetch 或将 {url} 保存为 {path}")
    data = data.replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"模板校验失败，未覆盖文件。请核对 {url}")
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)
    return cls, data.decode("utf-8")


def metadata(root):
    # Read only braced fields from the starter's two configuration files.
    values = {}
    for file in ["shared", "local"]:
        path = safe(root, "config/" + file + ".tex")
        if path.exists():
            data = re.sub(r"(?<!\\)%[^\n]*", "", read(path))
            for m in re.finditer(r"(?:^|[,{])\s*((?!info\b)[a-z-]+)\s*=\s*\{", data):
                i = m.end()
                level = 1
                while i < len(data) and level:
                    if data[i] == "\\":
                        i += 2
                        continue
                    level += (data[i] == "{") - (data[i] == "}")
                    i += 1
                if level:
                    raise ValueError(f"{path} 字段括号不完整")
                values[m[1]] = data[m.end():i-1]
    return values


def bibliography(root):
    folder = safe(root, "private")
    manual = "references/thesis"
    if any(safe(folder, n).exists() for n in ("bbt.bib", "bbt.json", "zotero.bib", "combined.bib")):
        thesis.sync(root)
        if (folder / "bbt.bib").exists():
            return manual + ",private/bbt"
        return "private/combined"
    thesis.bibcheck.check([root / (manual + ".bib")])
    return manual


def preview_class(cls, source):
    fonts = {"SimSun": "FandolSong-Regular.otf", "KaiTi": "FandolKai-Regular.otf",
             "SimHei": "FandolHei-Regular.otf", "STZhongsong": "FandolSong-Bold.otf",
             "Times New Roman": "texgyretermes-regular.otf"}
    for family, font in fonts.items():
        source = source.replace("{" + family + "}", "{" + font + "}")
    return "% Local preview derived from " + cls + " with alternate fonts\n" + source.replace(
        r"\ProvidesClass{" + cls, r"\ProvidesClass{preview" + cls, 1)


def render(root, name, stage, cls, bib):
    values = metadata(root)
    pg = name in CODES
    lines = [r"\AddToHook{package/gbt7714/after}{\let\parencite\undefined}"]
    if pg:
        lines.append(r"\documentclass[" + CODES[name] + "]{" + cls + "}")
    elif stage == "proposal":
        lines.append(r"\documentclass{xduugtp}")
        # Some xeCJK releases carry a paragraph ID out of a group even
        # when the corresponding slot disappeared in a proposal table.
        lines.append(r"""
\ExplSyntaxOn
\cs_if_exist:NT \__xeCJK_boundary_par_carry:
  {
    \cs_new_eq:NN \starter_saved_carry: \__xeCJK_boundary_par_carry:
    \cs_set_protected:Npn \__xeCJK_boundary_par_carry:
      {
        \tl_if_exist:cT
          { g__xeCJK_boundary_par_level_ \int_eval:n { \tex_currentgrouplevel:D + 1 } _tl }
          { \starter_saved_carry: }
      }
  }
\ExplSyntaxOff""")
        fields = ["author", "student-id", "major", "department", "supervisor"]
        info = ",".join(k + "={" + values.get(k, "待填写") + "}" for k in fields)
        lines.append(r"\xdusetup{style={cjk-font=fandol,latin-font=gyre,bib-backend=bibtex},"
                     "info={" + info + ",bib-resource={" + bib + "}}}")
    else:
        lines.append(r"\documentclass[fontset=fandol]{ctexart}")
    if stage == "midterm":
        lines += [r"\usepackage[numbers]{natbib}",
                  r"\newcommand{\stageReferences}{\bibliographystyle{gbt7714-numerical}"
                  r"\bibliography{" + bib + "}}"]
    elif pg:
        # The upstream proposal calls \bibliography{xdupgtp} inside xtyj.
        lines += [r"\let\originalStageBib\bibliography",
                  r"\renewcommand{\bibliography}[1]{\originalStageBib{" + bib + "}}"]
    if stage == "proposal":
        # Empty starter drafts have no citation keys. Avoid sending an empty
        # job to BibTeX. Both report classes use natbib with the BibTeX backend.
        lines.append(r"""
\makeatletter
\AtBeginDocument{%
  \@ifundefined{NAT@sort@cites}{}{%
    \let\stageSortCites\NAT@sort@cites
    \def\NAT@sort@cites{\global\let\stageCited\@empty\stageSortCites}%
    \let\stageNoCite\nocite
    \def\nocite{\global\let\stageCited\@empty\stageNoCite}%
    \let\stagePrintBib\bibliography
    \renewcommand{\bibliography}[1]{\ifdefined\stageCited\stagePrintBib{#1}\fi}%
  }%
}
\makeatother""")
    mapping = {"studentNo": "student-id", "thesisTitleOne": "title", "authorName": "author",
               "major": "major", "submajor": "sub-major", "school": "department",
               "advisorName": "supervisor"}
    if name.startswith("professional") and values.get("domain") not in (None, "", "待填写"):
        values["sub-major"] = values["domain"]
    for command, key in mapping.items():
        lines.append(r"\newcommand{\%s}{%s}" % (command, values.get(key, "待填写")))
    lines += [r"\newcommand{\thesisTitleTwo}{}", r"\newcommand{\submitDate}{}",
              r"\usepackage{graphicx}", r"\graphicspath{{figures/}}",
              r"\InputIfFileExists{config/plots.tex}{}{}",
              r"\newcommand{\material}[1]{\input{private/stages/materials/#1.tex}}",
              r"\input{private/stages/details.tex}",
              r"\input{private/stages/" + stage + "/local.tex}",
              r"\begin{document}", r"\input{private/stages/" + stage + "/body.tex}",
              r"\end{document}"]
    return "\n".join(lines)


def build(root, name, stage, download, preview):
    cls = ""
    out = "build/" + stage + ("-preview" if preview else "")
    folder = safe(root, out)
    folder.mkdir(parents=True, exist_ok=True)
    if name in CODES:
        cls, source = fetch(root, stage, download)
        if preview:
            source = preview_class(cls, source)
            cls = "preview" + cls
            print("替代字体预览，不作为正式提交版。")
        safe(folder, cls + ".cls").write_text(source, encoding="utf-8")
    elif preview:
        raise ValueError("本科无需 --preview")
    elif stage == "midterm":
        print("本科中期仅为整理稿，请按学院要求填写检查表。")
    content = render(root, name, stage, cls, bibliography(root))
    safe(folder, stage + ".tex").write_text(content, encoding="utf-8")
    env = os.environ.copy()
    env["TEXINPUTS"] = out + os.pathsep + env.get("TEXINPUTS", "")
    subprocess.run(["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error",
                    "-file-line-error", "-outdir=" + out, f"{out}/{stage}.tex"],
                   cwd=root, env=env, check=True)
    pdf = folder / (stage + ".pdf")
    with pdf.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError(f"PDF 无效 {pdf}")
    print(pdf)


def export(root, part):
    # A frozen copy for revision. Never change main.tex or the blind entry.
    text = read(safe(root, f"{BASE}/materials/{part}.tex"))
    dest = safe(root, f"chapters/reused/{part}.tex")
    add(dest, text)
    print(dest, "请核对时态、依据和身份信息，再决定是否引用。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["init", "fetch", "build", "export"])
    parser.add_argument("project", type=Path)
    parser.add_argument("item", nargs="?")
    parser.add_argument("--fetch", action="store_true", help="下载所需的研究生文档类")
    parser.add_argument("--preview", action="store_true", help="研究生替代字体预览")
    args = parser.parse_args()
    root = args.project.resolve(strict=True)
    if args.action != "build" and (args.fetch or args.preview):
        parser.error("--fetch/--preview 仅适用于 build")
    if args.action == "init" and not args.item:
        return init(root)
    name = degree(root)
    check(root, name)
    if args.action == "export" and args.item in PARTS:
        return export(root, args.item)
    if args.action == "build" and args.item in SOURCES:
        return build(root, name, args.item, args.fetch, args.preview)
    if args.action == "fetch" and name in CODES and args.item in SOURCES:
        return print(fetch(root, args.item, True)[0])
    parser.error("init 不带项目外参数，研究生 fetch 和各学位 build 选 proposal/midterm，export 选 " +
                 ", ".join(PARTS))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
