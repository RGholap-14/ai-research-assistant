from dotenv import load_dotenv
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.llm_service import get_ai_response
from fastapi import UploadFile, File
import shutil
from services.pdf_service import extract_text
from services.chunk_service import chunk_text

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

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text= extract_text(file_path)
    chunks = chunk_text(text)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "chunks": len(chunks)
    }