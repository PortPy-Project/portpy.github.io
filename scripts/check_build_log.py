#!/usr/bin/env python3
"""Fail the build on MkDocs warnings that indicate broken pages or links.

`mkdocs build --strict` cannot be used for this site because the API reference is rendered from
PortPy's docstrings, and griffe emits warnings for docstring/signature mismatches that live in the
PortPy repository, not here. This script scans the build log and fails only on warnings this
repository is responsible for: missing pages, broken relative links, unrecognised anchors, nav
entries that point nowhere, and build errors.

Usage:  mkdocs build 2>&1 | tee build.log ; python scripts/check_build_log.py build.log
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Warnings that come from the PortPy source tree rather than from this site.
IGNORE = (
    "griffe:",                      # docstring parsing of PortPy code
    "mkdocs_autorefs:",             # cross-references inside PortPy docstrings
    "Div at",                       # pandoc notices while converting notebook markdown cells
)

FAIL = re.compile(
    r"^(ERROR|WARNING)\s+-\s+(?!.*(?:" + "|".join(re.escape(s) for s in IGNORE) + r"))",
)


def main(path: str) -> int:
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    bad = [line for line in text.splitlines() if FAIL.match(line)]
    if "Aborted with a BuildError" in text or "ERROR" in text and any(l.startswith("ERROR") for l in bad):
        bad.append("build aborted with an error")
    if bad:
        print("Build log contains warnings/errors attributable to this repository:\n")
        print("\n".join(bad))
        return 1
    print("Build log clean (ignoring PortPy docstring warnings).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "build.log"))
