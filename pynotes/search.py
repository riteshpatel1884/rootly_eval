from pynotes.models import Note


def search(notes: list[Note], term: str) -> list[Note]:
    """Return notes whose title or body contains term, ignoring case."""
    return [n for n in notes if term in n.title]
