import faiss
import numpy as np

def build_index(embedding_data):

    vectors = np.array(
        [item["embedding"] for item in embedding_data],
        dtype="float32"
    )

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index

def save_index(index, chat_id):
    faiss.write_index(index, f"storage/{chat_id}.index")

def load_index(chat_id):
    return faiss.read_index(f"storage/{chat_id}.index")

def search_index(index, question_embedding, top_k=3):

    query = np.array(
        [question_embedding],
        dtype="float32"
    )

    distances, indices = index.search(query, top_k)

    return indices[0]

