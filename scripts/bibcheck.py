"""Structural checks for everyday BibTeX/Better BibTeX exports."""
import re
import sys


def parse(data, path, warn=True):
    pos = 0
    keys = []

    def fail(reason):
        line = data.count("\n", 0, pos) + 1
        raise ValueError(f"{path.name}:{line} {reason}")

    def take(pattern):
        nonlocal pos
        match = re.compile(pattern).match(data, pos)
        if match:
            pos = match.end()
            return match[0]
        return ""

    def space():
        take(r"(?:\s|%[^\n]*)*")

    def group():
        nonlocal pos
        start = data[pos]
        pos += 1
        depth = 0
        while pos < len(data):
            c = data[pos]
            pos += 1
            if c == "\\":
                pos += 1
            elif depth == 0 and c == {"{": "}", "(": ")", '"': '"'}[start]:
                return
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth < 0:
                    fail("多余的右括号")
        fail("括号或引号未闭合")

    while pos < len(data):
        space()
        if pos == len(data):
            break
        kind = take(r"@[A-Za-z]+").lower()
        if not kind:
            if take(r"[^@\n]+"):
                continue
            fail("条目类型无效")
        space()
        if data[pos:pos+1] not in ("{", "("):
            fail("条目缺少左括号")
        if kind in ("@comment", "@string", "@preamble"):
            group()
            continue
        end = "}" if data[pos] == "{" else ")"
        pos += 1
        space()
        key = take(r'[^\s,{}()="@]+')
        space()
        if not key or not take(","):
            fail("缺少引用键或逗号")
        keys.append(key)
        fields = set()
        space()
        while data[pos:pos+1] != end:
            field = take(r"[\w.:-]+").lower()
            if not field or field in fields:
                fail("字段缺失、重复或条目未闭合")
            fields.add(field)
            space()
            if not take("="):
                fail("字段缺少等号")
            while True:
                space()
                if data[pos:pos+1] in ('"', "{"):
                    group()
                elif not take(r'[^,\s{}()="#@]+'):
                    fail("字段缺少值")
                space()
                if not take("#"):
                    break
            if not take(",") and data[pos:pos+1] != end:
                fail("字段之间缺少逗号或条目未闭合")
            space()
        pos += 1
        if not fields:
            fail("条目没有字段")
        missing = {"title", "year"} - fields
        if not fields.intersection({"author", "editor"}):
            missing.add("author/editor")
        if missing and warn:
            print(f"提醒 {path.name} [{key}] 请核对 " + ", ".join(sorted(missing)), file=sys.stderr)
    return keys


def check(paths):
    seen = set()
    for path in paths:
        for key in parse(path.read_text(encoding="utf-8-sig"), path):
            if key.casefold() in seen:
                raise ValueError(f"Duplicate citation key: {key}（引用键重复）")
            seen.add(key.casefold())
    return seen
