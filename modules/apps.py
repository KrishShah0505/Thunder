
import subprocess

from core.speech import say
apps={
    "word":r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Word.lnk",
    "excel": r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Excel.lnk",
    "powerpoint": r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\PowerPoint.lnk",
    "notepad": r"C:\Windows\System32\notepad.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    

}





def open_app(query: str):
    lowered = query.lower()
    for app_name, app_path in apps.items():
        if app_name in lowered:
            subprocess.Popen(app_path, shell=True)
            say(f"Opening {app_name} for you.")
        return True
    return False