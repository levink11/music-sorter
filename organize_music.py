#!/usr/bin/env python3
import os
import glob
import re
import shutil
import sys
import mutagen
from mutagen.aiff import AIFF
from tinytag import TinyTag

def sanitize_folder_name(name):
    if not name:
        return "Unknown Genre"
    
    # Strip leading/trailing whitespace
    name = name.strip()
    
    # Replace forward slashes with ' - ' to avoid directory splitting while keeping readability
    name = name.replace('/', ' - ')
    
    # Replace backslashes and other invalid OS characters
    name = re.sub(r'[\\:*?"<>|]', '_', name)
    
    # Clean up duplicate spaces or dashes
    name = re.sub(r'\s+', ' ', name).strip()
    
    return name if name else "Unknown Genre"

def get_genre(filepath):
    # Try mutagen first (full ID3 support for AIFF)
    try:
        audio = AIFF(filepath)
        if audio.tags:
            # Check TCON frame (ID3v2 Genre)
            if 'TCON' in audio.tags:
                genre_val = str(audio.tags['TCON'])
                if genre_val and genre_val.strip():
                    return genre_val.strip()
            
            # Check any tag containing genre
            for key in audio.tags.keys():
                if 'genre' in key.lower():
                    genre_val = str(audio.tags[key])
                    if genre_val and genre_val.strip():
                        return genre_val.strip()
    except Exception as e:
        pass
    
    # Fallback to tinytag
    try:
        tag = TinyTag.get(filepath)
        if tag and tag.genre and tag.genre.strip():
            return tag.genre.strip()
    except Exception as e:
        pass
    
    return "Unknown Genre"

def main():
    downloads_dir = os.path.expanduser('~/Downloads')
    desktop_music_dir = os.path.expanduser('~/Desktop/music categories')
    
    # Ensure base target directory exists
    os.makedirs(desktop_music_dir, exist_ok=True)
    
    # Find all .aiff and .aif files
    files = []
    for ext in ['*.aiff', '*.aif', '*.AIFF', '*.AIF']:
        files.extend(glob.glob(os.path.join(downloads_dir, ext)))
    
    # Deduplicate in case case-folding matches same file
    files = sorted(list(set(files)))
    
    print(f"==================================================")
    print(f"AIFF Music Genre Automation")
    print(f"Source Directory : {downloads_dir}")
    print(f"Target Directory : {desktop_music_dir}")
    print(f"Total AIFF files found: {len(files)}")
    print(f"==================================================\n")
    
    if not files:
        print("No .aiff or .aif files found in Downloads.")
        return

    moved_records = []
    genre_counts = {}

    for file_path in files:
        filename = os.path.basename(file_path)
        raw_genre = get_genre(file_path)
        folder_genre = sanitize_folder_name(raw_genre)
        
        target_folder = os.path.join(desktop_music_dir, folder_genre)
        os.makedirs(target_folder, exist_ok=True)
        
        target_path = os.path.join(target_folder, filename)
        
        # Handle filename collisions if file already exists in target
        if os.path.exists(target_path):
            base, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(os.path.join(target_folder, f"{base}_{counter}{ext}")):
                counter += 1
            target_path = os.path.join(target_folder, f"{base}_{counter}{ext}")
        
        # Move the file
        shutil.move(file_path, target_path)
        
        dest_filename = os.path.basename(target_path)
        moved_records.append({
            'file': filename,
            'dest_file': dest_filename,
            'raw_genre': raw_genre,
            'folder': folder_genre
        })
        
        genre_counts[folder_genre] = genre_counts.get(folder_genre, 0) + 1
        print(f"[MOVED] '{filename}' -> '{folder_genre}/{dest_filename}'")

    print(f"\n==================================================")
    print(f"SUMMARY REPORT")
    print(f"==================================================")
    print(f"Total Songs Processed & Moved: {len(moved_records)}")
    print(f"Unique Genre Folders Created  : {len(genre_counts)}\n")
    
    print(f"{'GENRE FOLDER':<35} | {'SONG COUNT':<10}")
    print("-" * 50)
    for folder, count in sorted(genre_counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"{folder:<35} | {count:<10}")

if __name__ == '__main__':
    main()
