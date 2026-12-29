"""Check repository navigation, Markdown fences, and protected documents."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROTECTED = {
    # Exact-text review recorded in research/MathematicalAudit.md.
    "related-results/GenericMultinomialCoefficientTransfer.md": (
        "7eb98848bcf46c7d93e0056acd299b512bd9cd01ffa6b8f64314060a97ec5320"
    ),
    "related-results/A113424SignedStrengthening.md": (
        "61ef206e7ef8cb82a60b01007262413c7b0903e52f5eb1fb04e4bd1ef997ffd7"
    ),
    "BALA_VERSION.md": (
        "6ac0d1bdc83af028475a3a0663435385da68808a7fda282b6029089eb38a7862"
    ),
}
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def check_protected_files() -> int:
    checks = 0
    for relative, expected in PROTECTED.items():
        path = ROOT / relative
        data = path.read_bytes()
        # The published digest uses CRLF. Git stores LF. Accept either
        # uniform checkout style, leaving mixed line endings detectable.
        if relative == "BALA_VERSION.md" and b"\r" not in data:
            data = data.replace(b"\n", b"\r\n")
        actual = hashlib.sha256(data).hexdigest()
        assert actual == expected, (
            f"{relative} changed: expected sha256 {expected}, found {actual}"
        )
        checks += 1
    return checks


def local_target(raw_target: str) -> str | None:
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return None
    # LaTeX coefficient extraction such as ``[x^N](1+x+x^3)`` has the same
    # character shape as a Markdown link. Local repository links here name a
    # file or directory and therefore contain a path separator or extension.
    if "/" not in target and "\\" not in target and "." not in target:
        return None
    return target.split("#", 1)[0]


def check_markdown_links() -> int:
    checks = 0
    for markdown in sorted(ROOT.rglob("*.md")):
        if {".git", "tmp"}.intersection(markdown.relative_to(ROOT).parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(text):
            relative = local_target(match.group(1))
            if not relative:
                continue
            destination = (markdown.parent / relative).resolve()
            assert destination.exists(), (
                f"broken local link in {markdown.relative_to(ROOT)}: "
                f"{match.group(1)}"
            )
            checks += 1
    return checks


def check_fences() -> int:
    checks = 0
    for markdown in sorted(ROOT.rglob("*.md")):
        if {".git", "tmp"}.intersection(markdown.relative_to(ROOT).parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        fence_count = sum(
            1 for line in text.splitlines() if line.lstrip().startswith("```")
        )
        assert fence_count % 2 == 0, (
            f"unbalanced Markdown fence in {markdown.relative_to(ROOT)}"
        )
        checks += 1
    return checks


def main() -> None:
    protected = check_protected_files()
    links = check_markdown_links()
    fences = check_fences()
    print(f"protected-file checks: {protected}")
    print(f"local-link checks: {links}")
    print(f"Markdown-fence checks: {fences}")
    print(f"all {protected + links + fences} repository integrity checks passed")


if __name__ == "__main__":
    main()
