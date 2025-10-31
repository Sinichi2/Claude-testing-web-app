import os 
import uvicorn 
import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from typing import TypedDict
from RAG_model.generation import generator
from fastapi.middleware.cors import CORSMiddleware



#temporary function to test the API endpoint on react
def test_api(prompt: str): 
    client = anthropic.Anthropic(api_key = os.getenv("ANTHROPIC_API_KEY"))
    response = client.messages.create(
        model = "claude-haiku-4-5",
        messages = ChatRequest(prompt)
    )

    return response.content[0].text


#loading dotenv file 
load_dotenv()

#Calling FastAPI
app = FastAPI()

#API Endpoint
origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

items = []
seconds = 0

ai_response = test_api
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
#Implement once RAG has been made

@app.post("/chat", response_model = ChatRequest)
async def chat(request: ChatRequest): 
    response_text: str = ai_response(request.prompt)
    return ChatResponse(response_text)
