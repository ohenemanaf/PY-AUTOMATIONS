import time
from datetime import datetime
from pathlib import Path
try:
    import pyperclip
except ImportError:
    print("Install pyperclip: pip install pyperclip")
    exit(1)

LOG_FILE = Path(__file__).resolve().parent / "clipboard_code_log.md"

def is_code(text):
    if not text: return False
    code_indicators = ["def ", "class ", "import ", "const ", "let ", "var ", "function", "<div>", "<?php"]
    return any(ind in text for ind in code_indicators)

def monitor_clipboard():
    print("=== Clipboard AI Monitor ===")
    print("Watching clipboard for code snippets...")
    print(f"Snippets will be saved to: {LOG_FILE.absolute()}")
    
    last_text = pyperclip.paste()
    
    try:
        while True:
            time.sleep(1)
            current_text = pyperclip.paste()
            if current_text != last_text:
                last_text = current_text
                if is_code(current_text):
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] Code detected! Saving to log.")
                    with open(LOG_FILE, "a", encoding="utf-8") as f:
                        f.write(f"\n\n### Extracted at {datetime.now()}\n```\n{current_text}\n```\n")
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__":
    monitor_clipboard()
