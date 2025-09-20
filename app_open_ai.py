import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# Create LLM object
llm = ChatOpenAI(api_key=api_key, model="gpt-3.5-turbo", temperature=0)

response = llm.predict("What is the capital of India?")

print(response)
