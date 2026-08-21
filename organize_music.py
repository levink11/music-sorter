#!/usr/bin/env python3
import os
import glob
import re
import shutil
import sys
import mutagen
from tinytag import TinyTag

# Comprehensive set of supported audio file extensions
SUPPORTED_EXTENSIONS = {
    '.mp3', '.m4a', '.flac', '.wav', '.aiff', '.aif',
    '.aac', '.ogg', '.opus', '.wma', '.alac', '.ape',
    '.wv', '.m4p', '.m4b'
}

def sanitize_folder_name(name):
    if not name:
        return "Unknown Genre"
    
    # Strip leading/trailing whitespace
    name = str(name).strip()
    
    # Replace forward slashes with ' - ' to prevent path splitting while keeping readability
    name = name.replace('/', ' - ')
    
    # Replace backslashes and invalid OS filename characters
    name = re.sub(r'[\\:*?"<>|]', '_', name)
    
    # Collapse multiple spaces or dashes
    name = re.sub(r'\s+', ' ', name).strip()
    
    return name if name else "Unknown Genre"

def get_genre(filepath):
    """
    Multi-engine genre extraction targeting all major audio formats:
    1. Mutagen EasyID3 / Easy Tag wrapper
    2. Format-specific Mutagen tag inspection (ID3, MP4, Vorbis, RIFF)
    3. TinyTag fallback for legacy or non-standard containers
    """
    # Engine 1: Mutagen Easy interface (works across MP3, FLAC, M4A, OGG, AIFF, WAV)
    try:
        audio = mutagen.File(filepath, easy=True)
        if audio and 'genre' in audio:
            genre_val = audio['genre']
            if isinstance(genre_val, list) and len(genre_val) > 0 and str(genre_val[0]).strip():
                return str(genre_val[0]).strip()
            elif isinstance(genre_val, str) and genre_val.strip():
                return genre_val.strip()
    except Exception:
        pass

    # Engine 2: Raw Mutagen tag dictionary lookup
    try:
        audio = mutagen.File(filepath)
        if audio and hasattr(audio, 'tags') and audio.tags:
            tags = audio.tags
            # Common tag frames across ID3, MP4 atoms, Vorbis comments
            for key in ['TCON', '\xa9gen', 'genre', 'GENRE', 'Genre']:
                if key in tags:
                    val = str(tags[key])
                    if val and val.strip():
                        return val.strip()
            # Case-insensitive key scan
            for key, val in tags.items():
                if 'genre' in str(key).lower():
                    val_str = str(val)
                    if val_str and val_str.strip():
                        return val_str.strip()
    except Exception:
        pass

    # Engine 3: TinyTag fallback
    try:
        tag = TinyTag.get(filepath)
        if tag and tag.genre and str(tag.genre).strip():
            return str(tag.genre).strip()
    except Exception:
        pass

    return "Unknown Genre"

def find_audio_files(source_dir):
    audio_files = []
    for root, _, files in os.walk(source_dir):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in SUPPORTED_EXTENSIONS:
                audio_files.append(os.path.join(root, file))
    return sorted(audio_files)

def main():
    downloads_dir = os.path.expanduser('~/Downloads')
    desktop_music_dir = os.path.expanduser('~/Desktop/music categories')
    
    # Ensure target directory exists
    os.makedirs(desktop_music_dir, exist_ok=True)
    
    # Find all supported audio files in Downloads
    files = find_audio_files(downloads_dir)
    
    print(f"==================================================")
    print(f"Universal Music Genre Automation Sorter")
    print(f"Source Directory : {downloads_dir}")
    print(f"Target Directory : {desktop_music_dir}")
    print(f"Supported Formats: {', '.join(sorted(SUPPORTED_EXTENSIONS))}")
    print(f"Total Audio files found: {len(files)}")
    print(f"==================================================\n")
    
    if not files:
        print("No matching audio files found in Downloads.")
        return

    moved_records = []
    genre_counts = {}
    format_counts = {}

    for file_path in files:
        filename = os.path.basename(file_path)
        ext = os.path.splitext(filename)[1].lower()
        
        raw_genre = get_genre(file_path)
        folder_genre = sanitize_folder_name(raw_genre)
        
        target_folder = os.path.join(desktop_music_dir, folder_genre)
        os.makedirs(target_folder, exist_ok=True)
        
        target_path = os.path.join(target_folder, filename)
        
        # Handle filename collisions if file already exists in destination
        if os.path.exists(target_path):
            base, ext_orig = os.path.splitext(filename)
            counter = 1
            while os.path.exists(os.path.join(target_folder, f"{base}_{counter}{ext_orig}")):
                counter += 1
            target_path = os.path.join(target_folder, f"{base}_{counter}{ext_orig}")
        
        # Move the file
        shutil.move(file_path, target_path)
        
        dest_filename = os.path.basename(target_path)
        moved_records.append({
            'file': filename,
            'dest_file': dest_filename,
            'ext': ext,
            'raw_genre': raw_genre,
            'folder': folder_genre
        })
        
        genre_counts[folder_genre] = genre_counts.get(folder_genre, 0) + 1
        format_counts[ext] = format_counts.get(ext, 0) + 1
        
        print(f"[MOVED] [{ext.upper()}] '{filename}' -> '{folder_genre}/{dest_filename}'")

    print(f"\n==================================================")
    print(f"SUMMARY REPORT")
    print(f"==================================================")
    print(f"Total Audio Files Processed & Moved: {len(moved_records)}")
    print(f"Unique Genre Folders Created       : {len(genre_counts)}\n")
    
    print("--- BREAKDOWN BY GENRE FOLDER ---")
    print(f"{'GENRE FOLDER':<38} | {'TRACK COUNT':<10}")
    print("-" * 52)
    for folder, count in sorted(genre_counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"{folder:<38} | {count:<10}")

    print("\n--- BREAKDOWN BY AUDIO FORMAT ---")
    print(f"{'FORMAT':<15} | {'TRACK COUNT':<10}")
    print("-" * 30)
    for fmt, count in sorted(format_counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"{fmt.upper():<15} | {count:<10}")

if __name__ == '__main__':
    main()
