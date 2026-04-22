import os
from langchain_community.vectorstores import FAISS
from app.common.logger import get_logger
from app.config.config import FAISS_DB_PATH
from app.components.embeddings import get_embedding_model
from app.common.custom_exception import CustomException

logger=get_logger(__name__)
embedding_model=get_embedding_model()
def load_vector_store():
    try:
        if os.path.exists(FAISS_DB_PATH):
           logger.info("Loading vector store....")
           return FAISS.load_local(FAISS_DB_PATH,
                embedding_model,
                allow_dangerous_deserialization=True) 
        else:
            logger.warning("Vector store not found")
    except Exception as e:
        logger.error(f"Error loading vector store: {str(e)}")
        raise CustomException("Failed to load vector store")

def save_vector_store(chunks):
    try:
        if not chunks:
          raise CustomException("No chunks to save in vector store")
        db=FAISS.from_documents(chunks, embedding_model)
        db.save_local(FAISS_DB_PATH)
        logger.info("Vector store saved successfully.")
        return db       
    except Exception as e:
        error_msg=CustomException("Failed to create new vector store",str(e))
        logger.error(error_msg)
        
        
            
        

