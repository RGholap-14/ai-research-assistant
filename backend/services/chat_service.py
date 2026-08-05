import json
import os
from datetime import datetime

CHAT_FILE = "storage/chats.json"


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

    chats.append({
        "chat_id": chat_id,
        "title": "New Chat",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    save_chats(chats)

def get_all_chats():
    return load_chats()

def delete_chat(chat_id):
        # Delete embedding file
        embedding_file = f"storage/{chat_id}.json"
        if os.path.exists(embedding_file):
            os.remove(embedding_file)

        # Delete messages file
        message_file = f"storage/{chat_id}_messages.json"
        if os.path.exists(message_file):
            os.remove(message_file)

        # Delete FAISS index file
        embedding_index = f"storage/{chat_id}.index"
        if os.path.exists(embedding_index):
            os.remove(embedding_index)

        # Remove from chats.json
        chats = load_chats()

        chats = [
            chat
            for chat in chats
            if chat["chat_id"] != chat_id
        ]

        save_chats(chats)