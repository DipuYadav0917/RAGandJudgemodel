from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
import os

# ----------------------------
# Paths
# ----------------------------
PDF_PATH = "data/sample.pdf"
DB_PATH = "chroma_db"

# ----------------------------
# Load PDF
# ----------------------------
loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print(f"Loaded {len(documents)} pages.")

# ----------------------------
# Split into chunks
# ----------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

# ----------------------------
# Load embedding model
# ----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------
# Create ChromaDB
# ----------------------------
client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_or_create_collection(
    name="resume"
)

# ----------------------------
# Store embeddings
# ----------------------------
for i, chunk in enumerate(chunks):

    embedding = model.encode(chunk.page_content).tolist()

    collection.add(
        ids=[str(i)],
        documents=[chunk.page_content],
        embeddings=[embedding],
        metadatas=[{
            "page": chunk.metadata.get("page", 0)
        }]
    )

print("Finished!")
print("Embeddings stored successfully.")