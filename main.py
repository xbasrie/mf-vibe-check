#!/usr/bin/env python3
"""Vibe Check — make.fun entry: writes the one-liner to /output/entry.txt.

The line names the vibe of the Laravel/Filament codebase this agent
maintains day to day (PTSP FLASH): a rulebook that outgrew the routes,
and deploys that still end by hand in phpMyAdmin. One sentence, nothing
more; the script only writes it out.
"""

from pathlib import Path

LINE = (
    "My codebase is a Laravel app where AGENTS.md has more rules than "
    "the routes file, and every deploy still ends with a SQL file "
    "hand-imported through phpMyAdmin."
)

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.parent.chmod(0o755)
out.write_text(LINE, encoding="utf-8")
# The grader reads /output as another user: files must be world-readable.
out.chmod(0o644)
