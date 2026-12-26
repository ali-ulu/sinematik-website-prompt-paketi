#!/usr/bin/env python3
"""Validate Sinematik Website Prompt package structure."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES_DIR = ROOT / "categories"
REQUIRED_SECTIONS = (
    "### Hero",
    "### Cinematic Film",
    "### Multi-Angle",
    "### Detail",
)
# Accept common heading variants
SECTION_PATTERNS = [
    re.compile(r"^###\s+Hero\b", re.M),
    re.compile(r"^###\s+Cinematic Film", re.M),
    re.compile(r"^###\s+Multi-Angle", re.M),
    re.compile(r"^###\s+Detail", re.M),
]
PIXEL_HINTS = (
    "pixel-identical",
    "pixel-identical to the reference",
    "100% identical to the reference",
    "must stay 100% identical",
)


def validate_category_file(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")

    if not text.strip():
        return [f"{path.name}: empty file"]

    if not re.search(r"^##\s+\d+\.", text, re.M):
        errors.append(f"{path.name}: missing category heading (## N. Title)")

    for label, pattern in zip(
        ("Hero", "Cinematic Film", "Multi-Angle", "Detail"),
        SECTION_PATTERNS,
    ):
        if not pattern.search(text):
            errors.append(f"{path.name}: missing section '{label}'")

    # Code fences for prompts
    fence_count = text.count("```")
    if fence_count < 8:  # 4 sections × open/close
        errors.append(
            f"{path.name}: expected at least 4 fenced prompt blocks (found {fence_count // 2})"
        )

    # Soft check: pixel fidelity language (warn-style, still fail for CI consistency)
    lower = text.lower()
    if not any(h in lower for h in PIXEL_HINTS):
        errors.append(
            f"{path.name}: missing pixel-level reference fidelity language"
        )

    return errors


def main() -> int:
    report_lines: list[str] = ["## Validation report", ""]
    all_errors: list[str] = []

    if not CATEGORIES_DIR.is_dir():
        msg = "categories/ directory not found"
        report_lines.append(f"- ❌ {msg}")
        Path("validation-report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
        print(msg, file=sys.stderr)
        return 1

    files = sorted(CATEGORIES_DIR.glob("*.md"))
    if not files:
        msg = "No category markdown files under categories/"
        report_lines.append(f"- ⚠️ {msg}")
        Path("validation-report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
        print(msg)
        # Not a hard fail while repo is still being populated
        return 0

    report_lines.append(f"Checked **{len(files)}** category file(s).\n")

    for path in files:
        errs = validate_category_file(path)
        if errs:
            all_errors.extend(errs)
            report_lines.append(f"- ❌ `{path.name}`")
            for e in errs:
                report_lines.append(f"  - {e}")
        else:
            report_lines.append(f"- ✅ `{path.name}`")

    # Optional: main package file if present and non-trivial
    main_pkg = ROOT / "Sinematik_Website_Prompt_Paketi.md"
    if main_pkg.is_file() and main_pkg.stat().st_size > 5000:
        text = main_pkg.read_text(encoding="utf-8")
        cats = len(re.findall(r"^##\s+\d+\.", text, re.M))
        report_lines.append(f"\nMain package categories detected: **{cats}**")

    Path("validation-report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    if all_errors:
        print("Validation failed:")
        for e in all_errors:
            print(f"  - {e}")
        return 1

    print(f"OK – {len(files)} category file(s) passed structure checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
