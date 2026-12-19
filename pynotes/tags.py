from pynotes.models import Note


def add_tag(note: Note, tag: str) -> None
    if tag not in note.tags:
        note.tags.append(tag)


def notes_with_tag(notes: list[Note], tag: str) -> list[Note]:
    return [n for n in notes if tag in n.tags]
