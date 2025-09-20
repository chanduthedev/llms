import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

google_api_key = os.getenv("GEMINI_API_KEY")


# Create LLM instance
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash", google_api_key=google_api_key, temperature=0
)

response = llm.predict("What is the capital of India?")
print(response)
