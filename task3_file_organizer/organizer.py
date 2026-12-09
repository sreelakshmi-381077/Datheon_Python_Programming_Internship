#!/usr/bin/env python3
"""
Automated File Organizer & Cleanup Utility

Sorts files in a directory into category folders based on file extensions.
Folders are not moved. Existing files are never overwritten: a numbered
suffix is added when a destination filename already exists.

Usage:
    python organizer.py "C:/Users/YourName/Downloads"
    python organizer.py "C:/Users/YourName/Downloads" --dry-run
"""

import argparse
import logging
import shutil
import sys
from pathlib import Path


# File extensions are matched without regard to letter case.
EXTENSION_CATEGORIES = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".odt": "Documents",
    ".rtf": "Documents",
    ".txt": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".csv": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".tif": "Images",
    ".tiff": "Images",
    ".webp": "Images",
    ".svg": "Images",
    ".heic": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",
    ".webm": "Videos",
    ".m4v": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".bz2": "Archives",
    ".xz": "Archives",

    # Source code and development files
    ".py": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code",
    ".h": "Code",
    ".cs": "Code",
    ".js": "Code",
    ".ts": "Code",
    ".html": "Code",
    ".css": "Code",
    ".php": "Code",
    ".rb": "Code",
    ".go": "Code",
    ".rs": "Code",
    ".sql": "Code",
    ".json": "Code",
    ".xml": "Code",
    ".yaml": "Code",
    ".yml": "Code",
    ".sh": "Code",
    ".bat": "Code",
    ".ps1": "Code",
}


def configure_logging(log_path: Path) -> None:
    """Write an execution log and show the same messages in the terminal."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
    )


def unique_destination(destination: Path) -> Path:
    """Return a free filename, adding _1, _2, etc. if necessary."""
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        candidate = destination.with_name(f"{stem}_{counter}{suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize_directory(directory: Path, dry_run: bool = False) -> dict:
    """Organize files directly inside directory and return a result summary."""
    counts = {
        "scanned": 0,
        "moved": 0,
        "skipped": 0,
        "errors": 0,
    }

    log_path = directory / "organizer.log"
    configure_logging(log_path)

    logging.info("Starting file organization in: %s", directory)
    if dry_run:
        logging.info("DRY-RUN mode: no files will be moved and no folders created.")

    try:
        entries = list(directory.iterdir())
    except PermissionError:
        logging.exception("Permission denied while reading directory: %s", directory)
        counts["errors"] += 1
        return counts
    except OSError:
        logging.exception("Could not read directory: %s", directory)
        counts["errors"] += 1
        return counts

    for source in entries:
        # Only organize files; leave subdirectories and this script's log alone.
        if not source.is_file() or source.name == log_path.name:
            continue

        counts["scanned"] += 1
        category = EXTENSION_CATEGORIES.get(source.suffix.lower(), "Others")
        category_folder = directory / category
        destination = unique_destination(category_folder / source.name)

        try:
            if dry_run:
                logging.info("[DRY RUN] %s -> %s", source.name, destination)
            else:
                category_folder.mkdir(exist_ok=True)
                shutil.move(str(source), str(destination))
                logging.info("Moved: %s -> %s", source.name, destination)
            counts["moved"] += 1

        except PermissionError:
            counts["errors"] += 1
            logging.exception("Permission denied; could not move: %s", source.name)
        except shutil.Error:
            counts["errors"] += 1
            logging.exception("File move failed for: %s", source.name)
        except OSError:
            counts["errors"] += 1
            logging.exception("Operating-system error while moving: %s", source.name)

    counts["skipped"] = counts["scanned"] - counts["moved"] - counts["errors"]

    logging.info("========== EXECUTION SUMMARY ==========")
    logging.info("Files scanned : %d", counts["scanned"])
    logging.info("Files moved   : %d", counts["moved"])
    logging.info("Files skipped : %d", counts["skipped"])
    logging.info("Errors        : %d", counts["errors"])
    logging.info("Log file      : %s", log_path)
    logging.info("=======================================")

    return counts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Automatically sort files into Documents, Images, Videos, "
                    "Archives, Code, and Others folders."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=str(Path.home() / "Downloads"),
        help="Folder to organize (default: your Downloads folder).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without changing anything.",
    )
    args = parser.parse_args()

    target = Path(args.directory).expanduser()

    if not target.exists():
        print(f"Error: directory does not exist: {target}")
        return 1
    if not target.is_dir():
        print(f"Error: path is not a directory: {target}")
        return 1

    results = organize_directory(target, dry_run=args.dry_run)
    return 1 if results["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
