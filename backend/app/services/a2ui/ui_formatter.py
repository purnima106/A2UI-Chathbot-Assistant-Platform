
"""A2UI formatter

Provides a strict formatter used by the pipeline to wrap component
lists into the A2UI envelope expected by the frontend.
"""

def format_a2ui(components):
    """
    Wrap a list of components into the strict A2UI response envelope.

    components: list[dict]
    returns: dict
    """
    if not isinstance(components, list):
        raise TypeError("components must be a list")

    return {
        "version": "1.0",
        "components": components,
    }
