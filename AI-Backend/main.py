from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/chat"

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message]

@app.post("/chat")
def chat(request: ChatRequest):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",
            "messages": [msg.dict() for msg in request.messages],
            "stream": False
        }
    )

    return response.json()