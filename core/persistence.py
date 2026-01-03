# core/persistence.py
import json
import os
from typing import Dict, List, Any

class JSONMemoryStore:
    def __init__(self, filepath: str = "data/memory.json"):
        self.filepath = filepath
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump({}, f)

    def _load(self) -> Dict[str, List[Dict[str, Any]]]:
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data: Dict[str, List[Dict[str, Any]]]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    # ---- Public API ----
    def save_session(self, session_id: str, messages: List[Dict[str, Any]]) -> None:
        data = self._load()
        data[session_id] = messages
        self._save(data)

    def load_session(self, session_id: str) -> List[Dict[str, Any]]:
        data = self._load()
        return data.get(session_id, [])

    def latest_session_id(self) -> str | None:
        data = self._load()
        return max(data.keys(), default=None)

    def list_sessions(self) -> List[str]:
        data = self._load()
        return sorted(data.keys())

    def load_all_sessions(self) -> Dict[str, List[Dict[str, Any]]]:
        return self._load()
