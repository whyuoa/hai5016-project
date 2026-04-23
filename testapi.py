import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables from .env file
load_dotenv()

# Get the parameters from environment variables
api_key = os.getenv("AZURE_FOUNDRY_API_KEY")
azure_endpoint = os.getenv("AZURE_FOUNDRY_ENDPOINT")
model = os.getenv("AZURE_FOUNDRY_MODEL")

# For Azure AI Foundry, adjust the endpoint to the base URL
if "/openai" in azure_endpoint:
    azure_endpoint = azure_endpoint.split("/openai")[0]

# Initialize the Azure OpenAI client
client = AzureOpenAI(
    api_key=api_key,
    azure_endpoint=azure_endpoint,
    api_version="2023-05-15"  # Use a supported API version
)

# Define the question
question = "How many R's are there in the word raspberry?"

# Make the API call
try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": question}
        ],
        #max_completion_tokens=100
    )
    # Print the response
    print("Question:", question)
    print("Answer:", response.choices[0].message.content.strip())
except Exception as e:
    print("Error:", str(e))