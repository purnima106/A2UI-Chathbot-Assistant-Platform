"""LLM client service.

Uses OpenAI if `OPENAI_API_KEY` is present in the environment; otherwise
returns a deterministic mock response useful for offline demos and tests.
"""
import os
import json
import re
from typing import Optional

OPENAI_AVAILABLE = False
try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False


class LLMClient:
    def __init__(self, model: str = "gpt-4o-mini"):
        self.model = model

    async def generate(self, prompt: str) -> str:
        """Generate text from the LLM. Returns string output (expected JSON or plain text).

        If OpenAI isn't configured, return a mock JSON string that represents
        an A2UI `summary` component.
        """
        api_key = os.getenv("OPENAI_API_KEY")
        if OPENAI_AVAILABLE and api_key:
            openai.api_key = api_key
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=600,
            )
            # extract text
            text = response.choices[0].message.content
            return text

        # Mock heuristics: return a calendar event for meeting/date prompts,
        # otherwise return a summary component.
        lower = prompt.lower()
        date_re = re.compile(r"\b\d{1,2}\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b", re.I)
        if "meeting" in lower or date_re.search(prompt):
            mock_cal = {
                "component_type": "calendar",
                "data": {
                    "title": "Calendar",
                    "events": [
                        {
                            "title": "Team meeting",
                            "date": "(from user input)",
                            "details": "Generated event from user: " + (prompt[:200] + "...")
                        }
                    ]
                }
            }
            return json.dumps(mock_cal)

        # Default summary mock
        mock = {
            "component_type": "summary",
            "data": {
                "title": "Summary",
                "items": [
                    {"label": "Summary", "value": "This is a mock summary generated for: " + (prompt[:80] + "...")}
                ]
            }
        }
        return json.dumps(mock)
