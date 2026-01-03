from rapidfuzz import fuzz,process
commands={
    
    "music": ["play music", "open music", "start music", "launch music"],
    "time": ["what is the time", "tell me the time", "current time", "show me the time"],
    "date": ["what is the date", "tell me the date", "current date"],
    "exit": ["thunder exit", "quit", "shutdown"],
    "continue_search": ["continue that search", "continue previous search", "repeat last search"],
    "explain_last": ["explain the last point", "elaborate on the last answer", "detail the last response"],
    "using artificial intelligence": ["using artificial intelligence", "ai powered", "with ai assistance"],
    "open_app": ["open word", "launch excel", "start chrome", "open notepad"],
    "system": ["shutdown computer", "restart pc", "lock screen", "volume up", "mute", "unmute"],
    "finance_stock": ["stock price", "share price", "tell me about", "market update"],
    "finance_crypto": ["crypto price", "bitcoin price", "ethereum price"],
    "finance_forex": ["forex rate", "currency conversion", "exchange rate"],
    "finance_news": ["finance news", "business news", "market headlines"],
    "tech_news": ["tech news", "technology news", "latest in tech"],
    "world_news": ["world news", "global news", "international news"],
    "sports_news": ["sports news", "latest sports", "sports headlines"],
    "entertainment_news": ["entertainment news", "celebrity news"],

}


def get_intent(user_input,threshold=65):
    all_phrases=[(intent,phrase) for intent,phrases in commands.items() for phrase in phrases]
    best_intent,best_score=None,0
    for intent,phrase in all_phrases:
       score = fuzz.partial_ratio(user_input.lower(), phrase.lower())
       if score>best_score:
           best_intent=intent
           best_score=score
    if best_score>=threshold:
        return best_intent
    return None
