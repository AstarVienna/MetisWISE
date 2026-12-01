#!/usr/bin/env python3
"""Rebuild the specification's Contents section from its Markdown headings."""

import argparse
from html import unescape
from pathlib import Path
import re


DEFAULT_DOCUMENT = (
    Path(__file__).resolve().parent.parent / "METIS_AIT_Archive_Specification.md"
)


def headings(lines):
    """Locate ATX headings, ignoring fenced code blocks."""
    fence = None
    for index, line in enumerate(lines):
        marker = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= len(fence) and not marker[2].strip()):
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        heading = re.match(r" {0,3}(#{1,6})[ \t]+(.*)", line)
        if heading:
            label = re.sub(r"[ \t]+#+[ \t]*$", "", heading[2]).strip()
            yield index, len(heading[1]), label


def update_contents(text):
    import markdown

    lines = text.splitlines(keepends=True)
    sections = list(headings(lines))
    matches = [index for index, level, title in sections
               if level == 2 and title == "Contents"]
    if len(matches) != 1:
        raise ValueError("Expected exactly one '## Contents' section")
    start = matches[0]
    end = next((index for index, level, _ in sections
                if index > start and level <= 2), len(lines))
    prefix = "".join(lines[:start + 1])
    suffix = "".join(lines[end:])

    # Share the renderer's parsing and anchor rules, including duplicate IDs.
    document = markdown.Markdown(extensions=["tables", "fenced_code", "toc"],
                                 tab_length=2)
    document.convert(prefix + "\n" + suffix)

    def entries(tokens):
        for token in tokens:
            level = token["level"]
            if level >= 2 and not (level == 2 and token["name"] == "Contents"):
                label = unescape(token["name"])
                label = re.sub(r"([\\\[\]`*_<>])", r"\\\1", label)
                yield f'{"  " * (level - 2)}- [{label}](#{token["id"]})'
            yield from entries(token["children"])

    newline = "\r\n" if "\r\n" in text else "\n"
    return prefix.rstrip("\r\n") + newline * 2 + newline.join(
        entries(document.toc_tokens)
    ) + newline * 2 + suffix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", nargs="?", type=Path, default=DEFAULT_DOCUMENT,
                        help="Markdown file to update (default: the METIS specification)")
    args = parser.parse_args()
    try:
        with args.document.open(encoding="utf-8", newline="") as source:
            original = source.read()
        updated = update_contents(original)
        if updated != original:
            with args.document.open("w", encoding="utf-8", newline="") as output:
                output.write(updated)
            print(f"Updated {args.document}")
        else:
            print(f"Contents already up to date: {args.document}")
    except ImportError:
        parser.exit(1, "Install the renderer dependency: python3 -m pip install -r "
                    f"{Path(__file__).with_name('requirements.txt')}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.document}: {error}\n")


if __name__ == "__main__":
    main()
