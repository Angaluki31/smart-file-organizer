# Smart File Organizer

A command-line Python application that automatically organizes files into categorized folders based on their file extensions.

## Features

- Automatically categorizes files by extension
- Creates destination folders when needed
- Preview mode before making changes
- Optional file movement using the --apply argument
- Recursive directory scanning
- Prevents overwriting files with duplicate names
- Logs file operations and errors
- Supports custom folder paths

## Technologies Used

- Python 
- pathlib
- shutil
- argparse
- logging

## Installation

1. Clone the repository:

```bash
git clone
gitthub.com/Angaluki31/smart-file-organizer.git
```

2. Navigate into the project directory:

```bash
cd smart-file-organizer
```

3. Make sure Python is installed

- No external Python packages are required

## Usage

### Preview Mode

- Preview how files will be organized without moving them:

```bash
python organizer.py "path/to/folder"
```

### Apply Changes

- Move files into their categorized folders:

```bash
python organizer.py "path/to/folder" --apply
```

### Recursive Organization

- Include files inside subdirectories:

```bash
python organizer.py "path/to/folder" --recursive --apply
```

## File Categories

| Category | Examples |
|----------|----------|
| Images   | JPG,PNG,GIF,WEBP |
| Documents | PDF,DOCX,TXT,XLSX |
| Videos | MP4,MKV,MOV |
| Audio | MP3,WAV,FLAC |
| Archives | ZIP,RAR,7Z |
| Code | PY,JS,HTML,CSS |
| Others | Unrecognized extensions |

## Learning Objectives

This project demonstrates practical Python programming concepts, including:

- Functions and modular programming
- Dictionaries and lists
- File and directory handling
- Command-line argument parsing
- Exception handling
- Logging
- Working with the filesystem

## Future Improvements

- Add a graphical user interface
- Support custom file categories
- Add a configuration file
- Allow users to undo file movements
- Generate an organization summary report

## Author

Brian Angaluki

## License

This project is available for educational and personal use.