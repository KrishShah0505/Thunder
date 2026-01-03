import os
import sys
import webbrowser
import subprocess
from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext, messagebox, Listbox, Scrollbar
from dotenv import load_dotenv
from modules.news import News
# ---- Import modules ----
from modules.finance import Finance, ticker_map, currency_map, crypto_map
from core.memory import Memory
from core.persistence import JSONMemoryStore
from core.utils import safe_filename
from core.speech import say
from core.intents import get_intent
from modules.system_control import system_control
from core.chat import chat, ai

# ---- Load environment ----
load_dotenv()

# ---- Persistent Memory ----
if not os.path.exists("data"):
    os.makedirs("data")

store = JSONMemoryStore("data/memory.json")
current_session_id = store.latest_session_id() or f"session-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
memory = Memory(store=store, session_id=current_session_id, max_size=20)
finance = Finance()

# ---- Tkinter UI Setup ----
root = tk.Tk()
root.title("⚡ Thunder AI Assistant ⚡")
root.geometry("900x600")
root.config(bg="#1e1e2e")

# ---- Colors ----
BG_COLOR = "#1e1e2e"
FG_COLOR = "#cdd6f4"
ENTRY_BG = "#313244"
BTN_COLOR = "#89b4fa"
HIGHLIGHT = "#585b70"

# ---- Left Frame: Session Management ----
frame_left = tk.Frame(root, bg=BG_COLOR, width=250)
frame_left.pack(side="left", fill="y")

tk.Label(frame_left, text="Previous Sessions", font=("Segoe UI", 12, "bold"), bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)

sessions_listbox = Listbox(frame_left, bg=ENTRY_BG, fg=FG_COLOR, font=("Segoe UI", 10), height=30, selectbackground=HIGHLIGHT)
sessions_listbox.pack(fill="both", padx=10, pady=10, expand=True)

scrollbar = Scrollbar(frame_left, command=sessions_listbox.yview)
scrollbar.pack(side="right", fill="y")
sessions_listbox.config(yscrollcommand=scrollbar.set)

def load_sessions():
    sessions_listbox.delete(0, tk.END)
    all_sessions = store.load_all_sessions()
    for session_id in all_sessions.keys():
        sessions_listbox.insert(tk.END, session_id[:12])

def on_session_select(event):
    global current_session_id, memory
    try:
        selection = sessions_listbox.get(sessions_listbox.curselection())
        for session_id in store.load_all_sessions().keys():
            if session_id.startswith(selection):
                current_session_id = session_id
                memory = Memory(store, current_session_id, max_size=20)
                display_chat_history()
                say("Session loaded.")
                break
    except:
        messagebox.showerror("Error", "Failed to load session.")

sessions_listbox.bind("<<ListboxSelect>>", on_session_select)

# ---- Right Frame: Chat ----
frame_right = tk.Frame(root, bg=BG_COLOR)
frame_right.pack(side="right", fill="both", expand=True)

chat_area = scrolledtext.ScrolledText(frame_right, wrap=tk.WORD, width=80, height=25, bg=ENTRY_BG, fg=FG_COLOR, font=("Segoe UI", 10))
chat_area.pack(padx=10, pady=10, fill="both", expand=True)
chat_area.config(state=tk.DISABLED)

user_input = tk.Entry(frame_right, width=80, bg=ENTRY_BG, fg=FG_COLOR, font=("Segoe UI", 12))
user_input.pack(padx=10, pady=10, fill="x")

# ---- Helper Functions ----
def append_to_chat(sender, message):
    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, f"{sender}: {message}\n")
    chat_area.see(tk.END)
    chat_area.config(state=tk.DISABLED)

def display_chat_history():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0", tk.END)
    for msg in memory.get_full_context():
        role = msg["role"].capitalize()
        chat_area.insert(tk.END, f"{role}: {msg['content']}\n")
    chat_area.see(tk.END)
    chat_area.config(state=tk.DISABLED)

def process_query():
    query = user_input.get().strip()
    if not query:
        return

    append_to_chat("You", query)
    user_input.delete(0, tk.END)
    memory.add("user", query)

    intent = get_intent(query)
    response = ""

    try:
        # ----- Continue or Explain -----
        if intent == "continue_search":
            last_query = memory.get_last_user_message()
            if last_query:
                query = last_query
            else:
                response = "I don't remember the last search."
                append_to_chat("Thunder", response)
                say(response)
                return

        elif intent == "explain_last":
            last_ai = memory.get_last_ai_message()
            if last_ai:
                query = f"Explain in detail: {last_ai}"
            else:
                response = "I don't have anything to explain."
                append_to_chat("Thunder", response)
                say(response)
                return

        # ----- Open Websites -----
        sites = [
            ["youtube", "https://www.youtube.com/"],
            ["wikipedia", "https://www.wikipedia.org/"],
            ["google", "https://www.google.com/"],
            ["github", "https://www.github.com/"],
            ["stackoverflow", "https://www.stackoverflow.com/"],
            ["reddit", "https://www.reddit.com/"],
            ["twitter", "https://www.twitter.com/"],
            ["facebook", "https://www.facebook.com/"],
            ["instagram", "https://www.instagram.com/"],
            ["linkedin", "https://www.linkedin.com/"],
            ["openai", "https://www.openai.com/"],
            ["bing", "https://www.bing.com/"],
            ["amazon", "https://www.amazon.com/"],
            ["netflix", "https://www.netflix.com/"],
            ["spotify", "https://www.spotify.com/"],
            ["discord", "https://www.discord.com/"],
            ["twitch", "https://www.twitch.tv/"]
        ]
        for site in sites:
            if f"open {site[0]}" in query.lower():
                webbrowser.open(site[1])
                response = f"Opening {site[0]} for you."
                append_to_chat("Thunder", response)
                say(response)
                return

        # ----- System Commands -----
        if intent == "system":
            from modules.system_control import system_map
            matched = False
            for phrase, action in system_map.items():
                if phrase in query.lower():
                    system_control(action)
                    response = f"Executing {phrase}"
                    matched = True
                    break
            if not matched:
                response = "Unknown system command."
            append_to_chat("Thunder", response)
            say(response)

        # ----- Music -----
        elif intent == "music":
            music_path = r"C:\Users\Krish Shah\Downloads\flute-traditional-v1-251387.mp3"
            os.startfile(music_path)
            response = "Playing music..."
            append_to_chat("Thunder", response)

        # ----- Time & Date -----
        elif intent == "time":
            response = f"The time is {datetime.now().strftime('%H:%M:%S')}"
            append_to_chat("Thunder", response)
            say(response)

        elif intent == "date":
            response = f"The date is {datetime.now().strftime('%d/%m/%Y')}"
            append_to_chat("Thunder", response)
            say(response)

        # ----- AI / Chat -----
        elif intent == "using artificial intelligence":
            response = ai(query, memory)
            append_to_chat("Thunder", response)

        elif intent == "exit":
            say("Goodbye! Have a great day!")
            root.quit()

        # ----- Finance -----
        elif intent == "finance_stock":
            symbol = None
            for name, ticker in ticker_map.items():
                if name in query.lower():
                    symbol = ticker
                    break
            if not symbol:
                symbol = query.split()[-1].upper()
            response = finance.get_stock_price(symbol)
            append_to_chat("Thunder", response)
            say(response)

        elif intent == "finance_crypto":
            coin = next((crypto_map[word] for word in query.lower().split() if word in crypto_map), "bitcoin")
            response = finance.get_crypto_price(coin)
            append_to_chat("Thunder", response)
            say(response)

        elif intent == "finance_forex":
            parts = query.lower().split()
            base = next((currency_map[word] for word in parts if word in currency_map), "USD")
            target = next((currency_map[word] for word in parts if word in currency_map and currency_map[word] != base), "INR")
            response = finance.get_forex(base, target)
            append_to_chat("Thunder", response)
            say(response)

        elif intent == "finance_news":
            response = finance.get_finance_news()
            append_to_chat("Thunder", response)
            say(response)
        elif intent == "news_tech":
            news=News()
            response = news.get_news(category="technology")
            print(response)
            say(response)

        elif intent == "news_sports":
            news=News()
            response = news.get_news(category="sports")
            append_to_chat("Thunder",response)
            say(response)
        elif intent == "news_world":
            news=News()
            response = news.get_news(category="general", country="in")
            print(response)
            say(response)
        elif intent == "news_entertainment":
            news=News()
            response = news.get_news(category="entertainment")
            print(response)
            #say(response)
        # ----- Default to Chat -----
        else:
            response = chat(query, memory)
            append_to_chat("Thunder", response)
            say(response)

        memory.add("assistant", response)
        store.save_session(current_session_id, memory.get_full_context())

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")
        append_to_chat("Thunder", "⚠️ An error occurred. Check logs.")

# ---- Bind Enter Key ----
root.bind('<Return>', lambda event=None: process_query())

# ---- Load sessions and greet ----
load_sessions()
say("Hello, I am THUNDER with a brand-new interface!")
append_to_chat("Thunder", "Hello! How can I help you today?")
root.mainloop()
