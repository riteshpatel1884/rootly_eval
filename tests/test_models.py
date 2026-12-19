from datetime import datetime

from pynotes.models import Note


def test_note_defaults():
    note = Note(1, "Title", "Body", datetime(2026, 1, 1))
    assert note.tags == []
    assert note.title == "Title"


def test_tags_are_not_shared():
    a = Note(1, "A", "x", datetime(2026, 1, 1))
    b = Note(2, "B", "y", datetime(2026, 1, 1))
    a.tags.append("work")
    assert b.tags == []
