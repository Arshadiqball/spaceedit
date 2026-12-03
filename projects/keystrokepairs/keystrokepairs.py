"""keystrokepairs — the training target is the diff of your edit."""
from __future__ import annotations

import difflib


def capture(draft: str, final: str) -> dict:
    if not draft.strip() or not final.strip():
        raise ValueError("draft and final required")
    if draft == final:
        raise ValueError("no edit")
    diff = "".join(difflib.unified_diff(
        draft.splitlines(keepends=True),
        final.splitlines(keepends=True),
        fromfile="draft",
        tofile="final",
    ))
    if not diff.endswith("\n"):
        diff += "\n"
    return {"draft": draft, "final": final, "diff": diff}
