import os

HF_TOKEN = os.environ.get("HF_TOKEN")

# Switch to a lightweight model natively hosted on HF's free inference tier
HUGGINGFACE_REPO_ID = "mistralai/Mistral-7B-Instruct-v0.1"

# Vector Store Config
DB_FAISS_PATH = "vectorstore/db_faiss"
DATA_PATH = "data/"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50