import subprocess
import tkinter as tk
from tkinter import messagebox
import re
import os
import ctypes

# Enable high-DPI awareness for crisp fonts on high-res displays
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

def get_battery_cycle_count():
    try:
        # Attempt 1: Query WMI via PowerShell for direct cycle count
        cmd = "powershell -Command \"(Get-WmiObject -Namespace 'root\\wmi' -Class MSBatteryClass).CycleCount\""
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        cycle_count = result.stdout.strip()
        
        if cycle_count.isdigit():
            return int(cycle_count)
            
        # Attempt 2: Fallback to powercfg XML report if WMI is restricted
        report_path = os.path.expanduser("~/batteryreport.xml")
        subprocess.run(f"powercfg /batteryreport /XML /OUTPUT \"{report_path}\"", capture_output=True, shell=True)
        
        if os.path.exists(report_path):
            with open(report_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                match = re.search(r"<CycleCount>(\d+)</CycleCount>", content)
                if match:
                    return int(match.group(1))
    except Exception:
        pass
    
    return "Not exposed by BIOS/Manufacturer"

def show_popup():
    root = tk.Tk()
    root.withdraw()
    
    cycles = get_battery_cycle_count()
    
    msg = (
        f"🔋 Laptop Battery Health\n\n"
        f"Cycle Count: {cycles}\n\n"
        f"💡 Tip: To extend your battery's lifespan, try keeping "
        f"your charge level between 20% and 80% whenever possible."
    )
    
    messagebox.showinfo("Battery Cycle Checker", msg)

if __name__ == "__main__":
    show_popup()