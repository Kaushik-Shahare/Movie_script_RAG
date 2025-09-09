from langchain_community.embeddings import OpenAIEmbeddings
from langchain_experimental.text_splitter import SemanticChunker
from modules.pdfparser import extract_text_from_pdf
from modules.AzureEmbedding import AzureEmbedding
from modules.script_to_scene import split_script_into_scenes
from dotenv import load_dotenv
import openai
import os

load_dotenv()

# Azure OpenAI configuration
openai.api_type = "azure"
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2024-12-01-preview"
openai.api_key = os.getenv("AZURE_OPENAI_API_KEY")

deployment = "text-embedding-3-small"  # This is your engine name

# Step 1: Extract raw text from PDF
file_path = "./scripts/avengers-endgame-script-pdf.pdf"
# file_path = "./scripts/Documentry.pdf"
text = extract_text_from_pdf(file_path)
scenes = split_script_into_scenes(text)

# Step 2: Split text into semantic chunks
embeddings = AzureEmbedding( deployment=deployment )
text_splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",
)

documents_semantic = text_splitter.create_documents(scenes)

# Step 3: Generate Azure embeddings per chunk
embedded_documents = []

for i, doc in enumerate(documents_semantic):
    response = openai.embeddings.create(
        input=doc.page_content,
        model=deployment 
    )

    # Correct access for the SDK
    embedding = response.data[0].embedding

    embedded_documents.append({
        "content": doc.page_content,
        "embedding": embedding
    })

    print(f"--- Embedded Chunk {i+1} ---")
    print(f"Content snippet: {doc.page_content[:200]}...")
    # print(f"Content snippet: {doc.page_content}...")
    print(f"Embedding length: {len(embedding)}\n")


# Step 4: Save embeddings to Postgres
from modules.database import save_embeddings

save_embeddings(embedded_documents)
