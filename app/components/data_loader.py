from app.components.pdf_loader import load_pdfFiles,split_documents
from app.components.vector_store import save_vector_store
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def process_store_pdfs():
    try:
        documents=load_pdfFiles()
        split_docs=split_documents(documents)
        save_vector_store(split_docs)
        logger.info("Vector store created successfully.")
    except Exception as e:
        error_msg=CustomException(f"Failed to create vector store: {str(e)}")
        logger.error(error_msg)

if __name__=="__main__":
    process_store_pdfs()       
    