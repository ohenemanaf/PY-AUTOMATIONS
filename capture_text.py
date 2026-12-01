import os
import time
from datetime import datetime
from pathlib import Path
try:
    import pyautogui
except ImportError:
    print("Install pyautogui: pip install pyautogui")
    exit(1)
try:
    import pytesseract
    from PIL import Image
    # Check tesseract paths
    for p in [r"C:\Program Files\Tesseract-OCR\tesseract.exe", r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"]:
        if os.path.exists(p):
            pytesseract.pytesseract.tesseract_cmd = p
            break
except ImportError:
    print("Install pytesseract and pillow: pip install pytesseract Pillow")
    exit(1)

SAVE_DIR = Path("D:/Screenshots")
try:
    SAVE_DIR.mkdir(parents=True, exist_ok=True)
except OSError:
    # Fall back to the user's Pictures folder if the D: drive isn't available.
    SAVE_DIR = Path.home() / "Pictures" / "Screenshots"
    SAVE_DIR.mkdir(parents=True, exist_ok=True)

def screenshot_and_read():
    print("Taking screenshot in 3 seconds...")
    time.sleep(3)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = SAVE_DIR / f"screenshot_{timestamp}.png"
    
    screenshot = pyautogui.screenshot()
    screenshot.save(str(filename))
    print(f"Screenshot saved to {filename}")
    
    print("\nExtracting text...")
    try:
        text = pytesseract.image_to_string(screenshot).strip()
        if text:
            print("\n--- Extracted Text ---")
            print(text)
            print("----------------------\n")
            try:
                import pyperclip
                pyperclip.copy(text)
                print("(Text copied to clipboard!)")
                
                # Show popup with extracted text
                import tkinter as tk
                from tkinter import messagebox
                root = tk.Tk()
                root.withdraw()
                # Make it always on top
                root.attributes('-topmost', True)
                messagebox.showinfo("Text Captured", f"Extracted Text (Copied to Clipboard):\n\n{text}", parent=root)
                root.destroy()
            except ImportError:
                pass
        else:
            print("No readable text found.")
    except Exception as e:
        print(f"OCR Error: {e}\n(Make sure Tesseract-OCR is installed on your PC)")

if __name__ == "__main__":
    screenshot_and_read()
