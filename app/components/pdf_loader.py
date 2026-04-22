import os
from app.config.config import DATA_PATH,CHUNK_SIZE,CHUNK_OVERLAP
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
#from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.common.custom_exception import CustomException
from app.common.logger import get_logger

logger = get_logger(__name__)

def load_pdfFiles():
    try:
        if not os.path.exists(DATA_PATH):
            raise CustomException(f"Invalid path:{DATA_PATH}")
        logger.info(f"Loading file from {DATA_PATH}")
        loader=DirectoryLoader(DATA_PATH,glob="*.pdf",loader_cls=PyPDFLoader)
        documents=loader.load()
        if not documents:
            logger.warning(f"No PDF files found in {DATA_PATH}")
        else:         
            logger.info(f"Loaded {len(documents)} documents from{DATA_PATH}")
        return documents
    except Exception as e:
        raise CustomException("Failed to load files")
        logger.error(f"Error loading files: {str(e)}")
        return []
    
def split_documents(documents):   
    try:
        if not documents:
            raise CustomException("No documents to split")
        text_splitter=RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,chunk_overlap=CHUNK_OVERLAP)
        chunks=text_splitter.split_documents(documents)
        logger.info(f"Split documents into {len(chunks)} chunks")
        return chunks
    except Exception as e:
        raise CustomException("Failed to split documents")
        logger.error(f"Error splitting documents: {str(e)}")
        return []    