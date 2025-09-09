import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", 5434)
DB_NAME = os.getenv("POSTGRES_DB", "scripts_db")
DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")

def save_embeddings(embedded_documents):
    # Connect to Postgres
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cur = conn.cursor()
    
    # Create table if not exists
    cur.execute("""
    CREATE TABLE IF NOT EXISTS script_embeddings (
        id SERIAL PRIMARY KEY,
        content TEXT,
        embedding vector(1536) -- Azure text-embedding-3-small produces 1536-dim vectors
    );
    """)
    conn.commit()
    
    # Assume embedded_documents is available
    for doc in embedded_documents:
        cur.execute(
            "INSERT INTO script_embeddings (content, embedding) VALUES (%s, %s)",
            (doc["content"], doc["embedding"])
        )
    print("All embeddings saved to Postgres!")

    conn.commit()
    cur.close()
    conn.close()

