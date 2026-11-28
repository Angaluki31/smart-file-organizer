# Smart File Organizer

A Python file management application that organizesfiles into categorized folders based on their extensions. The project includes both a command-line interface (CLI) and a graphical user interface (GUI) built with Tkinter.

## Features

### Desktop GUI

- Modern dark-themed interface
- Folder selection using a file browser
- Preview files before organizing 
- Dashboard showing file statistics
- Search and filter files
- Progress bar during file organization
- Confirmation before moving files
- Duplicate filename protection

### Command-Line Interface

- Organize files using terminal commands
- Preview mode before making changes
- Option recursive file scanning
- Logging of file operations

## Technologies Used

- Python 
- Tkinter
- pathlib
- shutil
- argparse
- logging

## Requirements

- Python 3.10 or newer recommended
- Tkinter
- Git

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

## Running the GUI 

- Start the desktop application:

```bash
python gui.py
```

### How to use the GUI

1. Click `Choose Folder`.
2. Select the folder you want to organize.
3. Click `Preview Files`.
4. Review the files and their categories.
5. Use the search box to filter the preview.
6. Click `Organize Files`.
7. Confirm the operation.

## Running the CLI

Preview files without moving them:

```bash
python organizer.py "path/to/folder" 
```

Organize files:

```bash
python organizer.py "path/to/folder" --apply
```

Include files inside subdirectories:

```bash
python organizer.py "path/to/folder" --recursive --apply
```

## File Categories

| Category | Examples |
|----------|----------|
| Images   | JPG,PNG,GIF,WEBP,JPEG,BMP |
| Documents | PDF,DOCX,TXT,XLSX,PPT,PPTX |
| Videos | MP4,MKV,MOV,AVI |
| Audio | MP3,WAV,FLAC,AAV |
| Archives | ZIP,RAR,7Z,TAR,GZ |
| Code | PY,JS,HTML,CSS,JAVA,C,CPP |
| Others | Unrecognized extensions |

## Learning Objectives

This project demonstrates practical Python programming concepts, including:

- Object-oriented programming
- GUI development with Tkinter
- Functions and modular programming
- Dictionaries and lists
- File and directory management
- Command-line argument parsing
- Exception handling
- Logging
- Event-driven programming
- Working with the filesystem

## Future Improvements

- Add undo functionality
- Support custom file categories
- Add a configuration file
- Export organization reports
- Add drag-and-drop support
- Improve the GUI with additional themes 
- Generate an organization summary report

## Author

Brian Angaluki

## License

This project is available for educational and personal use.