def add_note(text: str) -> str:
    stripped = text.strip()
    if stripped == "":
        raise ValueError("note text must not be empty")
    return stripped
