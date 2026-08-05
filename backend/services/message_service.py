import json
import os

STORAGE_FOLDER = "storage"


def get_message_file(chat_id):
    return os.path.join(STORAGE_FOLDER, f"{chat_id}_messages.json")


def load_messages(chat_id):
    file_path = get_message_file(chat_id)

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        return json.load(file)


def save_messages(chat_id, messages):
    file_path = get_message_file(chat_id)

    with open(file_path, "w") as file:
        json.dump(messages, file, indent=4)

def append_message(chat_id, role, content):
    messages = load_messages(chat_id)

    messages.append({
        "role": role,
        "content": content
    })

    save_messages(chat_id, messages)

def get_messages(chat_id):
    return load_messages(chat_id)