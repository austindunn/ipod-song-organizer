import pathlib
from mutagen import File
import os
import sys

args = sys.argv
targetDir = args[1]
if not os.path.isdir(args[1]):
    raise Exception(args[1] + ' is not a valid directory')

for file in os.listdir(targetDir):
    audio = File(targetDir + '/' + file)
    for key, value in audio.items():
        if key in ['TALB', 'TPE1', 'TIT2']:
            print(f"{key}: {value}")

    artist = audio.get('Authors', ['Unknown Artist'])[0]
    album = audio.get('Album', ['Unknown Album'])[0]
    title = audio.get('Title', ['Unknown Title'])[0]


