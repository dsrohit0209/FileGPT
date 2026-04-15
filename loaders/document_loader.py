import os
import pandas as pd
from PIL import Image
import pytesseract
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader

def load_documents(folder_path):
    documents = []

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        try:
            if file.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
                docs = loader.load()
                for d in docs:
                    d.metadata["source"] = file
                documents.extend(docs)

            elif file.endswith(".docx"):
                loader = Docx2txtLoader(file_path)
                docs = loader.load()
                for d in docs:
                    d.metadata["source"] = file
                documents.extend(docs)

            elif file.endswith(".xlsx"):
                df = pd.read_excel(file_path)
                text = df.to_string()
                documents.append({
                    "page_content": text,
                    "metadata": {"source": file}
                })

            elif file.endswith((".png", ".jpg", ".jpeg")):
                text = pytesseract.image_to_string(Image.open(file_path))
                documents.append({
                    "page_content": text,
                    "metadata": {"source": file}
                })

        except Exception as e:
            print(f"Error loading {file}: {e}")

    return documents