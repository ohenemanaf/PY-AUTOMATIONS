import time
import webbrowser

DEFAULT_MINUTES = 25
BREAK_MINUTES = 5
MUSIC_URL = "https://open.spotify.com/playlist/37i9dQZF1DX5trt9i14X7j"

def start_focus():
    print(f"=== Starting Focus Session ({DEFAULT_MINUTES} minutes) ===")
    print("Opening focus music...")
    webbrowser.open(MUSIC_URL)
    
    seconds = DEFAULT_MINUTES * 60
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
        
    print("\n\nFocus session complete! Time for a break.")
    print(f"=== Starting Break ({BREAK_MINUTES} minutes) ===")
    
    seconds = BREAK_MINUTES * 60
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
        
    print("\n\nBreak over. Back to work!")

if __name__ == "__main__":
    try:
        start_focus()
    except KeyboardInterrupt:
        print("\nFocus timer cancelled.")
    finally:
        input("\nPress Enter to exit...")
