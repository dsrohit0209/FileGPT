import os
from dotenv import load_dotenv

# Load env
load_dotenv(dotenv_path="../.env")

# Configure API

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

DATA_PATH = "F:/Projects/FileGPT/FileGPT_V1/data/"
VECTOR_DB_PATH = "vectordb"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 3