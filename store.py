"""A JSON file that stores notes as a list of strings."""

import json
from pathlib import Path


def list_notes(path):
    """Return the notes at path. A missing file is an empty list."""
    file = Path(path)
    if not file.exists():
        return []
    with file.open(encoding="utf-8") as handle:
        return json.load(handle)


def add_note(path, text):
    """Append text and write the notes back as a JSON list."""
    notes = list_notes(path)
    notes.append(text)
    with Path(path).open("w", encoding="utf-8") as handle:
        json.dump(notes, handle, ensure_ascii=False)
        handle.write("\n")
