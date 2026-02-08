"""Simple PII analyzer for demo purposes.

This avoids heavyweight Presidio runtime requirements but demonstrates
the same idea (detect -> anonymize -> restore).
"""
import re
from typing import List, Dict


class PresidioAnalyzer:
    """Detects simple PII spans (email, phone) in text."""

    EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
    PHONE_RE = re.compile(r"\b\+?\d[\d\-\s()]{6,}\d\b")

    def analyze(self, text: str) -> List[Dict]:
        """Return a list of entities with start/end and label."""
        entities = []
        for m in self.EMAIL_RE.finditer(text):
            entities.append({"start": m.start(), "end": m.end(), "label": "EMAIL", "text": m.group(0)})
        for m in self.PHONE_RE.finditer(text):
            entities.append({"start": m.start(), "end": m.end(), "label": "PHONE", "text": m.group(0)})
        return entities
