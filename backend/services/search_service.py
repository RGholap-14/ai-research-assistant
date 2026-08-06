import math


def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))

    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)


def find_best_chunks(
    question_embedding,
    embedding_data,
    top_k=3
):
    scored_chunks = []

    for item in embedding_data:

        if "embedding" not in item:
            continue

        score = cosine_similarity(
            question_embedding,
            item["embedding"]
        )

        scored_chunks.append(
            {
                **item,
                "score": score
            }
        )

    scored_chunks.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_chunks[:top_k]