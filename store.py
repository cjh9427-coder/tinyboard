import json
from pathlib import Path


def add_note(path, text):
    notes = list_notes(path)
    notes.append(text)
    with Path(path).open("w", encoding="utf-8") as file:
        json.dump(notes, file, ensure_ascii=False)


def list_notes(path):
    file_path = Path(path)
    if not file_path.exists():
        return []
    with file_path.open(encoding="utf-8") as file:
        return json.load(file)
