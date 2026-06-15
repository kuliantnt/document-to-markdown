#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from markitdown import MarkItDown
except ImportError:  # pragma: no cover - exercised only when dependency is absent.
    MarkItDown = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="使用 MarkItDown 将文档转换为 Markdown。"
    )
    parser.add_argument("input", type=Path, help="输入文件路径")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="输出 Markdown 路径，默认与输入文件同名",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="允许覆盖已经存在的输出文件",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if MarkItDown is None:
        print(
            "错误：未安装 Python 依赖 markitdown。请先安装：pip install \"markitdown[all]\"",
            file=sys.stderr,
        )
        return 1

    input_path: Path = args.input.expanduser().resolve()
    output_path: Path = (
        args.output.expanduser().resolve()
        if args.output
        else input_path.with_suffix(".md")
    )

    if not input_path.is_file():
        print(f"错误：输入文件不存在：{input_path}", file=sys.stderr)
        return 1

    if output_path.exists() and not args.force:
        print(
            f"错误：输出文件已存在：{output_path}\n"
            "如需覆盖，请添加 --force。",
            file=sys.stderr,
        )
        return 1

    try:
        converter = MarkItDown()
        result = converter.convert(str(input_path))
        markdown = result.text_content
    except Exception as exc:
        print(f"转换失败：{exc}", file=sys.stderr)
        return 1

    if not markdown or not markdown.strip():
        print("转换失败：未提取到有效内容。", file=sys.stderr)
        return 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")

    print(f"输入：{input_path}")
    print(f"输出：{output_path}")
    print("警告：无脚本级警告；复杂排版、扫描页面、图片文字和嵌入对象仍需人工复核。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
