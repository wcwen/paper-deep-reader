#!/usr/bin/env python3
"""Validate the structure and evidence markers of a paper reading card."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

SECTION_PATTERNS = [
    r"^##\s+1\.\s*文献信息与阅读定位",
    r"^##\s+2\.\s*第一遍阅读",
    r"^##\s+3\.\s*第二遍阅读",
    r"^##\s+4\.\s*第三遍阅读",
    r"^##\s+5\.\s*局限与批判性阅读",
    r"^##\s+6\.\s*研究启发与后续行动",
    r"^##\s+7\.\s*证据与来源说明",
]
PAGE_RE = re.compile(r"(?:PDF\s*)?第\s*\d+\s*页|\bpp?\.\s*\d+", re.I)
BANNED = ["TODO", "待补充", "待填写", "【姓名】", "【学号】"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--type", choices=["research", "review"], required=True)
    parser.add_argument("--depth", type=int, choices=[1, 2, 3], default=3)
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"文件不存在：{args.file}")
    text = args.file.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    for pattern in SECTION_PATTERNS:
        if not re.search(pattern, text, re.M):
            errors.append(f"缺少必需部分：{pattern}")

    expected = "研究型" if args.type == "research" else "综述型"
    if expected not in text:
        errors.append(f"未标明与 --type 一致的论文类型：{expected}")

    pages = len(PAGE_RE.findall(text))
    minimum_pages = {1: 1, 2: 3, 3: 5}[args.depth]
    if pages < minimum_pages:
        errors.append(f"页码证据不足：找到 {pages} 处，深度 {args.depth} 至少需要 {minimum_pages} 处")

    if "【原文" not in text:
        errors.append("缺少【原文｜PDF第N页】证据标记")
    if "【推断】" not in text:
        errors.append("缺少【推断】标记，无法区分个人判断与论文原文")

    required_terms = {
        "research": ["核心创新", "实验", "局限"],
        "review": ["分类", "代表性", "开放问题"],
    }[args.type]
    for term in required_terms:
        if term not in text:
            errors.append(f"{expected}精读卡缺少关键内容：{term}")

    for item in BANNED:
        if item in text:
            errors.append(f"仍有未完成占位内容：{item}")

    if "【外部】" in text and not re.search(r"https?://", text):
        errors.append("使用了【外部】标记，但没有可核验的URL")
    if args.depth < 3 and "本次阅读深度未覆盖" not in text:
        warnings.append("非第三遍阅读：建议在第三遍部分注明“本次阅读深度未覆盖”")
    if "本次阅读深度未覆盖" in text and args.depth == 3:
        warnings.append("深度为3，但出现了“本次阅读深度未覆盖”，请确认是否一致")
    if "未使用外部来源" not in text and "【外部】" not in text:
        warnings.append("未说明是否使用外部来源")

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN: {message}")
    print(f"INFO: 页码证据 {pages} 处；错误 {len(errors)}；警告 {len(warnings)}")
    if errors:
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
