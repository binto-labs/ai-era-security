#!/usr/bin/env python3
"""Check that the manual's internal structure holds together.

1. Every relative Markdown link points at a file that exists.
2. Every #anchor points at a heading that exists in the target file.
3. Every control prefix named in the principles has a section in the catalogue.
4. The number of rules is the same in every layer.

No dependencies. Exit code 1 on any failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*)$")
FENCE = re.compile(r"^(```|~~~)")


def slug(heading: str) -> str:
    """GitHub-style heading anchor."""
    text = re.sub(r"[`*_]", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def scan(path: Path):
    """Return (anchors, links) for a file, ignoring fenced code blocks."""
    anchors, links, fenced = set(), [], False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE.match(line.strip()):
            fenced = not fenced
            continue
        if fenced:
            continue
        match = HEADING.match(line)
        if match:
            anchors.add(slug(match.group(1)))
        for target in LINK.findall(line):
            links.append((number, target))
    return anchors, links


def main() -> int:
    files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    scanned = {p: scan(p) for p in files}
    errors = []

    for path, (_, links) in scanned.items():
        for number, target in links:
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue  # external link
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            where = f"{path.relative_to(ROOT)}:{number}"
            if not dest.exists():
                errors.append(f"{where}: missing target {target}")
                continue
            if dest.is_dir() or not anchor:
                continue
            if dest not in scanned:
                continue
            if anchor not in scanned[dest][0]:
                errors.append(f"{where}: missing anchor #{anchor} in {dest.relative_to(ROOT)}")

    principles = (ROOT / "manual" / "1-principles.md").read_text(encoding="utf-8")
    controls = (ROOT / "manual" / "3-controls.md").read_text(encoding="utf-8")
    for prefix in sorted(set(re.findall(r"Controls `([A-Z]{2})-`", principles))):
        if not re.search(rf"^## {prefix}: ", controls, re.M):
            errors.append(f"manual/1-principles.md: control prefix {prefix}- has no section in 3-controls.md")

    start = (ROOT / "manual" / "0-start-here.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    counts = {
        "Layer 0 rules": len(re.findall(r"^\*\*\d+\. ", start, re.M)),
        "Layer 1 principles": len(re.findall(r"^## P\d+\. ", principles, re.M)),
        "Layer 2 pattern pages": len(list((ROOT / "manual" / "patterns").glob("[0-9][0-9]-*.md"))),
        "Layer 3 control sections": len(re.findall(r"^## [A-Z]{2}: ", controls, re.M)),
        "README rule list": len(re.findall(r"^\d+\. ", readme.split("## What this manual is")[0], re.M)),
    }
    if len(set(counts.values())) != 1:
        errors.append(f"rule count differs between layers: {counts}")

    for error in errors:
        print(error)
    print(f"{len(files)} files checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
