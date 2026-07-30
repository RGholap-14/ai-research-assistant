import json
import os

FILE_PATH = "data/embeddings.json"

def load_embeddings():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_embeddings(new_data):
    existing_data = load_embeddings()

    existing_data.extend(new_data)

    with open(FILE_PATH, "w") as file:
        json.dump(existing_data, file, indent=4)