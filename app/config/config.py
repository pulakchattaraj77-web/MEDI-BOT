import os
from dotenv import load_dotenv

load_dotenv()  
HF_TOKEN=os.getenv("HF_TOKEN")
#HUGGINGFACEHUB_API_TOKEN=os.getenv("HUGGINGFACEHUB_API_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
HUGGINGFACE_REPO_ID="mistralai/Mistral-7B-Instruct-v0.3"
FAISS_DB_PATH="vectorstore/db_faiss"
DATA_PATH="data/"
CHUNK_SIZE=500
CHUNK_OVERLAP=50
