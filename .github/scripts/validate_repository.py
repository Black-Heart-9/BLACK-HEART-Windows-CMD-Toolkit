#!/usr/bin/env python3
"""Validate local Markdown links and any ZIP archives in the repository."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+['\"][^)]*['\"])?\)")
errors = []


for markdown in ROOT.rglob("*.md"):
    if ".git" in markdown.parts:
        continue
    content = markdown.read_text(encoding="utf-8")
    for match in LINK.finditer(content):
        destination = match.group(1).strip("<>")
        parsed = urlsplit(destination)
        if parsed.scheme or destination.startswith("//"):
            continue
        path = unquote(parsed.path)
        if not path:
            continue
        target = (markdown.parent / path).resolve()
        if not target.is_file():
            errors.append(f"{markdown.relative_to(ROOT)}: missing link target {destination}")


for archive in ROOT.rglob("*.zip"):
    if ".git" in archive.parts:
        continue
    try:
        with ZipFile(archive) as package:
            damaged_member = package.testzip()
            if damaged_member:
                errors.append(
                    f"{archive.relative_to(ROOT)}: corrupt member {damaged_member}"
                )
    except (BadZipFile, OSError) as exc:
        errors.append(f"{archive.relative_to(ROOT)}: invalid ZIP ({exc})")


if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)

print("Markdown local links and available ZIP archives are valid.")
