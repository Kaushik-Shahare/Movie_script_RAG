import openai
import os

# Azure OpenAI config
openai.api_type = "azure"
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2024-12-01-preview"
openai.api_key = os.getenv("AZURE_OPENAI_API_KEY")

class AzureEmbedding:
    def __init__(self, deployment):
        self.deployment = deployment

    def embed_documents(self, texts):
        """
        Generate embeddings for a list of documents (strings)
        """
        response = openai.embeddings.create(
            input=texts,
            model=self.deployment
        )
        return [item.embedding for item in response.data]

    def embed_query(self, text):
        """
        Generate embedding for a single query string
        """
        response = openai.embeddings.create(
            input=text,
            model=self.deployment
        )
        return response.data[0].embedding
