from langchain_groq import ChatGroq
from app.config.config import GROQ_API_KEY
from app.common.custom_exception import CustomException
from app.common.logger import get_logger

logger = get_logger(__name__)

def load_llm(model_name:str="llama-3.1-8b-instant",qroq_api_key:str=GROQ_API_KEY):
    try:
        llm = ChatGroq(api_key=qroq_api_key,
                       model=model_name,temperature=0.3,max_tokens=256)
        logger.info("LLM loaded successfully.")
        return llm
    except Exception as e:
        error_msg= CustomException(f"Error loading LLM: {e}")
        logger.error(error_msg)
        return None
    