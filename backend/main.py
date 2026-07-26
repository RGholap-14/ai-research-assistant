from dotenv import load_dotenv
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.llm_service import get_ai_response

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

class ChatRequest(BaseModel):
    message: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to the AI Research Assistant API!(backend is running)"}

@app.get("/hello")
def hello():
    return {
        "message": "Hello from FastAPI!"
    }   

@app.post("/chat")
def chat(request: ChatRequest):
    reply = get_ai_response(request.message)

    return {
        "reply": reply
    }