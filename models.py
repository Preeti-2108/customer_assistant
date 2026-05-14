from pydantic import BaseModel
from typing import Any, Optional


class ChatRequest(BaseModel):
    message: str 


class ChatResponse(BaseModel):
    intent: str 
    tool_called: str
    message: str
    data: Optional[Any] = None
