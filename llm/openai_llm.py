from langchain_openai import ChatOpenAI

def generate_answer(query, docs):
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer ONLY from the context below.

    Context:
    {context}

    Question:
    {query}
    """

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    response = llm.invoke(prompt)

    return response.content