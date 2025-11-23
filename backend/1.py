import os
from openai import OpenAI

# Set your API key in environment variable or .env file
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"
client = OpenAI()

resp = client.embeddings.create(
    model="text-embedding-3-small",
    input="Hello world"
)
print(resp)
