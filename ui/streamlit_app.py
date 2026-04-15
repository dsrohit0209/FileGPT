import streamlit as st
import sys, os

sys.path.append(os.getcwd())

from rag.retriever import search
from llm.openai_llm import generate_answer

st.set_page_config(page_title="Document Chatbot")

st.title("📄 Document Chatbot")

query = st.text_input("Ask something from your documents:")

if query:
    docs = search(query)

    answer = generate_answer(query, docs)

    st.write("### 🤖 Answer")
    st.write(answer)

    st.write("### 📚 Sources")
    for doc in docs:
        st.write(f"- {doc.metadata.get('source', 'Unknown')}")