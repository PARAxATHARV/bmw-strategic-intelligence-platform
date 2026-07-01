import sqlite3
from pathlib import Path
from datetime import datetime


DB_PATH = "database/metadata.db"


def get_connection():
    Path("database").mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        url TEXT UNIQUE,
        source TEXT,
        source_type TEXT,
        published_date TEXT,
        collected_at TEXT,
        content TEXT,
        company TEXT,
        risk_category TEXT,
        sentiment_score REAL,
        document_hash TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()


def insert_document(
    title,
    url,
    source,
    source_type,
    published_date,
    content,
    company="BMW",
    risk_category=None,
    sentiment_score=None,
    document_hash=None
):
    conn = get_connection()
    cursor = conn.cursor()

    collected_at = datetime.now().isoformat()

    try:
        cursor.execute("""
        INSERT INTO documents (
            title,
            url,
            source,
            source_type,
            published_date,
            collected_at,
            content,
            company,
            risk_category,
            sentiment_score,
            document_hash
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            title,
            url,
            source,
            source_type,
            published_date,
            collected_at,
            content,
            company,
            risk_category,
            sentiment_score,
            document_hash
        ))

        conn.commit()

    except sqlite3.IntegrityError:
        pass

    finally:
        conn.close()


def get_all_documents():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM documents")
    rows = cursor.fetchall()

    conn.close()
    return rows


def get_document_count():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM documents")
    count = cursor.fetchone()[0]

    conn.close()
    return count


def get_source_count():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT source) FROM documents")
    count = cursor.fetchone()[0]

    conn.close()
    return count


def get_latest_documents(limit=10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT title, source, published_date, url
    FROM documents
    ORDER BY collected_at DESC
    LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    create_tables()
    print("SQLite database and documents table created successfully.")