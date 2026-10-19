import os
from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel
from backend.agents.companion import chat

router = APIRouter()

PARTNER_KEYS = {k.strip() for k in os.getenv("PARTNER_API_KEYS", "").split(",") if k.strip()}

def verify_partner_key(x_api_key: str = Header(...)):
    if x_api_key not in PARTNER_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API key")

class Message(BaseModel):
    message: str
    history: list[dict] = []

@router.post("/chat", dependencies=[Depends(verify_partner_key)])
async def partner_chat(body: Message):
    response = chat(body.message, body.history)
    return {"response": response}