from groq import Groq
from config import GROQ_API_KEY

groq_client = Groq(api_key=GROQ_API_KEY)

models = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]

def get_response_with_fallback(prompt, models=models):
    for model in models:
        try:
            print(f"Answer from {model}")
            response = groq_client.chat.completions.create(
                model=model,
                messages=[{'role': 'user', 'content': prompt}]
            ).choices[0].message.content
            return response
        except Exception as e:
            print(f"{model} failed: {e}")
    return "Sorry, all models are currently unavailable."