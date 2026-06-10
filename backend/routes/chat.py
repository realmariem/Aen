from fastapi import APIRouter
from pydantic import BaseModel
from backend.agents.companion import chat

router = APIRouter()

class Message(BaseModel):
    message: str
    history: list[dict] = []

@router.post("/chat")
async def chat_endpoint(body: Message):
    response = chat(body.message, body.history)
    return {"response": response}