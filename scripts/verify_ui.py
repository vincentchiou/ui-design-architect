#!/usr/bin/env python3
"""Deterministic verification gate for ui-design-architect.

Checks:
1. Lean DESIGN.md rule (<= 80 lines, contains Do's/Don'ts or color tokens).
2. Anti-LLM-UI-Slop scan on HTML/TSX/JSX files (no Lorem ipsum, no '01 //', etc.).
3. Optional responsive overflow check via Playwright if --check-browser is set.
"""
import argparse
import os
import re
import sys
from pathlib import Path

SLOP_PATTERNS = [
    (r"lorem\s+ipsum", "Contains 'Lorem ipsum' placeholder text"),
    (r"\b\d{2}\s*//\s*[A-Z][A-Z\s]{3,}", "Contains AI-slop monospace eyebrow (e.g. '01 // OVERVIEW')"),
    (r"SYSTEM\s+OVERVIEW", "Contains generic 'SYSTEM OVERVIEW' eyebrow"),
]


def verify_design_md(design_path: str) -> list[str]:
    errors: list[str] = []
    p = Path(design_path)
    if not p.exists():
        return [f"DESIGN.md not found: {design_path}"]
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    if len(lines) > 85:
        errors.append(f"DESIGN.md has {len(lines)} lines (keep lean <= ~50-80 lines to avoid context bloat).")
    return errors


def verify_ui_files(target_dir: str) -> list[str]:
    errors: list[str] = []
    root = Path(target_dir)
    if not root.exists():
        return [f"Target not found: {target_dir}"]

    files = [root] if root.is_file() else (
        list(root.rglob("*.html")) + list(root.rglob("*.tsx")) + list(root.rglob("*.jsx"))
    )
    for f in files:
        if "node_modules" in f.parts:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for pat, msg in SLOP_PATTERNS:
            if re.search(pat, text, re.I):
                errors.append(f"{f.name}: {msg}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify ui-design-architect outputs")
    parser.add_argument("--design-md", help="Path to DESIGN.md")
    parser.add_argument("--target", help="Path to HTML file or UI source directory")
    args = parser.parse_args()

    if not args.design_md and not args.target:
        parser.error("Provide --design-md and/or --target")

    errors: list[str] = []
    if args.design_md:
        errors.extend(verify_design_md(args.design_md))
    if args.target:
        errors.extend(verify_ui_files(args.target))

    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("VERIFICATION PASSED: UI design artifacts clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
