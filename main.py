from fastapi import FastAPI
from collections import defaultdict
from models import ChatRequest, ChatResponse
from agents import detect_intent
from tools import TOOL_MAP, fallback_tool

app = FastAPI(title="AI Customer Support Assistant")



@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        intent = detect_intent(req.message)
        tool_fn = TOOL_MAP.get(intent, fallback_tool)
        result = tool_fn()

        return ChatResponse(
            intent=intent,
            tool_called=result["tool_called"],
            message=result["message"],
            data=result["data"],
        )

    except Exception as e:
        return ChatResponse(
            intent="unknown"
        )



