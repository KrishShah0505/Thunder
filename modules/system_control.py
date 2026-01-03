from core.speech import say
import os
import ctypes
import subprocess
NIRCMD_PATH=r"D:\python\Thunder\nircmd.exe"
system_map = {
    "shutdown computer": "shutdown",
    "restart pc": "restart",
    "lock screen": "lock",
    "sleep": "sleep",
    "mute": "mute",
    "unmute": "unmute",
    "volume up": "volume_up",
    "volume down": "volume_down"
}


def system_control(action):
    if action == "shutdown":
        say("Shutting down the system.")
        os.system("shutdown /s /t 1")
    elif action == "restart":
        say("Restarting the system.")
        os.system("shutdown /r /t 1")
    elif action == "lock":
        say("Locking the system.")
        ctypes.windll.user32.LockWorkStation()
    elif action == "sleep":
        say("Putting the system to sleep.")
        ctypes.windll.kernel32.SetSystemPowerState(0, 0)
    elif action=="mute":
        say("Muting the system.")
        subprocess.call([NIRCMD_PATH, "mutesysvolume", "1"])
    elif action=="unmute":
        say("Unmuting the system.")
        subprocess.call([NIRCMD_PATH, "mutesysvolume", "0"])
    elif action=="volume_up":
        say("Increasing the system volume.")
        subprocess.call([NIRCMD_PATH, "changesysvolume", "5000"])
    elif action=="volume_down":
        say("Decreasing the system volume.")
        subprocess.call([NIRCMD_PATH, "changesysvolume", "-5000"])
    
    else:
        say("Unknown system control command.")
