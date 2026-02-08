"""Chat API endpoints."""
from fastapi import APIRouter, Depends
from ..schemas.request import ChatRequest
from ..services.pipeline.chat_pipeline import ChatPipeline

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/message")
async def send_message(req: ChatRequest):
    """Send a chat message and get an A2UI response."""
    pipeline = ChatPipeline()
    result = await pipeline.process(req.message)
    return result
