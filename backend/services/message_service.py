import json
import os

MESSAGE_DIR = os.path.join("storage", "messages")
os.makedirs(MESSAGE_DIR, exist_ok=True)


def _message_file(chat_id: str):
    return os.path.join(MESSAGE_DIR, f"{chat_id}.json")


def load_messages(chat_id: str):
    filepath = _message_file(chat_id)

    if not os.path.exists(filepath):
        return []

    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def save_messages(chat_id: str, messages):
    filepath = _message_file(chat_id)

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4)


def append_message(chat_id: str, role: str, content: str):
    messages = load_messages(chat_id)

    messages.append(
        {
            "role": role,
            "content": content,
        }
    )

    save_messages(chat_id, messages)


def clear_messages(chat_id: str):
    filepath = _message_file(chat_id)

    if os.path.exists(filepath):
        os.remove(filepath)
