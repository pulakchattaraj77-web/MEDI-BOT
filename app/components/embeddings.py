from langchain_huggingface import HuggingFaceEmbeddings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def get_embedding_model():
    try:
        embedding_model=HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")
        logger.info("Embedding model loaded successfully.")
        return embedding_model
    except Exception as e:
        error_msg=CustomException("Failed to load embedding model",str(e))
        logger.error(error_msg)