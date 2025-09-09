# py-notes-cli

Tiny CLI to append timestamped notes to a local file.

## Usage

Run the script with a note to append. By default the note is appended to a file called `notes.txt` in the current working directory. You can specify a different target file with the `--file` option.

```bash
python notes.py "My first note"
python notes.py "Another note" --file my_notes.txt
```

Each note will be prefixed with the current date and time.