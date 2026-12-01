"""
bulk_resize.py
--------------
Resize every image in a folder to a chosen maximum width (height auto-scales),
saving the results into a "resized" subfolder. Original files are untouched.

Requires Pillow, which is already installed under `py`.
"""

from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Install Pillow: py -m pip install Pillow")
    raise SystemExit(1)

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".gif", ".tiff"}


def resize_images():
    print("=== Bulk Image Resizer ===")
    folder = Path(input("Enter folder path: ").strip().strip('"')).expanduser()
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    try:
        max_width = int(input("Max width in pixels (height auto-scales): ").strip())
    except ValueError:
        print("Invalid number.")
        return

    out_dir = folder / "resized"
    out_dir.mkdir(exist_ok=True)

    count = 0
    for file in folder.iterdir():
        if not file.is_file() or file.suffix.lower() not in IMAGE_EXTS:
            continue
        try:
            with Image.open(file) as img:
                if img.width <= max_width:
                    continue
                new_height = round(img.height * (max_width / img.width))
                img = img.resize((max_width, new_height), Image.LANCZOS)
                img.save(out_dir / file.name)
                print(f"Resized: {file.name} -> {max_width}px wide")
                count += 1
        except Exception as e:
            print(f"Skipped {file.name}: {e}")

    print(f"\nDone. Resized {count} image(s) into '{out_dir}'.")


if __name__ == "__main__":
    resize_images()
