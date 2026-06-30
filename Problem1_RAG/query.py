import chromadb
from sentence_transformers import SentenceTransformer
import ollama

DB_PATH = "chroma_db"

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path=DB_PATH)
collection = client.get_collection("resume")


def ask(question):
    # Convert question into embedding
    embedding = model.encode(question).tolist()

    # Retrieve top matching chunks with distances
    result = collection.query(
        query_embeddings=[embedding],
        n_results=5,
        include=["documents", "distances"]
    )

    documents = result["documents"][0]
    distances = result["distances"][0]

    # Print retrieved chunks
    print("\n========== Retrieved Chunks ==========\n")

    for i, (doc, distance) in enumerate(zip(documents, distances), start=1):
        print(f"Chunk {i}")
        print(f"Similarity Score : {distance:.4f}")
        print(doc[:200] + "...")
        print("-" * 70)

    # Hallucination prevention
    # Smaller distance = better match
    best_distance = min(distances)

    if best_distance > 1.2:
        print("\nAnswer:\n")
        print("I could not find this information in the provided document.")
        return

    # Build context
    context = "\n\n".join(documents)

    prompt = f"""
You are an AI assistant that answers questions ONLY using the provided context.

Rules:
1. Answer only from the context.
2. Never make up information.
3. If the answer is not found, reply:
"I could not find this information in the provided document."
4. Keep the answer concise.
5. If there are multiple items, return them as bullet points.

Context:
{context}

Question:
{question}

Answer:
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

    print("\n========== Final Answer ==========\n")
    print(response["message"]["content"])


if __name__ == "__main__":

    while True:

        q = input("\nAsk Question (type 'exit' to quit): ")

        if q.lower() == "exit":
            break

        ask(q)