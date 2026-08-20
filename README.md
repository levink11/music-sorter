# 🎵 macOS AIFF Music Genre Sorter

An autonomous macOS file automation tool that scans your Downloads folder, extracts embedded ID3 genre metadata from `.aiff` and `.aif` audio files, and dynamically organizes them into genre subfolders on your Desktop.

---

## 🌟 Features

- **Automated Scanning**: Specifically searches `~/Downloads` for `.aiff` and `.aif` audio files.
- **ID3 Metadata Extraction**: Reads `TCON` (Genre) frames using `mutagen` with fallback to `tinytag`.
- **Sanitized Directory Creation**: Handles slashes and invalid path characters in genre names (e.g. converts `Minimal / Deep Tech` to `Minimal - Deep Tech`).
- **Smart Fallback**: Moves untagged or unreadable files into an `Unknown Genre` folder.
- **Desktop Folder & Shortcut**: Categorized music is placed in `~/Desktop/music categories/`. Includes an executable desktop shortcut (`Organize Music.command`) for quick double-click execution.

---

## 🚀 Getting Started

### Prerequisites

- macOS 10.15 or later
- Python 3.9+

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/levink11/music-sorter.git
   cd music-sorter
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🛠️ Usage

Run the sorter script directly:
```bash
python3 organize_music.py
```

Or execute via the Desktop shortcut (`Organize Music.command`).

---

## 📄 License

MIT License
