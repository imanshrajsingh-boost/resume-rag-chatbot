from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from embeddings import get_embedding
from vectorstore import collection
from llm import get_response_with_fallback

class RAGState(TypedDict):
    query: str
    query_embedding: list
    context: str
    answer: str

def retrival_node(state):
    try:
        query = state['query']
        query_embedding = get_embedding(query)

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=2
        )
        context = " ".join(results['documents'][0])
        state['query_embedding'] = query_embedding
        state['context'] = context
        return state
    except Exception as e:
        raise Exception(f"error occur in retrival node: {e}")

def responder_node(state):
    try:
        query = state['query']
        context = state['context']

        prompt = f""" {context}

        question = {query}

        give accurate, short and value based answer based on given context"""

        get_answer = get_response_with_fallback(prompt)
        state['answer'] = get_answer
        return state
    except Exception as e:
        raise Exception(f"error occur in responder node: {e}")

graph = StateGraph(RAGState)
graph.add_node("retrival", retrival_node)
graph.add_node("responder", responder_node)
graph.add_edge(START, "retrival")
graph.add_edge("retrival", "responder")
graph.add_edge("responder", END)

app = graph.compile()