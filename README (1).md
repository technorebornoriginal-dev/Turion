# Turion

**Turion** is a fast, safe, zero-dependency Python CLI tool that organizes cluttered directories into clean category subfolders.

## Features

- **Automatic Sorting:** Categorizes files into `Images`, `Documents`, `Spreadsheets`, `Presentations`, `Audio`, `Video`, `Archives`, `Code`, and `Others`.
- **Safe Dry Run (`--dry-run`):** Preview every planned move before touching a single file.
- **No Overwrites:** Automatically resolves duplicate filenames by appending `_1`, `_2`, etc.
- **Hidden Files Control:** Skips dotfiles by default; opt in with `--include-hidden`.
- **Zero External Dependencies:** Built entirely with the Python standard library (`pathlib`, `shutil`, `argparse`).

## Requirements

- Python **3.9+**

## Usage

Clone the repository:

```bash
git clone https://github.com/technorebornoriginal-dev/Turion.git
cd Turion
```

Preview changes without moving any files:

```bash
python main.py /path/to/your/folder --dry-run
```

Organize a directory:

```bash
python main.py /path/to/your/folder
```

Organize the current directory (including hidden files):

```bash
python main.py . --include-hidden
```

Check the version:

```bash
python main.py --version
```

## Running Tests

Install `pytest` and run the test suite:

```bash
pip install -r requirements-dev.txt
pytest -v
```

## Project Structure

```text
Turion/
├── main.py               # Core file organizer and CLI entrypoint
├── test_main.py          # Unit tests covering sorting, dry-run, and collision handling
├── requirements-dev.txt  # Development dependencies (pytest, flake8)
├── Dockerfile            # Containerized execution environment
├── README.md             # Project documentation
├── SECURITY.md           # Security reporting policy
├── CONTRIBUTING.md       # Contribution guidelines
└── LICENSE               # MIT License
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
