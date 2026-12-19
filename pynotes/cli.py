import argparse
from pathlib import Path

from pynotes.formatting import format_list
from pynotes.storage import load_notes

NOTES_FILE = Path("notes.json")


def main() -> None:
    parser = argparse.ArgumentParser(prog="pynotes")
    parser.add_argument("command", choices=["list"])
    args = parser.parse_args()
    notes = load_notes(NOTES_FILE)
    if args.command == "list":
        print(format_list(notes)


if __name__ == "__main__":
    main()
