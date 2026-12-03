"""A keystroke pair is kept only when the edit changes more than whitespace."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['keystrokepairs']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import keystrokepairs

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, final):
    row = keystrokepairs.capture("renews in June", final)
    if row["final"].split() == row["draft"].split():
        return _refuse("whitespace only")
    return _keep(directory, row["final"])
