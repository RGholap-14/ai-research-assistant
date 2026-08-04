import json
import os

STORAGE_DIR = "storage"

os.makedirs(STORAGE_DIR, exist_ok=True)


def get_file_path(chat_id):
    return os.path.join(STORAGE_DIR, f"{chat_id}.json")

def     load_embeddings(chat_id):
    
    file_path = get_file_path(chat_id)
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        return json.load(file)


def save_embeddings(chat_id, new_data):
    existing_data = load_embeddings(chat_id)

    existing_data.extend(new_data)

    file_path = get_file_path(chat_id)

    with open(get_file_path(chat_id), "w") as file:
        json.dump(existing_data, file, indent=4)

def delete_embeddings(chat_id):
    file_path = get_file_path(chat_id)

    if os.path.exists(file_path):
        os.remove(file_path)