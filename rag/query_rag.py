
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

VECTOR_DIR = BASE_DIR / "vector_db"

# =====================================
# 2. LOAD EMBEDDING MODEL
# =====================================

print("Loading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# =====================================
# 3. CONNECT VECTOR DATABASE
# =====================================

client = chromadb.PersistentClient(
    path=str(VECTOR_DIR)
)

collection = client.get_collection(
    name="company_policies"
)

# =====================================
# 4. SEMANTIC SEARCH FUNCTION
# =====================================

def retrieve_documents(question, top_k=3):

    query_embedding = model.encode(
        [question]
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for i, document in enumerate(
        results["documents"][0]
    ):

        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        retrieved.append({
            "text": document,
            "source": metadata["source"],
            "chunk": metadata["chunk"],
            "distance": distance
        })

    return retrieved


# =====================================
# 5. GENERATE CONTEXT-AWARE ANSWER
# =====================================

def generate_answer(question):

    results = retrieve_documents(question)

    if not results:
        return (
            "I could not find supporting information "
            "in the company documents."
        )

    # Conservative similarity threshold.
    # This is a configurable retrieval filter,
    # not a guaranteed relevance score.

    relevant = [
        item for item in results
        if item["distance"] <= 0.65
    ]

    if not relevant:

        return (
            "Insufficient supporting information "
            "was found in the company documents. "
            "Please contact company support."
        )

    print("\n========== RETRIEVED CONTEXT ==========")

    for item in relevant:

        print("\nSource:", item["source"])
        print("Chunk:", item["chunk"])
        print("Text:", item["text"])

    # Extractive answer:
    # Show the relevant policy passages instead
    # of inventing unsupported policy details.

    print("\n========== ANSWER ==========")

    print(
        "Based on the company documents, "
        "the relevant information is:"
    )

    for item in relevant:

        print("\n", item["text"])

    print("\n========== SOURCES ==========")

    sources = sorted({
        item["source"] for item in relevant
    })

    for source in sources:
        print("-", source)

    return None


# =====================================
# 6. INTERACTIVE CHATBOT
# =====================================

print("\n================================")
print(" AI RETAIL KNOWLEDGE ASSISTANT")
print("================================")

print("Ask questions about company policies.")
print("Type exit to close the chatbot.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() in ["exit", "quit"]:

        print("Chatbot closed.")
        break

    if not question:
        print("Please enter a question.")
        continue

    generate_answer(question)
