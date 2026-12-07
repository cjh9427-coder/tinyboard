def add_note(text: str) -> str:
    note = text.strip()
    if note == "":
        raise ValueError("note text must not be empty")
    return note
