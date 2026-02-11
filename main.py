"""FastAPI server for the AI Git Agent backend."""
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import AIGitAgent

# Load environment variables
load_dotenv()

app = FastAPI(title="AutoGit Backend", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key = os.getenv("GROQ_API_KEY")
agent = AIGitAgent(groq_api_key=api_key) if api_key else None


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    if not api_key or agent is None:
        raise HTTPException(status_code=500, detail="GROQ_API_KEY is not configured")

    message = request.message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="message is required")

    response_text = agent.process_message(message)
    return ChatResponse(response=response_text)
