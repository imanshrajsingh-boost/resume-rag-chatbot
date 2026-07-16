import fastapi

from graph import app
from fastapi import FastAPI
from pydantic import BaseModel
from guardrails import classify_query
from cache import check_cache
from embeddings import get_embedding
from groq import Groq

class QueryRequest(BaseModel):
  query : str

fastapi_app = FastAPI()

guardrail_cache = {}
unrelevant_cache = {}
answer_cache = {}



def answer_query(query , cache):
  try:
    cache_answer = check_cache(query , cache)
    if cache_answer is not None:
      return cache_answer
    elif cache_answer is None:
      new_ques = app.invoke({'query' : query})
      cache[query] = {"embedding": get_embedding(query), "answer": new_ques['answer']}
      return  new_ques['answer']
      
  except Exception as e:
    raise Exception(f"something went wrong in answer_query function : {e}")



def get_safe_answer(query):
  try:
    block_check = check_cache(query , guardrail_cache)
    if block_check is not None:
      return "Sorry! I cann't answer this question as it is harmful"
    guardrail_check = classify_query(query)

    if guardrail_check == 'HARMFUL':
      guardrail_cache[query] = {"embedding" : get_embedding(query) , "answer" : 'Sorry I cannot help you with that'}
      return "Sorry! I cann't answer this question as it is harmful"

    elif guardrail_check == 'UNRELATED':
      unrelevant_check = check_cache(query , unrelevant_cache)

      if unrelevant_check is not None:
        return unrelevant_check
      elif unrelevant_check is None:
        unrelevant_cache[query] = {"embedding" : get_embedding(query) , "answer" : 'Ask ! question relevent to candidate resume'}
        return unrelevant_cache[query]['answer']

    elif guardrail_check == 'SAFE':
      return answer_query(query , answer_cache)

  except Exception as e:
    print(f"Error occured " , e)
    return "Sorry! something went wrong , Please try again"
  

@fastapi_app.post("/ask")
def ask_question(request : QueryRequest):
  answer = get_safe_answer(request.query)
  return {"answer":answer}

if __name__ == "__main__":
  print("runnig")
    #print(get_safe_answer("Which tech stack is this candidate familiar with?"))