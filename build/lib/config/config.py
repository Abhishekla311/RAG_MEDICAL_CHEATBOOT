fimport os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GOOGLE_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"