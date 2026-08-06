import json
import os

EMBEDDING_DIR = os.path.join("storage", "embeddings")

os.makedirs(EMBEDDING_DIR, exist_ok=True)


def get_file_path(chat_id):
    return os.path.join(
        EMBEDDING_DIR,
        f"{chat_id}.json"
    )


def load_embeddings(chat_id):
    file_path = get_file_path(chat_id)

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_embeddings(chat_id, new_data):
    existing_data = load_embeddings(chat_id)

    existing_data.extend(new_data)

    with open(get_file_path(chat_id), "w", encoding="utf-8") as file:
        json.dump(existing_data, file, indent=4)


def delete_embeddings(chat_id):
    file_path = get_file_path(chat_id)

    if os.path.exists(file_path):
        os.remove(file_path)