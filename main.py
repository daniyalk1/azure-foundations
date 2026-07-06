from dotenv import load_dotenv
import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.resource.resources import ResourceManagementClient

load_dotenv()

subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID")
resource_group = os.getenv("AZURE_RESOURCE_GROUP")

credential = DefaultAzureCredential()
client = ResourceManagementClient(credential, subscription_id)

print("Listing all resource groups:\n")
for rg in client.resource_groups.list():
    print(f"Name: {rg.name} | Location: {rg.location} | State: {rg.properties.provisioning_state}")