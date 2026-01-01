import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, load_index_from_storage, Settings
from llama_index.llms.gemini import Gemini
from llama_index.embeddings.gemini import GeminiEmbedding
from app.core.config import settings # <--- IMPORT SETTINGS

# 1. Configure Global Settings for LlamaIndex
# We use settings.GOOGLE_API_KEY instead of os.getenv
Settings.llm = Gemini(model_name="models/gemini-2.5-flash", api_key=settings.GOOGLE_API_KEY)
Settings.embed_model = GeminiEmbedding(model_name="models/embedding-001", api_key=settings.GOOGLE_API_KEY)

PERSIST_DIR = "./storage"

def get_index():
    if not os.path.exists(PERSIST_DIR):
        print("Creating new index from documents...")
        documents = SimpleDirectoryReader("data/mental_health_docs").load_data()
        index = VectorStoreIndex.from_documents(documents)
        index.storage_context.persist(persist_dir=PERSIST_DIR)
        return index
    else:
        print("Loading existing index...")
        storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
        return load_index_from_storage(storage_context)

index = get_index()
query_engine = index.as_query_engine(similarity_top_k=3)