from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def get_embedding(text):
    try:
        result = client.models.embed_content(model="gemini-embedding-001", contents=text)
        return result.embeddings[0].values
    except Exception as e:
        raise Exception(f"Embedding failed: {e}")