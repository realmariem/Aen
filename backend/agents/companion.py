from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from backend.config import settings
from backend.prompts.versions import get_prompt

def get_llm():
    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model="llama-3.3-70b-versatile",
        temperature=0.7,
    )

def chat(message: str, history: list[dict], prompt_version: str = "v2.0") -> str:
    """
    message: the user's latest message
    history: list of previous messages
    prompt_version: which prompt version to use (default: v2.0)
    """
    llm = get_llm()
    system_prompt = get_prompt(prompt_version)
    
    messages = [SystemMessage(content=system_prompt)]

    for msg in history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            messages.append(AIMessage(content=msg["content"]))

    messages.append(HumanMessage(content=message))
    response = llm.invoke(messages)
    return response.content