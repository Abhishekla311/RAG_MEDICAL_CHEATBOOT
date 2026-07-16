from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from app.config.config import HF_TOKEN, HUGGINGFACE_REPO_ID
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def load_llm(huggingface_repo_id: str = HUGGINGFACE_REPO_ID, hf_token: str = HF_TOKEN):
    try:
        # Fallback to make sure it doesn't use the broken model string
        if "Mistral-7B-Instruct" in huggingface_repo_id:
            logger.warning("Mistral-7B detected. Forcing switch to lightweight Qwen to avoid provider errors.")
            huggingface_repo_id = "Qwen/Qwen2.5-7B-Instruct"

        logger.info(f"Loading Serverless LLM: {huggingface_repo_id}")
        
        # FIX: Added task="conversational" to satisfy the featherless-ai restriction
        raw_endpoint = HuggingFaceEndpoint(
            repo_id=huggingface_repo_id,
            huggingfacehub_api_token=hf_token,
            task="conversational",  
            temperature=0.3,
            max_new_tokens=256,
        )
        
        # Wrap it so LangChain sends chat-structured messages
        llm = ChatHuggingFace(llm=raw_endpoint)
        
        logger.info("LLM loaded successfully!")
        return llm
        
    except Exception as e:
        error_message = CustomException("Failed to load the LLM", e)
        logger.error(str(error_message))
        raise error_message
