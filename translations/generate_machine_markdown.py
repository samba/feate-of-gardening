#!/usr/bin/env python3
"""Generate line-preserving machine-assisted Markdown translation drafts."""

import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "translations/languages.tsv"
SOURCE = ROOT / "working/interlinear-source.tsv"
OUTPUT = ROOT / "translations/markdown"
ENDPOINT = "https://translate.googleapis.com/translate_a/single"
BATCH_SIZE = 20
DEFAULT_SLEEP = 0.2


def request_translation(text: str, target: str) -> str:
    query = urllib.parse.urlencode(
        {"client": "gtx", "sl": "en", "tl": target, "dt": "t", "q": text}
    )
    request = urllib.request.Request(
        f"{ENDPOINT}?{query}",
        headers={"User-Agent": "feat-of-gardening-machine-draft/1.0"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = json.load(response)
    if not payload or not payload[0]:
        raise RuntimeError("translation provider returned no translated segments")
    return "".join(segment[0] for segment in payload[0] if segment and segment[0])


def translate_batch(rows, target):
    source = "\n".join(
        f"⟦{row['line']}⟧ {row['interpretive_translation']}" for row in rows
    )
    translated = request_translation(source, target)
    found = dict(
        re.findall(r"⟦(\d+)⟧\s*(.*?)(?=\s*⟦\d+⟧|$)", translated, flags=re.S)
    )
    if len(found) != len(rows):
        raise RuntimeError(f"provider returned {len(found)} line markers for {len(rows)}")
    return {row["line"]: found[row["line"]].strip() for row in rows}


def existing_translations(path):
    if not path.exists():
        return {}
    translations = {}
    for line in path.read_text().splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip()[1:-1].split("|")]
        if len(cells) == 4 and cells[0].isdigit() and cells[3] != "[translation unavailable]":
            translations[cells[0]] = cells[3]
    return translations


def safe_name(code, name):
    return f"{code}-{re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')}.md"


def write_markdown(path, target, code, rows, translations, status, error):
    with path.open("w") as handle:
        handle.write(f"# The Feat of Gardening — {target['name']}\n\n")
        handle.write(f"- Language code: `{code}`\n- Translation status: **{status}**\n")
        handle.write("- Method: machine-assisted draft from the project’s modern interpretive English layer.\n")
        handle.write("- Review status: unreviewed; not suitable as a scholarly translation without human revision.\n")
        if error:
            handle.write(f"- Provider note: `{error}`\n")
        handle.write("\n| Line | Original digitized text | English interpretive source | Machine-assisted rendering |\n")
        handle.write("|---:|---|---|---|\n")
        for row in rows:
            rendered = translations.get(row["line"], "[translation unavailable]")
            original = row["original_digitized_text"].replace("|", "\\|")
            source = row["interpretive_translation"].replace("|", "\\|")
            escaped = rendered.replace("|", "\\|").replace("\n", " ")
            handle.write(f"| {row['line']} | {original} | {source} | {escaped} |\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--languages", help="comma-separated ISO 639-1 codes to generate")
    parser.add_argument("--sleep", type=float, default=DEFAULT_SLEEP)
    parser.add_argument("--refresh-source-only", action="store_true", help="refresh the English source column without contacting the provider")
    args = parser.parse_args()
    with MANIFEST.open(newline="") as handle:
        targets = [row for row in csv.DictReader(handle, delimiter="\t") if row["translation_target"] == "true"]
    with SOURCE.open(newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    OUTPUT.mkdir(parents=True, exist_ok=True)
    selected = set(args.languages.split(",")) if args.languages else None
    for target in targets:
        code = target["iso_639_1"] or target["iso_639_3"]
        if selected and code not in selected:
            continue
        path = OUTPUT / safe_name(code, target["name"])
        translations = existing_translations(path)
        status = "machine-assisted"
        error = ""
        if not target["iso_639_1"]:
            write_markdown(path, target, code, rows, translations, "unavailable from current provider", "provider requires an ISO 639-1 target code")
            continue
        if args.refresh_source_only:
            if not translations:
                status = "unavailable from current provider"
                error = "source-only refresh has no existing machine-assisted rendering"
            write_markdown(path, target, code, rows, translations, status, error)
            continue
        try:
            for start in range(0, len(rows), BATCH_SIZE):
                batch = rows[start : start + BATCH_SIZE]
                for attempt in range(4):
                    try:
                        translations.update(translate_batch(batch, code))
                        break
                    except Exception:
                        if attempt == 3:
                            raise
                        time.sleep(2 ** attempt)
                time.sleep(args.sleep)
        except Exception as exc:
            if translations:
                error = f"provider unavailable; preserved existing rendering: {exc}"
            else:
                status = "unavailable from current provider"
                error = str(exc)
        write_markdown(path, target, code, rows, translations, status, error)


if __name__ == "__main__":
    main()
