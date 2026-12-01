import os
import subprocess
import webbrowser

PROJECTS = {
    "airbnb": {
        "path": "D:/python/projects/airbnb_clone",
        "url": "http://localhost:3000"
    },
    "gctu": {
        "path": "D:/python/projects/gctu_project",
        "url": "http://localhost:5000"
    },
    "library": {
        "path": "D:/python/projects/library_seat",
        "url": "http://localhost:8000"
    }
}

def launch_project():
    print("=== Project Launcher ===")
    print("Configured Projects:")
    for k in PROJECTS.keys():
        print(f" - {k}")
        
    proj = input("\nEnter project name to launch: ").strip().lower()
    
    if proj not in PROJECTS:
        print("Project not found.")
        return
        
    config = PROJECTS[proj]
    path = config.get("path")
    
    if not os.path.exists(path):
        print(f"Project path does not exist: {path}")
        return
        
    print(f"\nOpening {proj} in VS Code...")
    subprocess.Popen(f"code \"{path}\"", shell=True)
    
    url = config.get("url")
    if url:
        print(f"Opening {url} in browser...")
        webbrowser.open(url)
        
    print("Project launched successfully.")

if __name__ == "__main__":
    launch_project()
