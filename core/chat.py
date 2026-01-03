from groq import Groq
import os
from core.utils import safe_filename
chatstr=""
from core.memory import Memory

def chat(query,memory):
    global chatstr
    chatstr += f"Krish: {query}\nTHUNDER: "
    client = Groq()
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": chatstr}],
        temperature=1,
        max_completion_tokens=8192,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None
    )

    full_reply = ""
    for chunk in completion:
        token = chunk.choices[0].delta.content or ""
        print(token, end="")
        full_reply += token
    
    memory.add("assistant", full_reply)

    chatstr += full_reply + "\n"

    if not os.path.exists("Groqagent"):
        os.mkdir("Groqagent")

    with open(f"Groqagent/{safe_filename(query)}.txt", "w",encoding="utf-8") as f:
        f.write(chatstr)

    return chatstr


def ai(query,memory):
    text = ""  # Initialize text
    client = Groq()
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": query}],
        temperature=1,
        max_completion_tokens=8192,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None
    )
    for chunk in completion:
        token = chunk.choices[0].delta.content or ""
        print(token, end="")
        text += token
    memory.add("assistant", text)
    if not os.path.exists("Groqagent"):
        os.mkdir("Groqagent")

    filename = f"Groqagent/{safe_filename(query)}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
       
