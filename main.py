import os
import sys
import re
import webbrowser
import subprocess
import ctypes
from datetime import datetime
from dotenv import load_dotenv
import speech_recognition as sr
from rapidfuzz import fuzz
import uuid
from core.persistence import JSONMemoryStore
from core.memory import Memory
# Import your modules
from modules.finance import Finance, ticker_map, currency_map, crypto_map
from core.memory import Memory
from core.utils import safe_filename
from core.speech import say,takecommand_voice, get_text_input
from core.intents import get_intent
from modules.system_control import system_control
from core.chat import chat, ai
from modules.news import News

load_dotenv()
store = JSONMemoryStore("data/memory.json")
session_id=f"session-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
memory = Memory(store, session_id=session_id, max_size=20)
if __name__ == "__main__":
    finance = Finance()
    memory = Memory(store=store, session_id="current", max_size=20)

    mode = input("Select mode - Voice (V) or Text (T): ").strip().lower()
    say("Hello, I am THUNDER. How can I help you today?")

    while True:
        print("\nListening...")
        query = takecommand_voice() if mode == "v" else get_text_input()
        memory.add("user", query)

        intent = get_intent(query)

        # ----- Handle memory intents -----
        if intent == "continue_search":
            last_query = memory.get_last_user_message()
            if last_query:
                query = last_query
            else:
                say("I don't remember the last search.")
                continue

        elif intent == "explain_last":
            last_ai = memory.get_last_ai_message()
            if last_ai:
                query = f"Explain in detail: {last_ai}"
            else:
                say("I don't have anything to explain.")
                continue

        # ----- Handle site opening -----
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
            ["twitch", "https://www.twitch.tv/"],
            ["github", "https://www.github.com/"]
             
        ]
        for site in sites:
            if f"open {site[0]}" in query.lower():
                webbrowser.open(site[1])
                say(f"Opening {site[0]} for you.")
                break

        # ----- Core commands -----
        if intent == "music":
            music_path = r"C:\Users\Krish Shah\Downloads\flute-traditional-v1-251387.mp3"
            os.startfile(music_path)

        elif intent == "time":
            current_time = datetime.now().strftime("%H:%M:%S")
            say(f"The time is {current_time}")
            print(f"The time is {current_time}")

        elif intent == "date":
            current_date = datetime.now().strftime("%d/%m/%Y")
            say(f"The date is {current_date}")
            print(f"The date is {current_date}")

        elif intent == "using artificial intelligence":
            ai(query)

        elif intent == "exit":
            say("Goodbye! Have a great day!")
            sys.exit(0)

        elif intent == "open_app":
            from modules.apps import apps
            for app_name, app_path in apps.items():
                if app_name in query.lower():
                    subprocess.Popen(app_path, shell=True)
                    say(f"Opening {app_name} for you.")
                    print(f"Opening {app_name} for you.")

        elif intent == "system":
            from modules.system_control import system_map
            matched = False
            for phrase, action in system_map.items():
                if phrase in query.lower():
                    system_control(action)
                    say(f"Executing {phrase}")
                    matched = True
                    break
            if not matched:
                say("Unknown system command.")

        # ----- Finance -----
        elif intent == "finance_stock":
            raw = query.lower()
            symbol = None
            for name, ticker in ticker_map.items():
                if name in raw:
                    symbol = ticker
                    break
            if not symbol:
                symbol = query.split()[-1].upper()
            say(finance.get_stock_price(symbol))

        elif intent == "finance_crypto":
            words = query.lower().split()
            coin = None
            for word in words:
                if word in crypto_map:
                    coin = crypto_map[word]
                    break
            if not coin:
                coin = "bitcoin"
            response = finance.get_crypto_price(coin)
            print(f"[DEBUG] Crypto coin={coin}")
            print(response)
            say(response)

        elif intent == "finance_forex":
            parts = query.lower().split()
            base, target = None, None
            for word in parts:
                if word in currency_map:
                    if not base:
                        base = currency_map[word]
                    else:
                        target = currency_map[word]
                        break
            if not base: base = "USD"
            if not target: target = "INR"
            print(f"[DEBUG] Forex base={base}, target={target}")
            response = finance.get_forex(base, target)
            print(f"[DEBUG] API response: {response}")
            say(response)

        elif intent == "finance_news":
            response = finance.get_finance_news()
            print(response)
            say(response)
        elif intent == "news_tech":
            response = News.get_news(category="technology")
            print(response)
            say(response)

        elif intent == "news_sports":
            response = News.get_news(category="sports")
            print(response)
            say(response)
        elif intent == "news_world":
            response = News.get_news(category="general", country="in")
            print(response)
            say(response)
        elif intent == "news_entertainment":
            response = News.get_news(category="entertainment")
            print(response)
            say(response)
        # ----- Default to LLM -----
        else:
            chat(query)
