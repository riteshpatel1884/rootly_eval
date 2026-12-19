from pynotes.models import Note


def sort_by_date(notes: list[Note], newest_first: bool = True) -> list[Note]:
    return sorted(notes, key=lambda n: n.created, reverse=not newest_first)


def sort_by_title(notes: list[Note]) -> list[Note]:
    return sorted(notes, key=lambda n: n.title)
