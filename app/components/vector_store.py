from langchain_community.vectorstores import FAISS
import os
import sys

# Move path appending to the very top to allow running this file directly safely
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.components.embeddings import get_embedding_model
from app.common.logger import get_logger
from app.common.custom_exception import CustomException
from app.config.config import DB_FAISS_PATH

logger = get_logger(__name__)

def load_vector_store():
    try:
        embedding_model = get_embedding_model()
        if os.path.exists(DB_FAISS_PATH):
            logger.info("Loading existing vectorstore...")
            return FAISS.load_local(
                DB_FAISS_PATH, 
                embedding_model, 
                allow_dangerous_deserialization=True
            )
        else:
            logger.warning(f"No vector store found at path: {DB_FAISS_PATH}")
            return None
    except Exception as e:
        error_message = CustomException("Failed to load vectorstore", e)
        logger.error(str(error_message))
        raise error_message

def save_vector_store(text_chunks):
    try:
        if not text_chunks:
            raise CustomException("No chunks were found..")
            
        logger.info("Generating your new vectorstore")
        embedding_model = get_embedding_model()
        db = FAISS.from_documents(text_chunks, embedding_model)
        
        logger.info("Saving vectorstore")
        db.save_local(DB_FAISS_PATH)
        logger.info("Vectorstore saved successfully...")
        return db
    except Exception as e:
        error_message = CustomException("Failed to create new vectorstore ", e)
        logger.error(str(error_message))
        raise error_message

# 💡 FIX: Moved to its own line so Python actually executes it
if __name__ == "__main__":
    from langchain_core.documents import Document
    
    print("Initializing a local database index directly...")
    try:
        sample_chunks = [
            Document(page_content="Paracetamol treats fever and mild to moderate pain."),
            Document(page_content="Amoxicillin is an antibiotic used to treat bacterial infections.")
        ]
        save_vector_store(sample_chunks)
        print(f"🎉 Success! Vector database generated at: {DB_FAISS_PATH}")
    except Exception as err:
        print(f"❌ Failed to initialize database: {err}")
