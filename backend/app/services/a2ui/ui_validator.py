"""A2UI validator

Provides strict validation for A2UI responses returned by the backend
pipeline. On validation failure the validator raises an Exception so the
pipeline can fallback to a safe text-only response.
"""

ALLOWED_TYPES = {"summary", "calendar", "task_list", "text"}

REQUIRED_FIELDS = {
    "summary": ["content"],
    "calendar": ["items"],
    "task_list": ["items"],
    "text": ["content"],
}


def validate_a2ui(a2ui_response: dict) -> bool:
    """Validate the A2UI envelope and component shapes.

    Raises ValueError on invalid responses.
    Returns True on success.
    """
    if not isinstance(a2ui_response, dict):
        raise ValueError("A2UI response must be a dict")

    if a2ui_response.get("version") != "1.0":
        raise ValueError("Invalid or missing version")

    components = a2ui_response.get("components")
    if not isinstance(components, list):
        raise ValueError("components must be a list")

    for idx, comp in enumerate(components):
        if not isinstance(comp, dict):
            raise ValueError(f"component[{idx}] must be an object")
        ctype = comp.get("type")
        if ctype not in ALLOWED_TYPES:
            raise ValueError(f"component[{idx}] has disallowed type: {ctype}")
        # required fields per type
        required = REQUIRED_FIELDS.get(ctype, [])
        for field in required:
            if field not in comp:
                raise ValueError(f"component[{idx}] type={ctype} missing required field: {field}")
        # simple shape checks
        if ctype in {"calendar", "task_list"}:
            items = comp.get("items")
            if not isinstance(items, list):
                raise ValueError(f"component[{idx}] items must be a list")
    return True
