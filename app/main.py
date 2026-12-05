
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.graph.workflow import router_graph
from app.schemas.chat import ChatRequest, ChatResponse

app = FastAPI(title="Dynamic LLM Router")
UI_FILE = Path(__file__).parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(UI_FILE)


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    initial_state = {
        "query": request.query,
        "complexity": None,
        "confidence": 0.0,
        "reason": "",
        "selected_model": "",
        "selected_tier": "",
        "answer": "",
        "escalation_count": 0
    }

    result = router_graph.invoke(initial_state)

    return {
        "query": result["query"],
        "complexity": result["complexity"],
        "confidence": result["confidence"],
        "selected_tier": result["selected_tier"],
        "selected_model": result["selected_model"],
        "answer": result["answer"]
    }
