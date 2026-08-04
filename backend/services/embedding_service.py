from openai import OpenAI
import os
from dotenv import load_dotenv
from services.vector_store import load_embeddings
from services.search_service import find_best_chunks

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_embedding(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def search_pdf(question, chat_id, top_k=3):

    embedding_data = load_embeddings(chat_id)

    question_embedding = create_embedding(question)

    best_chunks = find_best_chunks(
        question_embedding,
        embedding_data,
        chat_id,
        top_k
    )

    context = "\n\n".join(
        chunk["text"] for chunk in best_chunks
    )

    return context