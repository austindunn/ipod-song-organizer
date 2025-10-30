from pathlib import Path
from mutagen import File
import os
import re
import sys

args = sys.argv
source_dir = args[1]
dest_dir = args[2] if args[2][-1] == '/' else args[2] + '/'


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
    raise Exception('Argument #1: ' + source_dir + ' is not a valid directory')

source_path = Path(source_dir)
for filepath in source_path.iterdir():
    if not filepath.is_file():
        continue

    audio = File(filepath)
    if filepath.suffix.lower() == '.mp3':
        artist = sanitize_filename(audio.get('TPE1', ['Unknown Artist'])[0])
        album = sanitize_filename(audio.get('TALB', ['Unknown Album'])[0])
        title = sanitize_filename(audio.get('TIT2', ['Unknown Title'])[0])
    elif filepath.suffix.lower() in ['.m4a', '.m4p']:
        artist = sanitize_filename(audio.get('\xa9ART', ['Unknown Artist'])[0])
        album = sanitize_filename(audio.get('\xa9alb', ['Unknown Album'])[0])
        title = sanitize_filename(audio.get('\xa9nam', ['Unknown Title'])[0])
    else:
        print(f"Skipping unsupported file type: {filepath.suffix}")
        continue

    print(filepath)
    print(f"Artist: {artist}")
    print(f"Album: {album}")
    print(f"Title: {title}")

    song_dest_dir = Path(dest_dir) / artist / album
    song_dest_dir.mkdir(parents=True, exist_ok=True)

    extension = filepath.suffix
    new_filename = title + extension
    dest_file = song_dest_dir / new_filename
    filepath.rename(dest_file)

