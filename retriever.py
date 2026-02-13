import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

VECTOR_DIR = "vectorstore"

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index(f"{VECTOR_DIR}/law.index")

with open(f"{VECTOR_DIR}/law_texts.txt", "r", encoding="utf-8") as f:
    law_texts = f.read().split("\n\n")

def retrieve_law(question, k=3):
    q_embedding = model.encode([question])
    distances, indices = index.search(np.array(q_embedding), k)
    return [law_texts[i] for i in indices[0]]

# print(retrieve_law("What are the penalties for breach of contract?"))