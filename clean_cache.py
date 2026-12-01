import os
import shutil

DEV_DIR = "D:/python"

def clean_system():
    print(f"=== Cleaning Workspace: {DEV_DIR} ===")
    if not os.path.exists(DEV_DIR):
        print(f"Directory {DEV_DIR} not found.")
        return

    bytes_freed = 0
    folders_removed = 0
    
    for root, dirs, files in os.walk(DEV_DIR):
        for d in dirs:
            if d in ("__pycache__", ".pytest_cache", ".ruff_cache"):
                dir_path = os.path.join(root, d)
                try:
                    size = sum(os.path.getsize(os.path.join(dp, f)) for dp, dn, filenames in os.walk(dir_path) for f in filenames)
                    shutil.rmtree(dir_path)
                    bytes_freed += size
                    folders_removed += 1
                    print(f"Deleted: {dir_path}")
                except Exception as e:
                    print(f"Error deleting {dir_path}: {e}")

    mb = bytes_freed / (1024 * 1024)
    print(f"\nWorkspace clean complete! Removed {folders_removed} cache folders, freed {mb:.2f} MB.")

if __name__ == "__main__":
    clean_system()
