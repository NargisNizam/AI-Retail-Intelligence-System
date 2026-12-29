
from pathlib import Path
from sentence_transformers import SentenceTransformer
import chromadb

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = BASE_DIR / "vector_db"

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(
    path=str(VECTOR_DIR)
)

collection = client.get_collection(
    name="company_policies"
)


def search_knowledge(question, top_k=3):

    query_embedding = model.encode(
        [question]
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    answer = "KNOWLEDGE BASE RESULTS\n"
    answer += "-" * 40 + "\n"

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    found = False

    for document, metadata, distance in zip(
        documents, metadatas, distances
    ):

        if distance <= 0.65:
            found = True

            answer += f"\nSource: {metadata['source']}\n"
            answer += f"Relevance distance: {distance:.3f}\n"
            answer += f"Information: {document}\n"

    if not found:
        return (
            "Insufficient information: "
            "Company documents mein relevant information nahi mili."
        )

    return answer


if __name__ == "__main__":

    print("KNOWLEDGE AGENT")
    print("-" * 40)

    question = input("Ask a company policy question: ")

    print(search_knowledge(question))
