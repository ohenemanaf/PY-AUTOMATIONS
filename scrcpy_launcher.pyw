import subprocess
import tkinter as tk
from tkinter import ttk, messagebox


class ScrcpyLauncher:

    def __init__(self, root):
        self.root = root
        self.root.title("scrcpy Automation Launcher")
        self.root.geometry("420x460")
        self.root.resizable(False, False)

        # Connection type variable ("usb" or "tcp")
        self.conn_type = tk.StringVar(value="tcp")

        # Feature flags
        self.var_screen_off = tk.BooleanVar(value=True)  # -S
        self.var_no_audio = tk.BooleanVar(value=True)  # --no-audio
        self.var_stay_awake = tk.BooleanVar(value=False)  # --stay-awake
        self.var_always_top = tk.BooleanVar(value=False)  # --always-on-top

        self.build_ui()

    def build_ui(self):
        # Header
        header = ttk.Label(
            self.root, text="scrcpy Quick Launcher", font=("Segoe UI", 14, "bold")
        )
        header.pack(pady=(15, 10))

        # 1. Connection Type Section
        conn_frame = ttk.LabelFrame(
            self.root, text=" Connection Mode ", padding=10
        )
        conn_frame.pack(fill="x", padx=20, pady=5)

        ttk.Radiobutton(
            conn_frame,
            text="Wired Connection (USB / -d)",
            value="usb",
            variable=self.conn_type,
        ).pack(anchor="w", pady=2)
        ttk.Radiobutton(
            conn_frame,
            text="Wireless Connection (TCP/IP / -e)",
            value="tcp",
            variable=self.conn_type,
        ).pack(anchor="w", pady=2)

        # 2. Options & Flags Section
        opts_frame = ttk.LabelFrame(
            self.root, text=" Display & Audio Settings ", padding=10
        )
        opts_frame.pack(fill="x", padx=20, pady=10)

        ttk.Checkbutton(
            opts_frame, text="Turn Screen Off (-S)", variable=self.var_screen_off
        ).pack(anchor="w", pady=3)
        ttk.Checkbutton(
            opts_frame,
            text="Disable Audio (--no-audio)",
            variable=self.var_no_audio,
        ).pack(anchor="w", pady=3)
        ttk.Checkbutton(
            opts_frame,
            text="Keep Device Awake (--stay-awake)",
            variable=self.var_stay_awake,
        ).pack(anchor="w", pady=3)
        ttk.Checkbutton(
            opts_frame,
            text="Always on Top (--always-on-top)",
            variable=self.var_always_top,
        ).pack(anchor="w", pady=3)

        # 3. Action Buttons
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", padx=20, pady=15)

        btn_default = ttk.Button(
            btn_frame,
            text="⚡ Quick Run (Default)",
            command=self.run_defaults,
        )
        btn_default.pack(side="left", fill="x", expand=True, padx=(0, 5))

        btn_custom = ttk.Button(
            btn_frame,
            text="▶ Run Selected Options",
            command=self.run_custom,
        )
        btn_custom.pack(side="right", fill="x", expand=True, padx=(5, 0))

    def launch_scrcpy(self, cmd_args):
        try:
            # Executes the command asynchronously without locking the UI
            subprocess.Popen(cmd_args)
            self.root.destroy()  # Close GUI upon launch
        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "scrcpy was not found in PATH.\nEnsure scrcpy is installed and added to environment variables.",
            )

    def run_defaults(self):
        # Default run: scrcpy -e --no-audio -S
        cmd = ["scrcpy", "-e", "--no-audio", "-S"]
        self.launch_scrcpy(cmd)

    def run_custom(self):
        cmd = ["scrcpy"]

        # Add connection target flag
        if self.conn_type.get() == "usb":
            cmd.append("-d")
        else:
            cmd.append("-e")

        # Add toggle flags
        if self.var_screen_off.get():
            cmd.append("-S")
        if self.var_no_audio.get():
            cmd.append("--no-audio")
        if self.var_stay_awake.get():
            cmd.append("--stay-awake")
        if self.var_always_top.get():
            cmd.append("--always-on-top")

        self.launch_scrcpy(cmd)


if __name__ == "__main__":
    root = tk.Tk()
    app = ScrcpyLauncher(root)
    root.mainloop()