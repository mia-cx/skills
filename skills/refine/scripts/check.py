#!/usr/bin/env python3
"""Check what nothing else checks in Markdown that agents read.

Usage: check.py FILE...
Prints each file's word count and every problem: a broken relative link or
heading anchor, or frontmatter that YAML would misread. Exits 1 on any problem.
"""
import re
import sys
from pathlib import Path

FENCE = re.compile(r"^( *)(`{3,}|~{3,}).*?^\1\2[^\n]*$", re.M | re.S)
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def anchors(text):
    """The anchors GitHub gives this text's headings."""
    titles = re.findall(r"^#{1,6} +(.+?) *$", FENCE.sub("", text), re.M)
    return {re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-") for t in titles}


def problems(path):
    text = path.read_text()
    if path.name == "SKILL.md":
        head = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not head:
            yield "no frontmatter"
        else:
            for key in ("name", "description"):
                if not re.search(rf"^{key}: *\S", head[1], re.M):
                    yield f"frontmatter has no {key}"
            for key, value in re.findall(r"^([\w-]+): +([^'\"|>\s].*)$", head[1], re.M):
                if ": " in value or " #" in value:
                    yield f"quote the {key} value: it contains ': ' or ' #'"
    body = re.sub(r"`[^`\n]*`", "", FENCE.sub("", text))
    for link in LINK.findall(body):
        if re.match(r"[a-z][a-z0-9+.-]*:|<|/", link, re.I):
            continue
        name, _, anchor = link.partition("#")
        target = path.parent / name if name else path
        if not target.exists():
            yield f"broken link: {link}"
        elif anchor and target.suffix == ".md" and anchor not in anchors(target.read_text()):
            yield f"no such heading: {link}"


failed = False
if len(sys.argv) < 2:
    sys.exit(__doc__)
for arg in sys.argv[1:]:
    path = Path(arg)
    found = list(problems(path))
    failed |= bool(found)
    print(f"{path}: {len(path.read_text().split())} words, {len(found)} problems")
    for problem in found:
        print(f"  {problem}")
sys.exit(failed)
