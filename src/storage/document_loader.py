from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.storage.sqlite_store import get_connection


def load_documents():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, title, content, source
    FROM documents
    """)

    rows = cursor.fetchall()

    conn.close()

    documents = []

    for row in rows:
        documents.append({
            "id": row[0],
            "title": row[1],
            "content": row[2],
            "source": row[3]
        })

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Loaded {len(docs)} documents")

    if docs:
        print("\nFirst Document:")
        print(docs[0]["title"])