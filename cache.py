from sklearn.metrics.pairwise import cosine_similarity
from embeddings import get_embedding

def check_cache(query, cache, threshold=0.8):
    try:
        query_embedding = get_embedding(query)
    except Exception as e:
        print(f"Cache check failed: {e}")
        return None

    for cached_query, data in cache.items():
        similarity = cosine_similarity([query_embedding], [data['embedding']])[0][0]
        if similarity > threshold:
            return data['answer']
    return None