# tuirq

A lightweight Python file organizer CLI with dry-run mode and duplicate protection.

## Features

- Sorts files into categorized folders (Images, Documents, Spreadsheets, Presentations, Audio, Video, Archives, Code, Other)
- **Dry-run mode** (`--dry-run`) to preview changes before moving files
- **Duplicate protection** that automatically renames colliding files instead of overwriting them

## Usage

Preview changes without moving files:

```bash
python main.py /path/to/folder --dry-run
```

Organize files in place:

```bash
python main.py /path/to/folder
```

## Roadmap

- Custom category rules via a config file
- Recursive directory organization option
- Undo log for reversing recent moves
