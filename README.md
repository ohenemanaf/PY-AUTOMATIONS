# Python automations

Small Python scripts that save me a few clicks every day. They have no dependencies beyond Python's standard library.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/platform-Windows-0078D4?logo=windows&logoColor=white)

## Scripts

### Battery cycle checker: [`battery_check.pyw`](battery_check.pyw)

Shows how many charge cycles a Windows laptop battery has been through, in a small pop-up window, with a tip for keeping the battery healthy.

- It asks Windows directly (WMI, through PowerShell) for the battery's cycle count.
- If that's blocked, it falls back to Windows' own battery report (`powercfg /batteryreport`).
- It's sharp on high-resolution screens.
- The `.pyw` extension means it runs without opening a console window.

```
python battery_check.pyw
```

## Run a script from a desktop shortcut

1. Right-click the desktop and choose **New → Shortcut**.
2. For the location, enter `pythonw "C:\path\to\py-automations\battery_check.pyw"`.
3. Give the shortcut a name. Double-click it whenever you want to check.
