from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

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
    response = LLM(...)
    return {
        "reply": response
    }