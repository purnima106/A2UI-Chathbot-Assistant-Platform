"""Chat API endpoints."""
from fastapi import APIRouter, Depends
from ..schemas.request import ChatRequest
from ..services.pipeline.chat_pipeline import run_chat_pipeline

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/message")
async def send_message(req: ChatRequest):
    """Send a chat message and get an A2UI response."""
    # Phase 3 pipeline: intent detection + trusted backend data
    result = run_chat_pipeline(req.message)
    return result
