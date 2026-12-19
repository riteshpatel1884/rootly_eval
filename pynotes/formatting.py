from pynotes.models import Note


def format_note(note: Note) -> str:
    tags = ", ".join(note.tags) if note.tags else "none"
    return f"[{note.id}] {note.title} ({note.created:%Y-%m-%d}) tags: {tags}"


def format_list(notes: list[Note]) -> str:
    if not notes:
        return "No notes yet."
    return "\n".join(format_note(n) for n in notes)
