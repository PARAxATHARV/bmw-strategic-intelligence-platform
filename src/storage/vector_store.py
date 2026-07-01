from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

import chromadb
from sentence_transformers import SentenceTransformer

from src.storage.document_loader import load_documents
from src.processing.cleaner import clean_text
from src.processing.chunker import chunk_text


CHROMA_PATH = "data/chroma_db"
COLLECTION_NAME = "bmw_geopolitical_intelligence"
EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"

_embedding_model = None


def get_embedding_model():
    global _embedding_model

    if _embedding_model is None:
        _embedding_model = SentenceTransformer(
            EMBEDDING_MODEL,
            local_files_only=True
        )

    return _embedding_model


def get_chroma_collection():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    return client.get_or_create_collection(name=COLLECTION_NAME)


def build_vector_store():
    print("Loading embedding model...")
    model = get_embedding_model()

    print("Loading documents from SQLite...")
    documents = load_documents()

    print(f"Loaded {len(documents)} documents.")

    collection = get_chroma_collection()

    total_chunks = 0

    for doc in documents:
        cleaned_content = clean_text(doc["content"])

        if not cleaned_content:
            continue

        chunks = chunk_text(cleaned_content)

        for index, chunk in enumerate(chunks):
            chunk_id = f"doc_{doc['id']}_chunk_{index}"
            embedding = model.encode(chunk).tolist()

            collection.upsert(
                ids=[chunk_id],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{
                 "document_id": doc["id"],
                 "title": doc["title"],
                 "source": doc["source"],
                 "url": doc.get("url", "")
                }]
            )

            total_chunks += 1

    print("Vector store created successfully.")
    print(f"Total chunks indexed: {total_chunks}")


def semantic_search(query, top_k=5):
    model = get_embedding_model()
    collection = get_chroma_collection()

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results


if __name__ == "__main__":
    build_vector_store()

    print("\nTesting semantic search...")
    results = semantic_search(
        "What geopolitical risks does BMW face in China?",
        top_k=3
    )

    for i, doc in enumerate(results["documents"][0]):
        print(f"\nResult {i + 1}")
        print(doc[:300])