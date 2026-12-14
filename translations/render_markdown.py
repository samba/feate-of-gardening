#!/usr/bin/env python3
"""Render completed translation Markdown files as line-preserving PDF and EPUB."""

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


EXPECTED_ROWS = 196
STATUS = "- Translation status: **machine-assisted**"


def split_row(line):
    body = line.strip()[1:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]


def read_translation(path):
    lines = path.read_text().splitlines()
    if STATUS not in lines:
        return None
    header_index = next(
        (index for index, line in enumerate(lines) if line.startswith("| Line |")),
        None,
    )
    if header_index is None or header_index + 1 >= len(lines):
        raise ValueError(f"missing Markdown table in {path}")
    headers = split_row(lines[header_index])
    positions = {header: index for index, header in enumerate(headers)}
    required = {"Line", "Original digitized text", "Machine-assisted rendering"}
    if not required.issubset(positions):
        raise ValueError(f"missing required table columns in {path}")
    rows = []
    for line in lines[header_index + 2 :]:
        if not line.startswith("| "):
            continue
        cells = split_row(line)
        if len(cells) != len(headers):
            raise ValueError(f"malformed table row in {path}: {line}")
        rows.append(
            (
                cells[positions["Line"]],
                cells[positions["Original digitized text"]],
                cells[positions["Machine-assisted rendering"]],
            )
        )
    if len(rows) != EXPECTED_ROWS:
        raise ValueError(f"{path} has {len(rows)} rows; expected {EXPECTED_ROWS}")
    if any("[translation unavailable]" in row[2] for row in rows):
        raise ValueError(f"incomplete translation in {path}")
    title = next((line[2:] for line in lines if line.startswith("# ")), path.stem)
    return title, rows


def write_source(path, title, rows):
    with path.open("w") as handle:
        handle.write(f"# {title}\n\n")
        handle.write("This publication contains the original digitized text and its machine-assisted derivative.\n\n")
        handle.write("| Line | Original | Translation |\n|---:|---|---|\n")
        for line, original, translation in rows:
            handle.write(f"| {line} | {original} | {translation} |\n")


def run(command):
    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path("translations/markdown"))
    parser.add_argument("--output-dir", type=Path, default=Path("translations/build"))
    args = parser.parse_args()
    if shutil.which("pandoc") is None or shutil.which("weasyprint") is None:
        raise SystemExit("pandoc and weasyprint are required")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    rendered = 0
    with tempfile.TemporaryDirectory(prefix="translation-render-") as temporary:
        temporary_dir = Path(temporary)
        for source in sorted(args.input_dir.glob("*.md")):
            parsed = read_translation(source)
            if parsed is None:
                continue
            title, rows = parsed
            normalized = temporary_dir / source.name
            write_source(normalized, title, rows)
            stem = source.stem
            epub = args.output_dir / f"{stem}.epub"
            html = temporary_dir / f"{stem}.html"
            pdf = args.output_dir / f"{stem}.pdf"
            run(["pandoc", str(normalized), "--from=gfm", "--to=epub", "--output", str(epub)])
            run(["pandoc", str(normalized), "--from=gfm", "--to=html5", "--standalone", "--output", str(html)])
            run(["weasyprint", str(html), str(pdf)])
            rendered += 1
    print(f"rendered {rendered} translation(s) into {args.output_dir}")


if __name__ == "__main__":
    main()
