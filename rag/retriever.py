from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from config import VECTOR_DB_PATH, TOP_K

def load_db():
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

def search(query):
    db = load_db()
    retriever = db.as_retriever(search_kwargs={"k": TOP_K})

    # ✅ NEW LANGCHAIN METHOD
    return retriever.invoke(query)