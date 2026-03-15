from fastapi import FastAPI
from pydantic import BaseModel
from app.bot.support_bot import SupportBot

app = FastAPI(title="AI Support Bot API")

bot = SupportBot()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    answer = await bot.respond(request.message)
    return ChatResponse(response=answer)