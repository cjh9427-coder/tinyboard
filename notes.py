def add_note(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("note text must not be empty")
    return cleaned
