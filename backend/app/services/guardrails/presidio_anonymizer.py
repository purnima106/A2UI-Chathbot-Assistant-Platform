"""Simple anonymizer that replaces detected PII with placeholders."""
from typing import List
from .placeholder_store import PlaceholderStore


class PresidioAnonymizer:
    """Replace detected spans with placeholders and restore later."""

    def __init__(self, store: PlaceholderStore = None):
        self.store = store or PlaceholderStore()

    def anonymize(self, text: str, entities: List[dict]) -> str:
        # Sort entities by start descending so replacements don't shift indices
        for ent in sorted(entities, key=lambda e: e["start"], reverse=True):
            original = text[ent["start"]: ent["end"]]
            placeholder = self.store.create_placeholder(original)
            text = text[: ent["start"]] + placeholder + text[ent["end"] :]
        return text

    def restore(self, obj):
        return self.store.restore_in_object(obj)
