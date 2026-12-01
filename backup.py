"""
backup.py
---------
One-shot backup of a folder into a timestamped zip file.

Prompts you for a folder, then creates a dated .zip snapshot so you always
have a point-in-time copy to roll back to. Only standard-library modules are
used, so nothing extra needs to be installed.
"""

import shutil
from datetime import datetime
from pathlib import Path


def backup():
    print("=== Folder Backup ===")
    source = input("Enter folder path to back up: ").strip().strip('"')
    if not source:
        print("No path given.")
        return

    src = Path(source).expanduser()
    if not src.is_dir():
        print(f"Folder not found: {src}")
        return

    dest_dir = src.parent / "backups"
    dest_dir.mkdir(exist_ok=True)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive = dest_dir / f"{src.name}_{stamp}.zip"

    print(f"\nBacking up {src} ...")
    shutil.make_archive(str(archive.with_suffix("")), "zip", src)
    print(f"Saved to: {archive}")
    print("Done!")


if __name__ == "__main__":
    backup()
