# File Organizer

A lightweight background script that watches a folder (e.g. `Downloads`) and automatically sorts new files into subfolders by type — images, documents, videos, music, archives, code, programs, and everything else.

## Features

- Watches a folder on a configurable interval and moves new files into type-based subfolders
- Organizes existing files on first run, then keeps monitoring
- Handles duplicate filenames by appending a counter (`file_1.txt`, `file_2.txt`, ...)
- Zero dependencies — pure Python standard library

## Requirements

- Python 3.7+

## Usage

```bash
python file_organizer.py
```

By default it watches your `Downloads` folder. Edit `WATCH_FOLDER` at the top of `file_organizer.py` to change the target directory, and adjust `CHECK_INTERVAL` or the `RULES` dictionary to customize sorting behavior.

Press `Ctrl+C` to stop.

## Configuration

All configuration lives at the top of `file_organizer.py`:

| Setting | Description |
|---|---|
| `WATCH_FOLDER` | Directory to monitor |
| `CHECK_INTERVAL` | Seconds between scans |
| `RULES` | Mapping of destination folder name → list of file extensions |

## License

MIT — see [LICENSE](LICENSE).
