
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_DIR = BASE_DIR / "Knowledge_Base"
VECTOR_DIR = BASE_DIR / "vector_db"

VECTOR_DIR.mkdir(exist_ok=True)

# =====================================
# 2. LOAD EMBEDDING MODEL
# =====================================

print("\nLoading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Embedding model loaded!")

# =====================================
# 3. DOCUMENT CHUNKING
# =====================================

def chunk_text(text, chunk_size=700, overlap=100):

    text = " ".join(text.split())

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# =====================================
# 4. CONNECT TO VECTOR DATABASE
# =====================================

client = chromadb.PersistentClient(
    path=str(VECTOR_DIR)
)

collection = client.get_or_create_collection(
    name="company_policies",
    metadata={"hnsw:space": "cosine"}
)

# =====================================
# 5. LOAD COMPANY DOCUMENTS
# =====================================

documents = []
metadatas = []
ids = []

files = sorted(DOCUMENT_DIR.glob("*.txt"))

if not files:
    raise FileNotFoundError(
        f"No TXT documents found in {DOCUMENT_DIR}"
    )

print("\nProcessing documents...")

for file_path in files:

    text = file_path.read_text(
        encoding="utf-8"
    )

    chunks = chunk_text(text)

    print(
        f"{file_path.name}: {len(chunks)} chunks"
    )

    for index, chunk in enumerate(chunks):

        documents.append(chunk)

        metadatas.append({
            "source": file_path.name,
            "chunk": index + 1
        })

        ids.append(
            f"{file_path.stem}_{index + 1}"
        )

# =====================================
# 6. GENERATE EMBEDDINGS
# =====================================

print("\nGenerating embeddings...")

embeddings = model.encode(
    documents,
    show_progress_bar=True
).tolist()

# =====================================
# 7. STORE IN CHROMADB
# =====================================

collection.upsert(
    ids=ids,
    documents=documents,
    metadatas=metadatas,
    embeddings=embeddings
)

# =====================================
# 8. FINAL REPORT
# =====================================

print("\n========== RAG INDEX REPORT ==========")

print("Documents loaded:", len(files))
print("Total chunks:", len(documents))

print(
    "Stored vector records:",
    collection.count()
)

print("Database location:", VECTOR_DIR)

print("\nRAG DOCUMENT INDEXING COMPLETED!")
