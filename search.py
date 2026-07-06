from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex, SimpleField, SearchFieldDataType, SearchableField
from dotenv import load_dotenv
import os
import time

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
credential = DefaultAzureCredential()

index_client = SearchIndexClient(endpoint=endpoint, credential=credential)

index_name = "documents-index"

fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="title", type=SearchFieldDataType.String),
    SearchableField(name="content", type=SearchFieldDataType.String),
]

index = SearchIndex(name=index_name, fields=fields)

try:
    index_client.create_index(index)
    print(f"Index '{index_name}' created")
except Exception:
    print(f"Index '{index_name}' already exists, skipping creation")

sample_docs = [
    {"id": "1", "title": "Azure Blob Storage", "content": "Azure Blob Storage is used to store unstructured data like documents and images in the cloud."},
    {"id": "2", "title": "Azure AI Search", "content": "Azure AI Search provides full text search and vector search capabilities for building RAG pipelines."},
    {"id": "3", "title": "Azure OpenAI", "content": "Azure OpenAI provides access to GPT models for building intelligent AI applications on Azure."},
]

search_client = SearchClient(endpoint=endpoint, index_name=index_name, credential=credential)

search_client.upload_documents(documents=sample_docs)
print(f"Uploaded {len(sample_docs)} documents to index")
time.sleep(3)

print("\nSearch results for 'RAG pipeline':\n")
results = search_client.search(search_text="RAG pipeline")
for result in results:
    print(f"Title: {result['title']}")
    print(f"Content: {result['content']}")
    print()