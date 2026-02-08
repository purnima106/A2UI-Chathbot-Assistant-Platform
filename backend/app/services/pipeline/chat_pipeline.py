"""Simple pipeline for Phase 3 demo.

This pipeline does NOT call an LLM. Instead it detects intent from the
user message and returns trusted backend data (mock data) wrapped in a
strict A2UI envelope. Validation is performed and any failure falls
back to a safe text-only response.
"""
import uuid
from app.data.mock_calendar import get_calendar_events
from app.data.mock_tasks import get_tasks
from app.data.mock_summary import get_summary
from app.services.a2ui.ui_formatter import format_a2ui
from app.services.a2ui.ui_validator import validate_a2ui


def _make_id(prefix: str):
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def run_chat_pipeline(user_message: str):
    """Decide UI components from intent, fetch backend data, format & validate.

    Returns a strict A2UI dict.
    """
    user_message_lower = (user_message or "").lower()
    components = []

    if "summary" in user_message_lower:
        components.append({
            "id": _make_id("summary"),
            "type": "summary",
            "title": "Your Summary",
            "content": get_summary(),
        })

    if "calendar" in user_message_lower:
        components.append({
            "id": _make_id("calendar"),
            "type": "calendar",
            "title": "Upcoming Events",
            "items": get_calendar_events(),
        })

    if "task" in user_message_lower or "todo" in user_message_lower or "tasks" in user_message_lower:
        components.append({
            "id": _make_id("tasks"),
            "type": "task_list",
            "title": "Your Tasks",
            "items": get_tasks(),
        })

    if not components:
        components.append({
            "id": _make_id("text"),
            "type": "text",
            "content": "I can show summaries, calendars, or tasks. Try asking for one.",
        })

    a2ui_response = format_a2ui(components)

    try:
        validate_a2ui(a2ui_response)
    except Exception:
        # Fallback safe response
        safe = format_a2ui([
            {
                "id": _make_id("text"),
                "type": "text",
                "content": "Sorry, I couldn't prepare the requested UI. Please try a different request.",
            }
        ])
        return safe

    return a2ui_response
