from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from datetime import datetime
import os

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vector_db = None

def init_faiss():
    global vector_db
    if os.path.exists("./faiss_index"):
        vector_db = FAISS.load_local("./faiss_index", embeddings, allow_dangerous_deserialization=True)
    else:
        vector_db = FAISS.from_texts(["Initial farm data"], embeddings)

def store_farm_data(field_id: str, report: str):
    global vector_db
    if vector_db is None:
        init_faiss()
    vector_db.add_texts([report], metadatas=[{"field": field_id, "date": str(datetime.now())}])
    vector_db.save_local("./faiss_index")
    print("💾 Farm data stored in FAISS")

def retrieve_farm_history(field_id: str):
    global vector_db
    if vector_db is None:
        init_faiss()
    try:
        docs = vector_db.similarity_search(field_id, k=3)
        return "\n\n".join([doc.page_content for doc in docs])
    except:
        return ""