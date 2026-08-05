import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Read API Key
api_key = os.getenv("GOOGLE_API_KEY")

# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
    temperature=0
)

response = llm.invoke("Who are you? Answer in 3 lines.")

# print(response.content)
print(response.content[0]["text"])