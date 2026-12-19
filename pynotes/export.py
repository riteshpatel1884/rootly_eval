from pynotes.models import Note


def export_json(notes: list[Note], path: str) -> None:
    rows = [{"id": n.id, "title": n.title, "body": n.body} for n in notes]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)


def export_markdown(notes: list[Note]) -> str:
    lines = []
    for n in notes:
        lines.append("#" + n.title)
        lines.append(n.body)
    return "\n".join(lines)
