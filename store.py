"""Store notes as a JSON list on disk."""

import json
from pathlib import Path


def add_note(path, text):
    """Append text and write the notes as a JSON list at path."""
    notes = list_notes(path)
    notes.append(text)
    Path(path).write_text(
        json.dumps(notes, ensure_ascii=False),
        encoding="utf-8",
    )


def list_notes(path):
    """Return notes stored at path, or an empty list if the file is missing."""
    source = Path(path)
    if not source.exists():
        return []
    return json.loads(source.read_text(encoding="utf-8"))
