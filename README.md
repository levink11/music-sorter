# 🎵 Universal macOS Audio Music Genre Sorter

An autonomous macOS file automation tool that scans your Downloads folder, extracts embedded metadata from any downloaded audio format (`.mp3`, `.flac`, `.wav`, `.m4a`, `.aiff`, `.aac`, `.ogg`, `.opus`, `.alac`, `.wma`), and dynamically organizes them into genre subfolders on your Desktop.

---

## 🌟 Features

- **Universal Format Support**: Specifically searches `~/Downloads` for all major audio formats:
  - **Lossless / Uncompressed**: `.aiff`, `.aif`, `.flac`, `.wav`, `.alac`, `.ape`, `.wv`
  - **Lossy**: `.mp3`, `.m4a`, `.aac`, `.ogg`, `.opus`, `.wma`
- **Multi-Engine Metadata Extraction**: Combines `mutagen` (EasyID3, MP4 Atoms, Vorbis Comments, ID3v2) with `tinytag` fallback.
- **Sanitized Directory Creation**: Handles slashes and invalid path characters in genre names (e.g. converts `Minimal / Deep Tech` to `Minimal - Deep Tech`).
- **Smart Fallback**: Moves untagged or unreadable files into an `Unknown Genre` folder.
- **Detailed Format Analytics**: Generates summary reports detailing track counts categorized by Genre and Audio Format.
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
