#!/usr/bin/env python3
"""
py-notes-cli
===============

This simple command-line utility appends a timestamped note to a text file. It is
useful for quickly jotting down ideas or todos directly from the terminal
without having to open a separate note-taking application.

Usage examples:

    # Append a note to the default file (notes.txt)
    python notes.py "Remember to buy milk"

    # Append a note to a custom file
    python notes.py "Meeting notes" --file meeting.txt

The file will be created if it does not exist.
"""

import argparse
import datetime
import pathlib


def append_note(note: str, file_path: pathlib.Path) -> None:
    """Append a timestamped note to the given file.

    Args:
        note: The note to append.
        file_path: Path to the file where the note will be stored.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {note}\n"
    # Ensure the parent directory exists
    file_path.parent.mkdir(parents=True, exist_ok=True)
    # Read existing content if any
    existing = file_path.read_text() if file_path.exists() else ""
    # Write back combined content
    file_path.write_text(existing + entry)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Append a timestamped note to a file.")
    parser.add_argument(
        "note",
        nargs="+",
        help="The content of the note to append.",
    )
    parser.add_argument(
        "--file",
        default="notes.txt",
        help="File to append the note to (default: notes.txt).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    # Join list of note words into a single string
    note = " ".join(args.note)
    file_path = pathlib.Path(args.file)
    append_note(note, file_path)
    print(f"Note added to {file_path}")


if __name__ == "__main__":
    main()