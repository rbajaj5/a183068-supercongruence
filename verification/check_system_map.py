"""Check that the research map links every note exactly once."""

from collections import Counter
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "system" / "MAP.md"
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")


def expected_notes() -> set[str]:
    related = ROOT / "related-results"
    gram = ROOT / "experiments" / "gaussian-prime-gram-zooms"
    notes = set(related.glob("*.md")) - {related / "README.md"}
    notes.update(gram.rglob("*.md"))
    return {"../" + p.relative_to(ROOT).as_posix() for p in notes if p.is_file()}


def check_map(text: str, expected: set[str]) -> int:
    """Each list item contains one or more primary links separated by a middle dot."""
    counts: Counter[str] = Counter()
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("- "):
            for item in line[2:].split(" · "):
                link = LINK.fullmatch(item)
                if not link or not link[1].strip():
                    errors.append(f"line {number} has a malformed entry {item!r}")
                    continue
                counts[link[2]] += 1
        else:
            for _, target in LINK.findall(line):
                if target.startswith(("../related-results/", "../experiments/")):
                    errors.append(f"line {number} links a note outside the list {target}")
    for target in sorted(expected - counts.keys()):
        errors.append(f"missing {target}")
    for target in sorted(counts.keys() - expected):
        errors.append(f"stale or out-of-scope {target}")
    for target, count in counts.items():
        if count > 1:
            errors.append(f"duplicate {target} ({count} entries)")
    if errors:
        raise ValueError("\n".join(errors))
    return len(counts)


if __name__ == "__main__":
    total = check_map(MAP.read_text(encoding="utf-8"), expected_notes())
    print(f"Research map covers {total} notes exactly once.")
