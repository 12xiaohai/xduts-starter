"""Read-only checks for literal LaTeX commands and Chinese writing cues."""
from pathlib import Path
import argparse
import re
import sys
import bibcheck


def review(root, language=False, blind=False):
    labels, refs, cites, seen, issues = {}, [], [], set(), []
    def report(where, reason, level="提示"):
        issues.append((level, where, reason))

    def visit(rel):
        path = (root / rel).resolve()
        if path in seen:
            return
        seen.add(path)
        if root not in path.parents or not path.is_file():
            report(rel, "文件缺失或位于工程外", "错误")
            return
        source = path.read_text(encoding="utf-8-sig")
        def loc(pos):
            return f"{rel}:{source.count(chr(10), 0, pos)+1}"
        def mask(m):
            return re.sub(r"[^\n]", " ", m[0])
        source = re.sub(r"\\begin\{(verbatim|lstlisting|minted)\}.*?\\end\{\1\}|(?<!\\)%[^\n]*",mask,source,flags=re.S)
        if rel == "config/metadata.tex" and not blind:
            source = re.sub(r"\\ifdefined\\XDUTSStarterBlind.*?\\else", mask, source, flags=re.S)
        for m in re.finditer(r"\\(input|include|label|ref|eqref|pageref|autoref|cref|Cref|cite\w*|nocite|includegraphics)\*?\s*(?:\[[^\]]*\]\s*)*\{([^{}]*)\}",source):
            cmd, value = m[1], m[2].strip()
            where = loc(m.start())
            if not value:
                report(where, f"空命令 {cmd}", "错误")
            elif "\\" in value:
                report(where, f"{cmd} 动态路径或键需手动确认")
            elif cmd in ("include","input"):
                visit(value if value.endswith(".tex") else value+".tex")
            elif cmd == "label":
                if value in labels:
                    report(where, f"重复标签 {value}，首次定义在 {labels[value]}", "错误")
                labels[value] = where
            elif cmd == "includegraphics":
                if not any((root / (folder+value+ext)).is_file() for folder in ("","figures/") for ext in ("",".pdf",".png",".jpeg",".jpg",".eps")):
                    report(where, "未在根目录或 figures 找到插图", "错误")
            else:
                bucket = cites if "cite" in cmd else refs
                bucket.extend((where,x.strip()) for x in value.split(",") if not (cmd=="nocite" and x.strip()=="*"))
        for m in re.finditer(r"\\begin\{(figure\*?|table\*?|longtable)\}(.*?)\\end\{\1\}",source,re.S):
            for field in ("caption","label"):
                if not re.search(r"\\"+field+r"\b",m[2]):
                    report(loc(m.start()), f"{m[1]} 缺少 {field}")
        for m in re.finditer(r"待填写|在此填写|TODO|占位|待补充|示例|在此概述|论文标题",source):
            report(loc(m.start()),"疑似模板残留或待补充内容")
        if language:
            for pattern, reason in [
                (r"众所周知|不言而喻|毋庸置疑","改为有来源的具体事实"),
                (r"首次|填补.{0,8}空白|最优|完全解决","核对检索范围、对照对象和适用条件"),
                (r"显著(?:提升|提高|降低|优于)|大幅提高","核对基线、变化量及统计依据"),
                (r"我们都知道|大家都知道|超级|非常非常","核对口语化表达"),
                (r"([\u4e00-\u9fff]{3,8})\1","检查连续重复的表述")]:
                for m in re.finditer(pattern,source):
                    report(loc(m.start()), reason,"表达")
    if blind:
        visit("blind.tex")
    else:
        visit("main.tex")
    # Follow the selected metadata files, not every dormant file on disk.
    for optional in ("config/shared.tex", "config/blind.tex" if blind else "config/local.tex"):
        if (root/optional).is_file():
            visit(optional)
    for key in ("abstract","abstract*","los","loa","appendix","acknowledgements","bio"):
        paths = []
        for config in ("config/metadata.tex","config/shared.tex","config/blind.tex" if blind else "config/local.tex"):
            if (root/config).resolve() in seen and (root/config).is_file():
                paths += re.findall(r"(?<![\w-])"+re.escape(key)+r"\s*=\s*\{([^{}]+\.tex)\}",(root/config).read_text(encoding="utf-8"))
        if paths:
            visit(paths[-1])
    paths = [root/"references/thesis.bib"]
    if (root/"private/bbt.bib").is_file():
        paths.append(root/"private/bbt.bib")
    elif (root/"private/combined.bib").is_file():
        paths = [root/"private/combined.bib"]
    keys, folded = set(), set()
    try:
        for path in paths:
            for key in bibcheck.parse(path.read_text(encoding="utf-8-sig"),path):
                if key.casefold() in folded:
                    report(path.name,f"引用键重复 {key}","错误")
                keys.add(key)
                folded.add(key.casefold())
    except (ValueError,OSError) as exc:
        report("文献库",str(exc),"错误")
    for where,key in refs:
        if key not in labels:
            report(where,f"未定义标签 {key}","错误")
    for where,key in cites:
        if key not in keys:
            report(where,f"未找到文献 {key}","错误")
    for key in labels.keys() - {k for _,k in refs}:
        report(labels[key],f"未发现对 {key} 的引用")
    return sorted(set(issues))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project",type=Path)
    parser.add_argument("--language",action="store_true")
    parser.add_argument("--blind",action="store_true")
    args = parser.parse_args()
    try:
        issues = review(args.project.resolve(strict=True), args.language, args.blind)
        for item in issues:
            print(*item)
        errors = sum(level=="错误" for level,_,_ in issues)
        print(f"静态预检发现 {errors} 项错误，{len(issues)-errors} 项复核提示。请结合真实编译判断。")
        sys.exit(int(errors > 0))
    except (OSError,ValueError) as exc:
        sys.exit(str(exc))
