import os
import subprocess
import customtkinter as ctk
from tkinter import messagebox
from pathlib import Path

APP_NAME = "Automation Hub"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Configure CustomTkinter Theme
ctk.set_appearance_mode("dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

def create_shortcut():
    try:
        desktop = Path.home() / "Desktop"
        script_path = Path(__file__).resolve()
        shortcut_path = desktop / f"{APP_NAME}.lnk"
        
        target = str(script_path).replace("'", "''")
        shortcut = str(shortcut_path).replace("'", "''")
        # Create shortcut pointing directly to the script, Windows handles .pyw association
        powershell_command = f"""
        $WshShell = New-Object -ComObject WScript.Shell;
        $Shortcut = $WshShell.CreateShortcut('{shortcut}');
        $Shortcut.TargetPath = '{target}';
        $Shortcut.Arguments = '';
        $Shortcut.WorkingDirectory = '{script_path.parent}';
        $Shortcut.IconLocation = 'shell32.dll,137';
        $Shortcut.Save();
        """
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", powershell_command],
                       creationflags=subprocess.CREATE_NO_WINDOW)
    except Exception as e:
        pass

def run_silent(script_name):
    path = os.path.join(BASE_DIR, script_name)
    if os.path.exists(path):
        subprocess.Popen(["pyw", path], cwd=BASE_DIR)
    else:
        messagebox.showerror("Error", f"Could not find {script_name}")

def run_cli(script_name):
    path = os.path.join(BASE_DIR, script_name)
    if os.path.exists(path):
        subprocess.Popen(f'start cmd /k py "{path}"', shell=True, cwd=BASE_DIR)
    else:
        messagebox.showerror("Error", f"Could not find {script_name}")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("700x530")
        self.resizable(False, False)
        
        # Grid layout for main window
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        # Title Section
        self.title_label = ctk.CTkLabel(self, text="🤖 AUTOMATION HUB", font=ctk.CTkFont(family="Segoe UI", size=28, weight="bold"))
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(35, 0))
        
        self.subtitle_label = ctk.CTkLabel(self, text="Central control panel for your workflows", font=ctk.CTkFont(family="Segoe UI", size=13), text_color="gray")
        self.subtitle_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # --- Frames ---
        self.frame_launchers = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_launchers.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        self.frame_utilities = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_utilities.grid(row=1, column=1, padx=20, pady=10, sticky="nsew")

        # --- COLUMN 1: Launchers & Background Tasks ---
        self.lbl_launchers = ctk.CTkLabel(self.frame_launchers, text="🚀 LAUNCHERS", font=ctk.CTkFont(size=14, weight="bold"), text_color="#f38ba8")
        self.lbl_launchers.pack(pady=(0, 10))

        self.create_btn(self.frame_launchers, "MicroLearning Mentor", lambda: run_silent("MicroLearningMentor.pyw"))
        self.create_btn(self.frame_launchers, "Dev Mode (Angela)", lambda: run_silent("dev_mode_angela.pyw"))
        self.create_btn(self.frame_launchers, "Project Launcher", lambda: run_cli("launch_project.py"))
        self.create_btn(self.frame_launchers, "Study Environment", lambda: run_cli("study.py"))

        self.lbl_bg = ctk.CTkLabel(self.frame_launchers, text="🔄 BACKGROUND TASKS", font=ctk.CTkFont(size=14, weight="bold"), text_color="#fab387")
        self.lbl_bg.pack(pady=(20, 10))

        self.create_btn(self.frame_launchers, "Organize Downloads", lambda: run_cli("organize_downloads.py"))
        self.create_btn(self.frame_launchers, "Clipboard AI Monitor", lambda: run_cli("clipboard_ai.py"))
        self.create_btn(self.frame_launchers, "Security Trap (Snap)", lambda: run_silent("security_trap.py"))

        # --- COLUMN 2: Quick Utilities ---
        self.lbl_utils = ctk.CTkLabel(self.frame_utilities, text="⚡ QUICK UTILITIES", font=ctk.CTkFont(size=14, weight="bold"), text_color="#89b4fa")
        self.lbl_utils.pack(pady=(0, 10))

        self.create_btn(self.frame_utilities, "Capture Text (OCR)", lambda: run_silent("capture_text.py"))
        self.create_btn(self.frame_utilities, "Focus Timer", lambda: run_cli("focus.py"))
        self.create_btn(self.frame_utilities, "Git Auto Commit", lambda: run_cli("git_auto.py"))
        self.create_btn(self.frame_utilities, "Clean PyCache", lambda: run_cli("clean_cache.py"))
        self.create_btn(self.frame_utilities, "Battery Check", lambda: run_silent("battery_check.pyw"))
        self.create_btn(self.frame_utilities, "Backup Folder", lambda: run_cli("backup.py"))
        self.create_btn(self.frame_utilities, "Bulk Resize Images", lambda: run_cli("bulk_resize.py"))
        self.create_btn(self.frame_utilities, "Find Duplicates", lambda: run_cli("duplicate_finder.py"))

    def create_btn(self, parent, text, command):
        btn = ctk.CTkButton(parent, text=text, command=command, width=220, height=35, 
                            corner_radius=8, font=ctk.CTkFont(size=13, weight="bold"))
        btn.pack(pady=6)

if __name__ == "__main__":
    create_shortcut()
    app = App()
    app.mainloop()
