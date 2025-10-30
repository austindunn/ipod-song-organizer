from pathlib import Path
from mutagen import File
import os
import sys

args = sys.argv
sourceDir = args[1]
destDir = args[2]

if not os.path.isdir(sourceDir):
    raise Exception('Argument #1: ' + sourceDir + ' is not a valid directory')

for file in os.listdir(sourceDir):
    filepath = Path(file)
    audio = File(sourceDir + '/' + file)

    if filepath.suffix.lower() == '.mp3':
        artist = audio.get('TPE1', ['Unknown Artist'])[0]
        album = audio.get('TALB', ['Unknown Album'])[0]
        title = audio.get('TIT2', ['Unknown Title'])[0]
    elif filepath.suffix.lower() in ['.m4a', '.m4p']:
        artist = audio.get('\xa9ART', ['Unknown Artist'])[0]
        album = audio.get('\xa9alb', ['Unknown Album'])[0]
        title = audio.get('\xa9nam', ['Unknown Title'])[0]
    else:
        print(f"Skipping unsupported file type: {filepath.suffix}")
        continue

    print(filepath)
    print(f"Artist: {artist}")
    print(f"Album: {album}")
    print(f"Title: {title}")




