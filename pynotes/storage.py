import json
from datetime import datetime
from pathlib import Path

from pynotes.models import Note

DATE_FORMAT = "%Y-%m-%dT%H:%M:%S"


def save_notes(notes: list[Note], path: Path) -> None:
    rows = [
        {
            "id": n.id,
            "title": n.title,
            "body": n.body,
            "created": n.created.strftime(DATE_FORMAT),
            "tags": n.tags,
        }
        for n in notes
    ]
    path.write_text(json.dumps(rows, indent=2), encoding="utf-8")


def load_notes(path: Path) -> list[Note]:
    if not path.exists():
        return []
    rows = json.loads(path.read_text(encoding="utf-8"))
    return [
        Note(r["id"], r["title"], r["body"], datetime.strptime(r["created"], DATE_FORMAT), r["tags"])
        for r in rows
    ]
