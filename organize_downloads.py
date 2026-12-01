import os
import shutil
import time
from pathlib import Path
from datetime import datetime

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    WATCHDOG_AVAILABLE = True
except ImportError:
    WATCHDOG_AVAILABLE = False
    print("Warning: watchdog package is not installed. Real-time folder monitoring will not work.")
    print("Install it with: pip install watchdog")

DOWNLOADS_DIR = Path(os.path.expanduser("~")) / "Downloads"

SORT_RULES = {
    "PDFs":            [".pdf"],
    "Images":          [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".ico"],
    "Videos":          [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Music":           [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Archives":        [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Documents":       [".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt", ".txt", ".odt"],
    "Python_Projects": [".py", ".ipynb", ".pyw"],
    "Executables":     [".exe", ".msi", ".bat", ".cmd", ".sh"],
    "Datasets":        [".csv", ".json", ".xml", ".sql", ".db"],
}

def get_destination(filename: str, base_dir: Path) -> Path | None:
    ext = Path(filename).suffix.lower()
    for folder, extensions in SORT_RULES.items():
        if ext in extensions:
            dest = base_dir / folder
            dest.mkdir(parents=True, exist_ok=True)
            return dest
    return None

def sort_file(filepath: Path):
    if not filepath.exists(): return
    if filepath.suffix.lower() in (".crdownload", ".tmp", ".part"): return
    if filepath.parent != DOWNLOADS_DIR: return

    dest_dir = get_destination(filepath.name, DOWNLOADS_DIR)
    if dest_dir is None: return

    dest_path = dest_dir / filepath.name
    if dest_path.exists():
        stem = filepath.stem
        ext = filepath.suffix
        stamp = datetime.now().strftime("%H%M%S")
        dest_path = dest_dir / f"{stem}_{stamp}{ext}"

    try:
        shutil.move(str(filepath), str(dest_path))
        print(f"📁 Sorted: {filepath.name} → {dest_dir.name}/")
    except PermissionError:
        # Ignore permission errors, file is likely still downloading/locked
        pass
    except Exception as e:
        print(f"[ERROR] Could not move {filepath.name}: {e}")

class DownloadEventHandler(FileSystemEventHandler if WATCHDOG_AVAILABLE else object):
    def on_created(self, event):
        if event.is_directory: return
        filepath = Path(event.src_path)
        time.sleep(1.5)
        sort_file(filepath)

def organize_existing():
    print(f"Scanning {DOWNLOADS_DIR} for existing files...")
    if not DOWNLOADS_DIR.exists(): return
    count = 0
    for filepath in DOWNLOADS_DIR.iterdir():
        if filepath.is_dir(): continue
        if get_destination(filepath.name, DOWNLOADS_DIR):
            sort_file(filepath)
            count += 1
    if count == 0: print("Downloads folder is already organized.")
    else: print(f"Finished organizing {count} files.")

def start_watching():
    if not WATCHDOG_AVAILABLE: return
    print(f"Starting real-time watcher on {DOWNLOADS_DIR}...")
    handler = DownloadEventHandler()
    observer = Observer()
    observer.schedule(handler, str(DOWNLOADS_DIR), recursive=False)
    observer.start()
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping watcher...")
        observer.stop()
    observer.join()

if __name__ == "__main__":
    print("=== Downloads Organizer ===")
    print("1. Organize existing files")
    print("2. Start real-time folder monitoring")
    print("3. Do both")
    choice = input("\nSelect an option (1/2/3): ").strip()
    if choice in ['1', '3']: organize_existing()
    if choice in ['2', '3']: start_watching()
