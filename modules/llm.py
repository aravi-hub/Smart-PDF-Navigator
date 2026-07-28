from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI

load_dotenv()

def load_llm():
    return ChatOpenAI(
        model="meta-llama/llama-3.1-8b-instruct",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0.2,
    )