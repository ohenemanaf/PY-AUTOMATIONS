import os
import subprocess
import webbrowser
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


# ============================================================
# MICRO-LEARNING MENTOR STUDIO
# ============================================================

APP_NAME = "Micro-Learning Mentor Studio"


# ============================================================
# WEB APPS
# ============================================================

CHATGPT_URL = "https://chatgpt.com/"
GEMINI_URL = "https://gemini.google.com/"
DEEPSEEK_URL = "https://chat.deepseek.com/"

YOUTUBE_URL = "https://studio.youtube.com/"
TIKTOK_URL = "https://www.tiktok.com/"


# ============================================================
# APPLICATION PATHS
# ============================================================

VSCODE_PATH = os.path.expandvars(
    r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"
)

OBS_PATH = r"C:\Program Files\obs-studio\bin\64bit\obs64.exe"

CAPCUT_PATH = r"C:\Program Files\CapCut\CapCut.exe"

# IMPORTANT:
# Change this if your Affinity installation uses another path.
AFFINITY_PATH = r"C:\Program Files\Affinity\Affinity.exe"


# ============================================================
# CREATOR FOLDERS
# ============================================================

CREATOR_FOLDER = Path.home() / "MicroLearningMentor"

PYTHON_FOLDER = CREATOR_FOLDER / "Python"
VIDEO_FOLDER = CREATOR_FOLDER / "Videos"
SCRIPT_FOLDER = CREATOR_FOLDER / "Scripts"
ASSETS_FOLDER = CREATOR_FOLDER / "Assets"
EXPORT_FOLDER = CREATOR_FOLDER / "Exports"

RAW_FOLDER = VIDEO_FOLDER / "Raw"
EDITED_FOLDER = VIDEO_FOLDER / "Edited"
FINAL_FOLDER = VIDEO_FOLDER / "Final"


# ============================================================
# CREATE FOLDER SYSTEM
# ============================================================

folders = [
    CREATOR_FOLDER,
    PYTHON_FOLDER,
    VIDEO_FOLDER,
    SCRIPT_FOLDER,
    ASSETS_FOLDER,
    EXPORT_FOLDER,
    RAW_FOLDER,
    EDITED_FOLDER,
    FINAL_FOLDER,
]

for folder in folders:
    folder.mkdir(parents=True, exist_ok=True)


# ============================================================
# FUNCTIONS
# ============================================================

def open_url(url):
    """Open website."""
    webbrowser.open(url)


def open_program(path):
    """Open Windows application if available."""
    if os.path.exists(path):
        subprocess.Popen([path])


def open_folder(path):
    """Open Windows folder."""
    os.startfile(str(path))


def create_shortcut():
    """
    Create a desktop shortcut to this .pyw file.

    Uses Windows Script Host through PowerShell.
    """

    try:
        desktop = Path.home() / "Desktop"

        script_path = Path(__file__).resolve()

        shortcut_path = desktop / f"{APP_NAME}.lnk"

        # Escape single quotes for PowerShell
        target = str(script_path).replace("'", "''")
        shortcut = str(shortcut_path).replace("'", "''")

        powershell_command = f"""
        $WshShell = New-Object -ComObject WScript.Shell;
        $Shortcut = $WshShell.CreateShortcut('{shortcut}');
        $Shortcut.TargetPath = '{target}';
        $Shortcut.WorkingDirectory = '{script_path.parent}';
        $Shortcut.IconLocation = 'shell32.dll,220';
        $Shortcut.Save();
        """

        subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-Command",
                powershell_command,
            ],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

    except Exception:
        pass


def launch_workspace():

    # -----------------------------
    # AI
    # -----------------------------

    open_url(CHATGPT_URL)
    open_url(GEMINI_URL)
    open_url(DEEPSEEK_URL)

    # -----------------------------
    # DEVELOPMENT
    # -----------------------------

    open_program(VSCODE_PATH)

    # -----------------------------
    # RECORDING
    # -----------------------------

    open_program(OBS_PATH)

    # -----------------------------
    # EDITING
    # -----------------------------

    open_program(CAPCUT_PATH)
    open_program(AFFINITY_PATH)

    # -----------------------------
    # FOLDERS
    # -----------------------------

    open_folder(CREATOR_FOLDER)
    open_folder(PYTHON_FOLDER)
    open_folder(SCRIPT_FOLDER)
    open_folder(VIDEO_FOLDER)

    # -----------------------------
    # PUBLISHING
    # -----------------------------

    open_url(YOUTUBE_URL)
    open_url(TIKTOK_URL)


# ============================================================
# SIMPLE GUI
# ============================================================

root = tk.Tk()

root.title(APP_NAME)

root.geometry("430x300")

root.resizable(False, False)

root.configure(bg="#111111")


# -----------------------------
# TITLE
# -----------------------------

title = tk.Label(
    root,
    text="MICRO-LEARNING\nMENTOR STUDIO",
    font=("Segoe UI", 22, "bold"),
    fg="white",
    bg="#111111",
)

title.pack(pady=(25, 10))


# -----------------------------
# SUBTITLE
# -----------------------------

subtitle = tk.Label(
    root,
    text="Your complete coding content workspace",
    font=("Segoe UI", 10),
    fg="#aaaaaa",
    bg="#111111",
)

subtitle.pack(pady=(0, 25))


# -----------------------------
# LAUNCH BUTTON
# -----------------------------

launch_button = tk.Button(
    root,
    text="🚀  LAUNCH WORKSPACE",
    font=("Segoe UI", 12, "bold"),
    fg="white",
    bg="#222222",
    activebackground="#333333",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=12,
    command=launch_workspace,
)

launch_button.pack(pady=10)


# -----------------------------
# OPEN PROJECT FOLDER
# -----------------------------

folder_button = tk.Button(
    root,
    text="📁  OPEN CREATOR FOLDER",
    font=("Segoe UI", 10),
    fg="white",
    bg="#1b1b1b",
    activebackground="#292929",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    command=lambda: open_folder(CREATOR_FOLDER),
)

folder_button.pack(pady=5)


# -----------------------------
# STATUS
# -----------------------------

status = tk.Label(
    root,
    text="Ready to create.",
    font=("Segoe UI", 9),
    fg="#777777",
    bg="#111111",
)

status.pack(pady=20)


# ============================================================
# CREATE DESKTOP SHORTCUT
# ============================================================

create_shortcut()


# ============================================================
# START
# ============================================================

root.mainloop()
