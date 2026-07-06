```markdown
# Azure Foundations

Hands-on Azure learning as part of my AI Engineer upskilling roadmap — building toward senior AI Engineer and AI Solution Architect roles.

## What this covers
- Azure CLI setup and resource group management
- Azure SDK for Python (azure-identity, azure-mgmt-resource)
- Azure Blob Storage — upload, list and download documents
- Azure AI Search — index creation, document upload and querying
- OpenAI chat completions
- End-to-end RAG pipeline — retrieval + generation

## Architecture

```
User Question → Azure AI Search (retrieval) → OpenAI GPT-4o-mini (generation) → Grounded Answer
```

## Project Structure

```
azure-foundations/
├── main.py          # List Azure resource groups using Azure SDK
├── storage.py       # Upload, list and download blobs from Azure Blob Storage
├── search.py        # Create search index, upload and query documents
├── chat.py          # OpenAI chat completion
├── rag.py           # End-to-end RAG pipeline
├── requirements.txt
├── .env.example
└── README.md
```

## Setup
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file based on `.env.example` and fill in your credentials
6. Log in to Azure CLI: `az login`

## Environment Variables
```
AZURE_SUBSCRIPTION_ID=your-subscription-id
AZURE_RESOURCE_GROUP=your-resource-group
AZURE_STORAGE_ACCOUNT=your-storage-account-name
AZURE_SEARCH_ENDPOINT=https://your-search-service.search.windows.net
OPENAI_API_KEY=your-openai-api-key
```

## Progress
- [x] Day 1 - Resource group management with Azure SDK
- [x] Day 2 - Azure Blob Storage — upload, list and download
- [x] Day 3 - Azure AI Search — index, upload and query
- [x] Day 4 - OpenAI chat completions
- [x] Day 5 - End-to-end RAG pipeline

## Key Learnings
- Azure separates management plane and data plane permissions — creating a resource and accessing its data require different RBAC roles
- DefaultAzureCredential handles local development auth via Azure CLI automatically
- Azure AI Search requires a short delay after document upload before results appear
- RAG grounding prevents hallucination — the model correctly refuses to answer questions not in the index
```