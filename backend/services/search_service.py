import math

from openai import embeddings
from services.faiss_service import load_index, search_index

'''
def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))

    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))

    return dot_product / (magnitude1 * magnitude2)
'''

def find_best_chunks(question_embedding, embedding_data,chat_id, top_k=3):

    if len(embedding_data) == 0:
        return []

    index = load_index(chat_id)

    best_indices = search_index(
        index,
        question_embedding,
        top_k
    )

    best_chunks = []

    for i in best_indices:

        if i == -1:
            continue

        best_chunks.append(embedding_data[i])

    return best_chunks