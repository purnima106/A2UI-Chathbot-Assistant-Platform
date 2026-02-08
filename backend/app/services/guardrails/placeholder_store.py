"""Placeholder storage for anonymized data."""
from typing import Dict


class PlaceholderStore:
    """Stores mappings between placeholders and original values.

    Simple in-memory store used by anonymizer/analyzer for demo purposes.
    """

    def __init__(self):
        self._store: Dict[str, str] = {}
        self._counter = 0

    def create_placeholder(self, original: str) -> str:
        self._counter += 1
        key = f"[PII_{self._counter}]"
        self._store[key] = original
        return key

    def restore(self, text: str) -> str:
        for key, val in self._store.items():
            text = text.replace(key, val)
        return text

    def restore_in_object(self, obj):
        # Recursively restore placeholders in dict/list/str
        if isinstance(obj, str):
            return self.restore(obj)
        if isinstance(obj, dict):
            return {k: self.restore_in_object(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [self.restore_in_object(v) for v in obj]
        return obj
