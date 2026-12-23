"""Local blind-review PDF check. Never echo private search strings."""
import argparse
from pathlib import Path
import re
import sys
import unicodedata


def normalize(value):
    return "".join(c for c in unicodedata.normalize("NFKC", value).casefold() if c.isalnum())


def terms(root):
    source = root / "config/local.tex"
    found = {}
    if source.is_file():
        text = re.sub(r"(?<!\\)%.*", "", source.read_text(encoding="utf-8-sig"))
        pattern = r"(?<![\w-])(author\*?|supervisor\*?|supv-ent\*?|supv-school|student-id|class-id)\s*=\s*(?:\{([^{}]*)\}|([^,{}\n]+))"
        for label, braced, plain in re.findall(pattern, text):
            found[label] = braced or plain
    extra = root / "private/privacy.txt"
    if extra.is_file():
        for i, value in enumerate(extra.read_text(encoding="utf-8-sig").splitlines(), 1):
            found[f"自定义项{i}"] = value
    ignored = {"待填写", "匿名", "author", "supervisor", "externalsupervisor", "anonymous"}
    return {k: normalize(v) for k, v in found.items() if len(normalize(v)) >= 2 and normalize(v) not in ignored}


def scan(pdf, tokens):
    from pypdf import PdfReader
    reader = PdfReader(pdf)
    if reader.is_encrypted or not len(reader.pages):
        raise ValueError("PDF 加密或没有页面")
    issues = []
    uncertain = []

    def check(place, text):
        normalized = normalize(text)
        for label, needle in tokens.items():
            if needle in normalized:
                issues.append(f"{place} 命中 {label}")
        if re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text):
            issues.append(f"{place} 疑似邮箱")
        if re.search(r"(学号|studentid)\d{6,}", normalized):
            issues.append(f"{place} 疑似学号")

    for name, value in (reader.metadata or {}).items():
        if name == "/Author" and str(value).strip():
            issues.append("PDF 作者属性非空")
        check("PDF 文档属性", str(value))
    xmp = reader.trailer["/Root"].get("/Metadata")
    if xmp:
        from xml.etree import ElementTree as ET
        xml = ET.fromstring(xmp.get_object().get_data())
        check("XMP 属性", " ".join(xml.itertext()))
        if any(el.tag.endswith("}creator") and "".join(el.itertext()).strip() for el in xml.iter()):
            issues.append("XMP 作者属性非空")
    for number, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        if not normalize(text):
            uncertain.append(number)
        check(f"第 {number} 页", text)
    print(f"已检查 {len(reader.pages)} 页，身份关键词 {len(tokens)} 项。")
    for item in dict.fromkeys(issues):
        print("风险", item)
    if uncertain:
        print("无可读文字，请人工核对空白或扫描页", uncertain)
    if not tokens:
        print("未配置有效身份关键词，请填写 config/local.tex 或 private/privacy.txt。")
    print("仍需目视检查照片、签名、截图、附件、研究成果及文件名。")
    return 1 if issues else 2 if uncertain or not tokens else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    try:
        pdf = args.pdf or args.project / "build/blind/blind.pdf"
        if not pdf.is_file():
            print("未找到 PDF，请先生成盲审稿。")
            return 2
        return scan(pdf, terms(args.project))
    except ImportError:
        print("缺少 pypdf，请在 Python 环境中安装 pypdf>=5。")
        return 2
    except Exception as exc:
        print(f"检查未完成（{type(exc).__name__}），请核对 PDF 和本地配置。")
        return 2


if __name__ == "__main__":
    sys.exit(main())
