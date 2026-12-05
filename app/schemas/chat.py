from pydantic import BaseModel


class ChatRequest(BaseModel):
    query: str


class ChatResponse(BaseModel):
    query: str
    complexity: str
    confidence: float
    selected_tier: str
    selected_model: str
    answer: str