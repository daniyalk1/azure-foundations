from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

search_endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
openai_api_key = os.getenv("OPENAI_API_KEY")

credential = DefaultAzureCredential()
search_client = SearchClient(
    endpoint=search_endpoint,
    index_name="documents-index",
    credential=credential
)

openai_client = OpenAI(api_key=openai_api_key)

def search_documents(query):
    results = search_client.search(search_text=query, top=3)
    docs = []
    for result in results:
        docs.append(f"Title: {result['title']}\nContent: {result['content']}")
    return docs

def ask(question):
    print(f"\nQuestion: {question}")
    
    retrieved_docs = search_documents(question)
    
    if not retrieved_docs:
        print("No relevant documents found in the index.")
        return
    
    context = "\n\n".join(retrieved_docs)
    
    prompt = f"""You are a helpful assistant. Answer the question based only on the context provided below.
If the answer is not in the context, say "I don't have enough information to answer that."

Context:
{context}

Question: {question}
"""
    
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions based on provided context."},
            {"role": "user", "content": prompt}
        ]
    )
    
    print(f"\nAnswer: {response.choices[0].message.content}")
    print(f"\nSources used:")
    for doc in retrieved_docs:
        title = doc.split("\n")[0].replace("Title: ", "")
        print(f"  - {title}")

ask("What is Azure AI Search used for?")
ask("How does blob storage work?")
ask("What is the capital of France?")