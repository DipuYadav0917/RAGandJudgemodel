from fastapi import FastAPI
import chromadb
from sentence_transformers import SentenceTransformer
import ollama

app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection("resume")


@app.get("/")
def home():
    return {"message": "RAG Application Running"}


@app.get("/ask")
def ask(question: str):

    embedding = model.encode(question).tolist()

    result = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    context = "\n\n".join(result["documents"][0])

    prompt = f"""
Answer only from the given context.

Context:

{context}

Question:

{question}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "question": question,
        "answer": response["message"]["content"],
        "sources": result["documents"][0]
    }