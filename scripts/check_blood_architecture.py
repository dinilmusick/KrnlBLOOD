#!/usr/bin/env python3
"""Enforce portable structural rules for native Blood source files."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MAX_LINES = 200
WARN_LINES = 180
NAMESPACE = re.compile(r"^\s*namespace\s+[A-Za-z_][A-Za-z0-9_.]*\s*$", re.MULTILINE)


def main() -> int:
    failures = []
    warnings = []
    checked = 0

    for path in sorted(ROOT.rglob("*.blood")):
        relative = path.relative_to(ROOT)
        if any(part in {".git", "target", "build", "dist"} for part in relative.parts):
            continue
        if path.name == "package.blood":
            continue

        text = path.read_text(encoding="utf-8")
        lines = len(text.splitlines())
        checked += 1

        if lines > MAX_LINES:
            failures.append(f"{relative}: {lines} lines (maximum {MAX_LINES})")
        elif lines >= WARN_LINES:
            warnings.append(f"{relative}: {lines} lines (refactor threshold {WARN_LINES})")

        namespaces = NAMESPACE.findall(text)
        if len(namespaces) != 1:
            failures.append(
                f"{relative}: expected exactly one namespace declaration; found {len(namespaces)}"
            )

    for item in warnings:
        print(f"WARNING: {item}")
    for item in failures:
        print(f"ERROR: {item}")

    print(
        f"Blood architecture check: {checked} source files checked; "
        f"{len(warnings)} near-limit warning(s); {len(failures)} violation(s)."
    )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
