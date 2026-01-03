import os
import speech_recognition as sr
from groq import Groq
def say(text):
    import re
    print(text)
    # Escape double quotes and backslashes for PowerShell
    safe_text = re.sub(r'(["`])', r'`\1', text)
    command = (
        f'powershell -Command "Add-Type -AssemblyName System.Speech; '
        f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{safe_text}\')"'
    )
    os.system(command)

def takecommand_voice():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        try:
            print("\nRecognising")
            query=r.recognize_google(audio, language='en-us')
            print(f"User said: {query}")
            return query
        except Exception as e:
            print("\nSorry, I did not understand that.")
            return "I did not understand that."
def get_text_input():
    return input("💬 Type your command: ")