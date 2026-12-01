import os
import subprocess

def run_cmd(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return False
    print(result.stdout)
    return True

def git_auto():
    print("=== GitHub Assistant ===")
    repo_path = input("Enter path to git repository (or . for current): ").strip()
    if repo_path == "": repo_path = "."
    os.chdir(repo_path)
    
    if not os.path.exists(".git"):
        print("Not a git repository!")
        return

    print("\n--- Current Status ---")
    run_cmd(["git", "status", "-s"])
    
    action = input("\nSelect action: [1] Status [2] Commit & Push: ").strip()
    if action == '1':
        run_cmd(["git", "status"])
    elif action == '2':
        msg = input("Enter commit message: ").strip()
        if not msg:
            print("Commit message cannot be empty.")
            return
        print("\nStaging files...")
        run_cmd(["git", "add", "."])
        print("Committing...")
        run_cmd(["git", "commit", "-m", msg])
        print("Pushing...")
        run_cmd(["git", "push"])
        print("Done!")

if __name__ == "__main__":
    git_auto()
