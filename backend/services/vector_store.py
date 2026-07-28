import json

FILE_PATH = "data/embeddings.json"

def save_embeddings(data):
    with open(FILE_PATH, "w") as file:
        json.dump(data, file)

def load_embeddings():
    with open(FILE_PATH, "r") as file:
        return json.load(file)