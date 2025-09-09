import os
import openai
import psycopg2
from dotenv import load_dotenv
import json  # To serialize the embedding list as string

load_dotenv()

# Azure OpenAI configuration
openai.api_type = "azure"
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2024-12-01-preview"
openai.api_key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = "text-embedding-3-small"

# Database configuration
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", 5434)
DB_NAME = os.getenv("POSTGRES_DB", "scripts_db")
DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")

# Connect to Postgres
conn = psycopg2.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD
)
cur = conn.cursor()

def query_script(query_text, top_k=5):
    # Step 1: Get embedding for the query
    response = openai.embeddings.create(
        input=query_text,
        model=deployment
    )
    # Access properly using the object’s attributes
    query_embedding = response.data[0].embedding

    # Serialize to string literal for Postgres
    query_embedding_str = '[' + ','.join(map(str, query_embedding)) + ']'

    # Step 2: Query Postgres for top-k similar vectors
    cur.execute("""
        SELECT content, embedding <-> %s::vector AS distance
        FROM script_embeddings
        ORDER BY distance
        LIMIT %s;
    """, (query_embedding_str, top_k))

    results = cur.fetchall()
    return results

# Example query
query = "Author of the movie"
results = query_script(query)

for i, (content, distance) in enumerate(results):
    print(f"--- Result {i+1} ---")
    print(f"Distance: {distance}")
    print(f"Content snippet: {content[:]}...\n")

cur.close()
conn.close()
