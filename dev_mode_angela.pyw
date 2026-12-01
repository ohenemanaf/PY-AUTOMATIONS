import subprocess

def launch_dev_mode():
    # 1. Open AI Models & specific project/chat links
    subprocess.run("start https://chatgpt.com/g/g-p-6a9daad3e58c8191bf1a47d537e8e21c/project", shell=True)
    subprocess.run("start chrome --app=https://gemini.google.com/app/215e04c249b01052", shell=True)
    subprocess.run("start https://chat.deepseek.com", shell=True)
    
    # 2. Open Learning, Video (YouTube app window), & Code Hubs
    subprocess.run("start chrome --app=https://www.youtube.com", shell=True)
    subprocess.run("start https://github.com/ohenemanaf?tab=repositories", shell=True)
    subprocess.run("start https://www.udemy.com/course/the-complete-web-development-bootcamp/learn/lecture/", shell=True)

    # 3. Open your D:\python folder directly in Visual Studio Code
    try:
        subprocess.run('code "D:\\python"', shell=True)
    except Exception:
        pass

if __name__ == "__main__":
    launch_dev_mode()