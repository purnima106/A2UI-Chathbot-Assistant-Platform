
"""UI response formatter.

Simple formatter that accepts free text or JSON from the LLM and
ensures a structured A2UI dict is returned.
"""
import json
from ...schemas.a2ui_response import A2UIResponse


class UIFormatter:
    def format(self, llm_output: str) -> dict:
        """Try to parse LLM output as JSON; otherwise wrap as a summary."""
        try:
            parsed = json.loads(llm_output)
            # Basic validation/shape enforcement
            if isinstance(parsed, dict) and "component_type" in parsed and "data" in parsed:
                return parsed
        except Exception:
            pass

        # Fallback: build a simple summary component
        return {
            "component_type": "summary",
            "data": {"title": "Assistant", "text": llm_output},
        }
