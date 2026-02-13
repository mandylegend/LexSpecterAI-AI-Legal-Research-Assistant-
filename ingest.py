import os
import faiss
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from utils.text_splitter import split_text_into_chunks

DATA_DIR = os.path.abspath("data")
VECTOR_DIR = os.path.abspath("vectorstore")


def extract_text_from_pdf(pdf_file_path):
    reader = PdfReader(pdf_file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


all_sections = []

# Process each PDF in the data directory
for file in os.listdir(DATA_DIR):
    if file.lower().endswith(".pdf"):
        print(f"Processing {file}...")
        file_path = os.path.join(DATA_DIR, file)

        raw_text = extract_text_from_pdf(file_path)
        chunks = split_text_into_chunks(raw_text)

        for chunk in chunks:
            all_sections.append(f"{file}: {chunk}")

print(f"Total sections extracted: {len(all_sections)}")

# Safety check
if len(all_sections) == 0:
    raise ValueError("❌ No text extracted from PDFs")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(
    all_sections,
    show_progress_bar=True,
    convert_to_numpy=True
).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("Total vectors in index:", index.ntotal)
print("FAISS index created successfully")

# Ensure vector directory exists
os.makedirs(VECTOR_DIR, exist_ok=True)
print(f"Vector directory '{VECTOR_DIR}' is ready")

# Save index (ALWAYS save)
faiss.write_index(index, os.path.join(VECTOR_DIR, "law.index"))
print("FAISS index saved")

# Save text sections
with open(os.path.join(VECTOR_DIR, "law_texts.txt"), "w", encoding="utf-8") as f:
    for section in all_sections:
        f.write(section + "\n\n")

print("Text sections saved")
print("Law vector database created successfully")
