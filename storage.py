from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import os

load_dotenv()

storage_account = os.getenv("AZURE_STORAGE_ACCOUNT")
account_url = f"https://{storage_account}.blob.core.windows.net"

credential = DefaultAzureCredential()
blob_service_client = BlobServiceClient(account_url=account_url, credential=credential)

container_name = "documents"
try:
    blob_service_client.create_container(container_name)
    print(f"Container '{container_name}' created")
except Exception:
    print(f"Container '{container_name}' already exists, skipping creation")
print(f"Container '{container_name}' created")

sample_text = "This is a test document uploaded to Azure Blob Storage."
blob_client = blob_service_client.get_blob_client(container=container_name, blob="sample.txt")
blob_client.upload_blob(sample_text, overwrite=True)
print("File uploaded: sample.txt")

container_client = blob_service_client.get_container_client(container_name)
print("\nBlobs in container:")
for blob in container_client.list_blobs():
    print(f"  - {blob.name}")

downloaded = blob_client.download_blob().readall()
print(f"\nDownloaded content: {downloaded.decode('utf-8')}")