# iPod Song Organizer
This script will organize messy extracted iPod files into an Artist/Album/Song.mp3 folder structure. This structure is
fit for use on a [Jellyfin](https://jellyfin.org/) media server.

# How to use
## Requirements
* Python
* [Mutagen](https://mutagen.readthedocs.io/en/latest/index.html)

## Setup
1. Open Finder Settings and under "Show these items in the desktop" check the "External disks" and "CDs, DVDs, and
iPods" checkboxes
2. Connect iPod Classic, Nano, Shuffle, etc to your computer
3. Open the iPod entry that appears in the left sidebar in Finder (the entry with the iPod icon)
4. Uncheck the "Automatically sync when this iPod is connected" checkbox
5. Check the "Manually manage music, movies and TV shows" and "Enable disk use" checkboxes
6. Open the other iPod listing in the left sidebar, with the hard-drive icon
7. Press Command + Shift + Period (.) to reveal hidden files
8. Your music files are stored in `iPod_Control/Music/`, in a bunch of directories with name `FXX`. Copy these files
somewhere onto your computer

The instructions above are essentially the same as in [this video](https://www.youtube.com/watch?v=rzKH3CM2U2U), but
with a few starter steps to setup your iPod connection. I freaked out when I saw the "Synchronizing..." screen and icon
on my iPod; following those first 5 steps helped put my mind at ease.

## Organizing your music
For each directory containing music files, run the following command:
* Example assumes you are in the project directory, specify project path before `main.py` if not)
* Obviously, replace the placeholder directory names and log file with your own
* The script may work with older versions of Python, although I have not tested it myself—try it at your own risk, and
do a dry run before committing!
```
python3 main.py path/to/source/directory path/to/destination/directory (--log-file=path/to/log/file) (--dry-run)
```
* Your files will be _moved, not copied_ from the source directory to the destination
* Destination directory and log file will be created if they do not exist
* Logs will appear in the console and log file, if specified
* Dry run option will describe the changes to be made without actually moving the files
* Any warnings will appear in the console. **It is likely you will have to manually handle some files** with incomplete
metadata, or where a song by the same artist, in the same album, and with the same title already exists
