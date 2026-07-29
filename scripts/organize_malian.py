#!/usr/bin/env python3
"""Split assets source MD into docs/malian-annotation-rules/ for retrieval."""

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/马良平台智能拆录任务标注规则说明（05.26）.md"
OUT = ROOT / "docs/malian-annotation-rules"


def clean(s: str) -> str:
    # Remove Feishu-export backslash escapes before punctuation
    s = re.sub(r"\\([.\\()\[\]+\-*!#_`])", r"\1", s)
    s = re.sub(
        r"!\[([^\]]*)\]\(图片和附件/(image\d+\.png)\)",
        r"![\1](assets/\2)",
        s,
    )
    s = re.sub(
        r"\[([^\]]*)\]\(图片和附件/([^)]+\.mp4)\)",
        r"> （视频已跳过：`\2`，见 README）",
        s,
    )
    s = re.sub(
        r"\[([^\]]*)\]\(图片和附件/([^)]+\.pdf)\)",
        r"[\1](../../assets/图片和附件/\2)",
        s,
    )
    return s


KEYWORDS = {
    "01-operations.md": "挂起、操作流程、拆题、单题标注、跨栏、跨页、父子级、置灰、橘色框、快捷键、Table、提交、无答案",
    "02-frame-rules.md": "题框、回填框、题干、二维码、例题、独立答案、特殊符号、虚线类型、口算题、证明题、圈选题、连线题、计算题、略略略",
    "03-question-types-math.md": "数学、选择题、填空题、判断题、连线题、口算题、计算题、解答题、作图题、圈选题、证明题、排序题、图表题、听算题",
    "03-question-types-chinese.md": "语文、选择题、填空题、判断题、连线题、圈选题、材料、排序题、默写、文言文、作文、改写句子、完成句子、简答题、改错、翻译、阅读理解、听力、预习",
    "03-question-types-english.md": "英语、选择题、填空题、判断题、连线题、圈选题、排序题、完成句子、改错、翻译、完形填空、阅读理解、补全对话、连词成句、首字母填空、选词填空、句型转换、简答题、写作、听力、信息匹配",
    "03-question-types-other.md": "理综、文综、物理、化学、生物、政治、历史、地理",
    "04-answer-closure.md": "封闭性、封闭、语义一致、有限答案、有条件开放、完全开放、数学、语文、英语、理化生",
}


def wrap_file(title: str, keywords: str, body: str) -> str:
    body = body.lstrip("\n")
    blines = body.splitlines(keepends=True)
    if blines and re.match(r"^#\s+", blines[0]) and "马良" in blines[0]:
        blines = blines[1:]
        while blines and blines[0].strip() == "":
            blines = blines[1:]
    content = "".join(blines)
    content = re.sub(r"\\([.()\[\]+\-])", r"\1", content)
    header = (
        f"# {title}\n\n"
        f"> 关键词：{keywords}\n\n"
        f"> 来源：`assets/马良平台智能拆录任务标注规则说明（05.26）.md`\n\n"
    )
    return header + content


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    for p in OUT.glob("*.md"):
        p.unlink()
        print(f"removed draft: {p.name}")

    assets_link = OUT / "assets"
    if assets_link.is_symlink():
        assets_link.unlink()
    elif assets_link.exists():
        shutil.rmtree(assets_link)
    assets_link.symlink_to("../../assets/图片和附件")
    print(f"symlink: {assets_link} -> {assets_link.readlink()}")

    text = clean(SRC.read_text(encoding="utf-8"))
    lines = text.splitlines(keepends=True)

    sections = []
    for i, line in enumerate(lines):
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            sections.append((i, m.group(1).strip()))

    print("L2 sections:")
    for i, t in sections:
        print(f"  line {i + 1}: {t}")

    n = len(lines)
    first_h2 = sections[0][0] if sections else n
    preamble = "".join(lines[:first_h2])

    chunk_map = {}
    for idx, (start, title) in enumerate(sections):
        end = sections[idx + 1][0] if idx + 1 < len(sections) else n
        body = "".join(lines[start:end])
        if "（一）" in title:
            chunk_map["01"] = preamble + body
        elif "（二）" in title:
            chunk_map["02"] = body
        elif "（三）" in title:
            chunk_map["03"] = body
        elif "（四）" in title:
            chunk_map["04"] = body

    ch3_lines = chunk_map["03"].splitlines(keepends=True)
    subj_starts = []
    for i, line in enumerate(ch3_lines):
        m = re.match(r"^###\s+([1-5]、.+)$", line)
        if m:
            subj_starts.append((i, m.group(1)))

    print("Ch3 subjects:")
    for _, t in subj_starts:
        print(f"  {t}")

    parts3 = {}
    other_parts = []
    for idx, (start, title) in enumerate(subj_starts):
        end = (
            subj_starts[idx + 1][0]
            if idx + 1 < len(subj_starts)
            else len(ch3_lines)
        )
        block = "".join(ch3_lines[start:end])
        wrapped = "## （三）题目类型标注原则-分学科\n\n" + block
        if title.startswith("1、"):
            parts3["math"] = wrapped
        elif title.startswith("2、"):
            parts3["chinese"] = wrapped
        elif title.startswith("3、"):
            parts3["english"] = wrapped
        elif title.startswith("4、") or title.startswith("5、"):
            other_parts.append(block)
    if other_parts:
        parts3["other"] = "## （三）题目类型标注原则-分学科\n\n" + "".join(
            other_parts
        )

    headers = {
        "01-operations.md": (
            "（一）操作流程",
            KEYWORDS["01-operations.md"],
            chunk_map["01"],
        ),
        "02-frame-rules.md": (
            "（二）题框、回填框标注规则",
            KEYWORDS["02-frame-rules.md"],
            chunk_map["02"],
        ),
        "03-question-types-math.md": (
            "数学学科题型标注",
            KEYWORDS["03-question-types-math.md"],
            parts3["math"],
        ),
        "03-question-types-chinese.md": (
            "语文学科题型标注",
            KEYWORDS["03-question-types-chinese.md"],
            parts3["chinese"],
        ),
        "03-question-types-english.md": (
            "英语学科题型标注",
            KEYWORDS["03-question-types-english.md"],
            parts3["english"],
        ),
        "03-question-types-other.md": (
            "理综/文综题型参照",
            KEYWORDS["03-question-types-other.md"],
            parts3["other"],
        ),
        "04-answer-closure.md": (
            "（四）回填答案封闭性规则",
            KEYWORDS["04-answer-closure.md"],
            chunk_map["04"],
        ),
    }

    img_pat = re.compile(r"assets/image\d+")
    for fname, (title, kw, body) in headers.items():
        path = OUT / fname
        content = wrap_file(title, kw, body)
        path.write_text(content, encoding="utf-8")
        imgs = len(img_pat.findall(content))
        print(f"wrote {fname}: {len(content.splitlines())} lines, {imgs} imgs")

    broken = []
    for md in OUT.glob("*.md"):
        for m in re.finditer(
            r"assets/(image\d+\.png)", md.read_text(encoding="utf-8")
        ):
            p = OUT / "assets" / m.group(1)
            if not p.exists():
                broken.append((md.name, m.group(1)))
    print(f"broken image links: {len(broken)}")
    if broken:
        print(broken[:10])


if __name__ == "__main__":
    main()
