import json
import os
from datetime import datetime

STORAGE_DIR = "storage"

CHAT_FILE = os.path.join(STORAGE_DIR, "chats.json")
MESSAGE_DIR = os.path.join(STORAGE_DIR, "messages")
EMBEDDING_DIR = os.path.join(STORAGE_DIR, "embeddings")
INDEX_DIR = os.path.join(STORAGE_DIR, "indexes")


# Ensure folders exist
os.makedirs(MESSAGE_DIR, exist_ok=True)
os.makedirs(EMBEDDING_DIR, exist_ok=True)
os.makedirs(INDEX_DIR, exist_ok=True)


def load_chats():
    if not os.path.exists(CHAT_FILE):
        return []

    with open(CHAT_FILE, "r") as file:
        return json.load(file)


def save_chats(chats):
    with open(CHAT_FILE, "w") as file:
        json.dump(chats, file, indent=4)


def create_chat(chat_id):
    chats = load_chats()

    chats.append(
        {
            "chat_id": chat_id,
            "title": "New Chat",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )

    save_chats(chats)


def get_all_chats():
    return load_chats()


def delete_chat(chat_id):
    embedding_file = os.path.join(
        EMBEDDING_DIR,
        f"{chat_id}.json"
    )

    if os.path.exists(embedding_file):
        os.remove(embedding_file)

    message_file = os.path.join(
        MESSAGE_DIR,
        f"{chat_id}.json"
    )

    if os.path.exists(message_file):
        os.remove(message_file)

    index_file = os.path.join(
        INDEX_DIR,
        f"{chat_id}.index"
    )

    if os.path.exists(index_file):
        os.remove(index_file)

    chats = [
        chat
        for chat in load_chats()
        if chat["chat_id"] != chat_id
    ]

    save_chats(chats)