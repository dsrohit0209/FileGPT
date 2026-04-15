from loaders.document_loader import load_documents
from rag.indexer import create_index
from config import DATA_PATH

print("Loading documents...")
docs = load_documents(DATA_PATH)

print("Creating index...")
create_index(docs)

print("Done!")