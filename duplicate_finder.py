"""
duplicate_finder.py
-------------------
Scans a folder and finds duplicate files (same content, different names) by
comparing their MD5 hashes. Reports duplicates and optionally deletes the
extra copies. Only standard-library modules are used.
"""

import hashlib
from collections import defaultdict
from pathlib import Path


def file_hash(path: Path, chunk_size: int = 8192) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)
    return h.hexdigest()


def find_duplicates():
    print("=== Duplicate Finder ===")
    folder = Path(input("Enter folder path: ").strip().strip('"')).expanduser()
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    print("Scanning files and hashing content (this can take a while)...")
    groups = defaultdict(list)
    for file in folder.rglob("*"):
        if file.is_file():
            try:
                groups[file_hash(file)].append(file)
            except OSError as e:
                print(f"Skipped {file}: {e}")

    duplicates = {h: paths for h, paths in groups.items() if len(paths) > 1}
    if not duplicates:
        print("No duplicates found.")
        return

    print(f"\nFound {len(duplicates)} group(s) of duplicates:\n")
    for paths in duplicates.values():
        for p in paths:
            print(f"  - {p}")
        print()

    choice = input("Delete all but the first copy in each group? (y/n): ").strip().lower()
    if choice != "y":
        print("Nothing deleted.")
        return

    removed = 0
    for paths in duplicates.values():
        for dup in paths[1:]:
            try:
                dup.unlink()
                print(f"Deleted: {dup}")
                removed += 1
            except OSError as e:
                print(f"Could not delete {dup}: {e}")

    print(f"\nDone. Deleted {removed} duplicate file(s).")


if __name__ == "__main__":
    find_duplicates()
