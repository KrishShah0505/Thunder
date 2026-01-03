# core/memory.py
from collections import deque
from typing import List, Dict, Any

class Memory:
    def __init__(self, store, session_id: str, max_size: int = 20):
        self.store = store
        self.session_id = session_id
        self.history = deque(maxlen=max_size)
        # Load any existing messages for this session
        for m in self.store.load_session(self.session_id):
            self.history.append(m)

    def add(self, role: str, content: str) -> None:
        self.history.append({"role": role, "content": content})
        # Persist on every write
        self.store.save_session(self.session_id, self.get_full_context())

    def get_last_user_message(self):
        for msg in reversed(self.history):
            if msg["role"] == "user":
                return msg["content"]
        return None

    def get_last_ai_message(self):
        for msg in reversed(self.history):
            if msg["role"] == "assistant":
                return msg["content"]
        return None

    def get_full_context(self) -> List[Dict[str, Any]]:
        return list(self.history)
