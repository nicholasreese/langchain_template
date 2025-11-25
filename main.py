# app_openai.py
# pip install -U langchain langchain-openai langchain-core

import os
import sys
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

# --- Configure OpenAI API ---
# Load environment variables from .env file
load_dotenv()

# Set your OpenAI API key as an environment variable: export OPENAI_API_KEY="your-api-key-here"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

print(f"OPENAI_API_KEY: {OPENAI_API_KEY}")

def create_llm_client():
    """Create OpenAI LLM client with error handling"""
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY environment variable is not set.")
        print("Please set it with: export OPENAI_API_KEY='your-api-key-here'")
        return None
        
    try:
        return ChatOpenAI(
            model=MODEL,
            api_key=OPENAI_API_KEY,
            temperature=0.2,
            timeout=120,
        )
    except Exception as e:
        print(f"Error creating LLM client: {e}")
        return None

# --- Simple chain ---
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise, helpful assistant."),
    ("human", "{question}")
])

if __name__ == "__main__":
    print(f"Connecting to OpenAI API...")
    print(f"Using model: {MODEL}")
    
    # Create LLM client
    llm = create_llm_client()
    
    if llm is None:
        print("\n--- Error ---")
        print("Failed to create LLM client. Please check:")
        print("1. Your OPENAI_API_KEY environment variable is set correctly")
        print("2. You have sufficient credits in your OpenAI account")
        print("3. The model name is valid")
        sys.exit(1)
    
    try:
        # Create and run the chain
        chain = prompt | llm | StrOutputParser()
        answer = chain.invoke({"question": "Give me a 2-sentence summary of diffusion models."})
        print("\n--- Answer ---\n", answer)
        
    except Exception as e:
        print(f"\n--- Error ---")
        print(f"Failed to get response: {e}")
        print("\nThis could be due to:")
        print("- Invalid API key")
        print("- Insufficient credits in your OpenAI account")
        print("- Rate limiting")
        print("- Invalid model name")
