"""A2UI response schemas."""
from pydantic import BaseModel

class A2UIResponse(BaseModel):
    """A2UI component response schema."""
    component_type: str
    data: dict
