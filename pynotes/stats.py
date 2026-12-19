from pynotes.models import Note


def word_count(note: Note) -> int:
    return len(note.body.split(" "))


def average_words(notes: list[Note]) -> float:
    total = sum(word_count(n) for n in notes)
    return total / len(notes)
