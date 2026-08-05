from operator import index

from dotenv import load_dotenv
import os
from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.search_service import find_best_chunks
from services.vector_store import load_embeddings, save_embeddings,delete_embeddings
#from services.llm_service import get_ai_response
from fastapi import UploadFile, File,Form
import shutil
from services.pdf_service import extract_text
from services.chunk_service import chunk_text
from services.embedding_service import create_embedding
from services.chat_service import create_chat, get_all_chats,delete_chat
import uuid
from services.message_service import append_message,get_messages,load_messages
from services.faiss_service import build_index, save_index
from services.tavily_service import search_web
from services.llm_service import get_ai_response


# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

class ChatRequest(BaseModel):
    message: str
    chat_id: Optional[str] = None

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

    if request.chat_id:
        append_message(
            request.chat_id,
            "user",
            request.message
        )

    # # Create embedding for the user's question
    # question_embedding = create_embedding(request.message)

    # # Load stored embeddings
    # embedding_data = load_embeddings((request.chat_id))


    # print(f"Current Chat ID: {request.chat_id}")
    # # Find the most relevant chunk for the active chat only
    # best_chunks = find_best_chunks(
    #     question_embedding,
    #     embedding_data,
    #     request.chat_id
    # )


    # print("\n===== Retrieved Chunks =====")

    # for i, chunk in enumerate(best_chunks, start=1):
    #     print(f"\nChunk {i}")
    #     print(f"File: {chunk['filename']}")
    #     print(chunk["text"][:300])   # First 300 characters
    #     print("-" * 50)


    # context = "\n\n".join(
    # [chunk["text"] for chunk in best_chunks]
    # )   

    # # Get AI response using the retrieved chunk
    # conversation = load_messages(request.chat_id)
    # web_context = ""
    # reply = get_ai_response(
    #     request.message,
    #     context,
    #     web_context,
    #     conversation,
    #     request.chat_id
    # )

    reply = get_ai_response(
    request.message,
    request.chat_id
    )

    if request.chat_id:
        append_message(
            request.chat_id,
            "assistant",
            reply
        )

    return {
        "reply": reply
    }

@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...),
    chat_id: str = Form(...)
):
    print(f"Chat ID: {chat_id}")
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text= extract_text(file_path)
    chunks = chunk_text(text)

    embedding_data = []

    for chunk in chunks:
        embedding = create_embedding(chunk)

        embedding_data.append({
            "filename": file.filename,
            "text": chunk,
            "embedding": embedding
        })

    save_embeddings(chat_id,embedding_data)
    index = build_index(embedding_data)
    save_index(index, chat_id)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "chunks": len(chunks),
        "embeddings": len(embedding_data)
    }

@app.post("/new-chat")
def new_chat():

    chat_id = str(uuid.uuid4())
    create_chat(chat_id)

    return {
        "chat_id": chat_id
    }

@app.delete("/clear-chat")
def clear_chat(chat_id: str):
    
    delete_embeddings(chat_id)

    return {
        "message": "Chat cleared successfully"
    }


@app.get("/chats")
def get_chats():
    return get_all_chats()

@app.get("/messages")
def fetch_messages(chat_id: str):

    return get_messages(chat_id)

@app.delete("/delete-chat")
def remove_chat(chat_id: str):

    delete_chat(chat_id)

    return {
        "message": "Chat deleted successfully"
    }

@app.get("/web-search")
def web_search(query: str):

    return search_web(query)