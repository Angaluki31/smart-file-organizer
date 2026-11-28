
import argparse
import logging
import shutil
from pathlib import Path

# File extensions and their categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"],
}

def setup_logging():
    """Configure logging to record file operations."""

    logging.basicConfig(
        filename="organizer.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

def get_category(file_path):
    """Return the category of a file based on its extension."""

    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"

def get_unique_destination(destination):
    """Avoid overwriting a file with the same name."""

    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_destination = destination.with_name(new_name)

        if not new_destination.exists():
            return new_destination

        counter += 1

def organize_files(source, apply_changes, recursive=False):
    """Organize files inside the selected directory."""

    if not source.exists():
        print("Error: The folder does not exist.")
        return

    if not source.is_dir():
        print("Error: The selected path is not a folder.")
        return

    if recursive:
        files = source.rglob("*")
    else:
        files = source.iterdir()

    files = [
        file for file in files
        if file.is_file()
    ]

    moved_count = 0
    skipped_count = 0

    for file_path in files:
        category = get_category(file_path)

        destination_folder = source / category
        destination = destination_folder / file_path.name

        # Avoid organizing files already inside category folders
        if file_path.parent == destination_folder:
            skipped_count += 1
            continue

        destination = get_unique_destination(destination)

        print(
            f"{file_path.name} -> "
            f"{category}/{destination.name}"
        )

        if apply_changes:
            try:
                destination_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                shutil.move(
                    str(file_path),
                    str(destination)
                )

                logging.info(
                    "Moved %s to %s",
                    file_path,
                    destination
                )

                moved_count += 1

            except OSError as error:
                print(f"Could not move {file_path}: {error}")

                logging.error(
                    "Failed to move %s: %s",
                    file_path,
                    error
                )

    print("\nOrganization complete!")

    if apply_changes:
        print(f"Files moved: {moved_count}")
    else:
        print("Preview mode: No files were moved.")
        print("Use --apply to organize the files.")

    print(f"Files skipped: {skipped_count}")

def main():
    parser = argparse.ArgumentParser(
        description="Smart File Organizer"
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to organize"
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move the files"
    )

    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Include files inside subfolders"
    )

    args = parser.parse_args()

    setup_logging()

    source = Path(args.folder).expanduser()

    organize_files(
        source,
        args.apply,
        args.recursive
    )

if __name__ == "__main__":
    main()