# Python automations

Small Python scripts that save a few clicks every day.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/platform-Windows-0078D4?logo=windows&logoColor=white)

## How to run

- `.pyw` files run silently (no console window).
- `.py` files run in a console.
- Everything is wired together through `Automation_Hub.pyw`, which shows a
  control panel with a button for each tool. Run the hub, or double-click any
  script directly.

> ⚠️ These scripts use the packages installed under Python 3.13 (`py`).
> Run them with `py` / `pyw`, not `python` / `pythonw`.

## The tools

| Script | Type | What it does |
|--------|------|--------------|
| `Automation_Hub.pyw` | GUI | Central control panel that launches every other tool. |
| `MicroLearningMentor.pyw` | GUI | Opens the full content-creation workspace (AI chats, VS Code, OBS, CapCut, Affinity, folders, YouTube/TikTok). |
| `dev_mode_angela.pyw` | Launcher | Opens ChatGPT, Gemini, DeepSeek, YouTube, GitHub, Udemy, and VS Code. |
| `scrcpy_launcher.pyw` | GUI | Launches `scrcpy` (Android screen mirroring) with selectable options. |
| `battery_check.pyw` | Utility | Shows the laptop battery cycle count in a pop-up. |
| `organize_downloads.py` | CLI | Sorts the Downloads folder by file type; can also watch for new files in real time. |
| `security_trap.py` | Utility | Captures sharp "intruder" photos from the webcam and hides them in a log folder. |
| `capture_text.py` | CLI | Screenshots the screen and extracts text via OCR. |
| `clipboard_ai.py` | CLI | Watches the clipboard and saves code snippets to a Markdown log. |
| `git_auto.py` | CLI | Interactive git status / commit / push helper. |
| `clean_cache.py` | CLI | Deletes `__pycache__` and other cache folders from a project directory. |
| `focus.py` | CLI | Pomodoro focus timer (25 min work / 5 min break) that opens focus music. |
| `launch_project.py` | CLI | Opens a configured project in VS Code and its dev URL in the browser. |
| `study.py` | CLI | Opens a course folder and study resources for a chosen subject. |
| `backup.py` | CLI | Zips a chosen folder into a timestamped backup. |
| `bulk_resize.py` | CLI | Resizes every image in a folder to a chosen width. |
| `duplicate_finder.py` | CLI | Finds duplicate files by content hash and can delete the extra copies. |

## Install dependencies

A few tools need extra packages:

```powershell
py -m pip install watchdog pyperclip pyautogui pytesseract
```

(`cv2`, `numpy`, `Pillow`, and `customtkinter` are already installed under `py`.)

## Run a script from a desktop shortcut

1. Right-click the desktop and choose **New → Shortcut**.
2. For the location, enter `pyw "C:\path\to\py-automations\battery_check.pyw"` (use `py` instead of `pyw` for console scripts).
3. Give the shortcut a name. Double-click it whenever you want to check.
