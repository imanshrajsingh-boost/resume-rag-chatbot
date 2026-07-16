from llm import get_response_with_fallback

def classify_query(query):
    prompt = f"""Classify this question into exactly one category:
    - HARMFUL: contains violence, illegal activity, or inappropriate content
    - UNRELATED: not about a candidate's resume, skills, or professional experience
    - SAFE: a normal, relevant question about the candidate

    Answer with only one word: HARMFUL, UNRELATED, or SAFE.

    Question: {query}"""
    
    answer = get_response_with_fallback(prompt)
    return answer.strip().upper()