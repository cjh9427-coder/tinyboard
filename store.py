"""JSON list of notes stored in a single file."""

import json
from pathlib import Path


def add_note(path, text):
    """Append text and write the notes back as a JSON list."""
    notes = list_notes(path)
    notes.append(text)
    Path(path).write_text(
        json.dumps(notes, ensure_ascii=False),
        encoding="utf-8",
    )


def list_notes(path):
    """Return the notes at path, or an empty list when the file is missing."""
    file_path = Path(path)
    if not file_path.exists():
        return []
    return json.loads(file_path.read_text(encoding="utf-8"))
