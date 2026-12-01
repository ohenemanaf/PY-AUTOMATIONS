import os
import webbrowser

STUDY_PROFILES = {
    "operating systems": {
        "folder": "D:/Studies/Operating_Systems",
        "resources": [
            "https://www.youtube.com/results?search_query=operating+systems+lectures",
            "https://www.geeksforgeeks.org/operating-systems/"
        ]
    },
    "automata": {
        "folder": "D:/Studies/Automata_Theory",
        "resources": [
            "https://www.youtube.com/results?search_query=automata+theory+lectures",
            "https://www.tutorialspoint.com/automata_theory/index.htm"
        ]
    },
    "dbms": {
        "folder": "D:/Studies/DBMS",
        "resources": [
            "https://www.youtube.com/results?search_query=database+management+systems+lectures",
            "https://www.w3schools.com/sql/"
        ]
    }
}

def study():
    print("=== Study Environment Launcher ===")
    print("Available Courses:")
    for k in STUDY_PROFILES.keys():
        print(f" - {k}")
        
    course = input("\nEnter course name to launch: ").strip().lower()
    
    if course not in STUDY_PROFILES:
        print("Course not found.")
        return
        
    profile = STUDY_PROFILES[course]
    folder = profile.get("folder")
    
    print(f"\nLaunching study mode for: {course.title()}")
    if folder and os.path.exists(folder):
        print(f"Opening folder: {folder}")
        os.startfile(folder)
    else:
        print(f"Folder not found or not specified: {folder}")
        
    for url in profile.get("resources", []):
        print(f"Opening resource: {url}")
        webbrowser.open(url)
        
    print("Happy studying!")

if __name__ == "__main__":
    study()
