from fastapi import FastAPI
from pydantic import BaseModel
from app.agents.support_agent import SupportAgent

app = FastAPI(title="AI Customer Support API")

agent = SupportAgent()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    result = await agent.handle(req.message)
    return ChatResponse(response=result)