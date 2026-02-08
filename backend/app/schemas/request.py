"""Request schemas."""
from pydantic import BaseModel

class ChatRequest(BaseModel):
    """Chat message request schema."""
    message: str
