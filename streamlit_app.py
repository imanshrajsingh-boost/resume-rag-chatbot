import streamlit as st
from main import get_safe_answer

st.set_page_config(page_title="Resume RAG Chatbot", page_icon="🤖")

st.title("🤖 Resume RAG Chatbot")
st.write("Ask anything about the candidate's resume!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_query = st.chat_input("Type your question here...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.write(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = get_safe_answer(user_query)   # direct call, no API needed
            st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})