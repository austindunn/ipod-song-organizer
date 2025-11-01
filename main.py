import argparse
from pathlib import Path
from mutagen import File
import os
import re

parser = argparse.ArgumentParser()
parser.add_argument('source_dir', help='Source directory containing music files')
parser.add_argument('dest_dir', help='Destination directory for organized files')
parser.add_argument('--dry-run', action='store_true', help='Run program in dry-run mode')
parser.add_argument('--log-file', help='Output messaging to specified file')

args = parser.parse_args()

source_dir = args.source_dir
dest_dir = args.dest_dir
dry_run = args.dry_run
log_file = args.log_file


def log_message(message, log_file=None, level=0):
    log_levels = ['LOG', 'INFO', 'WARNING']

    if level > 0:
        print(f"{log_levels[level]}: {message}")

    if log_file:
        with open(log_file, 'a') as f:
            f.write(f"{log_levels[level]}: {message}\n")


def sanitize_filename(filename):
    filename = filename.replace('/', '-')
    filename = filename.replace('\\', '-')
    filename = filename.replace(':', ' -')
    filename = filename.replace('*', '')
    filename = filename.replace('?', '')
    filename = filename.replace('"', "'")
    filename = filename.replace('<', '(')
    filename = filename.replace('>', ')')
    filename = filename.replace('|', '-')

    filename = filename.strip('. ')
    filename = re.sub(r'\s+', ' ', filename)

    return filename

if not os.path.isdir(source_dir):
    raise Exception(f"Argument #1: {source_dir} is not a valid directory")
dest_path = Path(dest_dir)
if not dest_path.exists():
    dest_path.mkdir(parents=True, exist_ok=True)

count_moved = 0
source_path = Path(source_dir)
for filepath in source_path.iterdir():
    if not filepath.is_file():
        continue

    try:
        audio = File(filepath)
    except Exception as e:
        log_message(f"Error reading file {filepath.name}: {e}", log_file=log_file, level=2)
        continue

    if filepath.suffix.lower() == '.mp3':
        artist_name = audio.get('TPE1', [None])[0]
        album_name = audio.get('TALB', [None])[0]
        song_title = audio.get('TIT2', [None])[0]
    elif filepath.suffix.lower() in ['.m4a', '.m4p']:
        artist_name = audio.get('\xa9ART', [None])[0]
        album_name = audio.get('\xa9alb', [None])[0]
        song_title = audio.get('\xa9nam', [None])[0]
    else:
        log_message(f"Skipping unsupported file type: {filepath.suffix} for file {filepath.name}", log_file=log_file, level=2)
        continue

    if artist_name is None or album_name is None or song_title is None:
        log_message(
            f"Invalid metadata for file {filepath.name}: Artist - {artist_name}, Album - {album_name}, Song - {song_title}",
            log_file=log_file,
            level=2,
        )
        continue

    artist = sanitize_filename(artist_name)
    album = sanitize_filename(album_name)
    title = sanitize_filename(song_title)

    song_dest_dir = Path(dest_dir) / artist / album
    extension = filepath.suffix
    new_filename = title + extension
    dest_file = song_dest_dir / new_filename
    if dest_file.exists():
        log_message(f"Warning: {dest_file} already exists, skipping {filepath.name}", log_file=log_file, level=2)
        continue

    if dry_run:
        count_moved += 1
        log_message(f"dest_file: {dest_file}", log_file=log_file, level=1)
        continue

    song_dest_dir.mkdir(parents=True, exist_ok=True)
    filepath.rename(dest_file)
    count_moved += 1

if dry_run:
    log_message(f"DRY RUN: Would have moved {count_moved} files to {dest_dir}", log_file=log_file, level=1)
    exit()

log_message(f"Moved {count_moved} files to {dest_dir}", log_file=log_file, level=1)

