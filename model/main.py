import os 
import uvicorn 
from fastapi import FastAPI, requests
from typing import TypedDict
from RAG_model.generation import generator
app = FastAPI()

items = []
seconds = 0
ai_response = None
port = os.getenv("PORT", 8081)

ai_response = generator()

# Response and Request classes
class ChatResponse(TypedDict): 
    prompt: str

class ChatRequest(TypedDict): 
    prompt: str 

#API Endpoints
@app.get("/")
async def root(): 
    return {"message": "Running"}


@app.post("/items")

@app.post("/chat", response_model=ChatResponse)
#Impleemnt once RAG has been made

@app.post("/chat", response_model = ChatRequest)
async def chat(request: ChatRequest): 
    response_text: str = ai_response(request.prompt)
    return ChatResponse(response_text)


