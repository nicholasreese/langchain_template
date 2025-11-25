import sys
import os

# Add the project root to sys.path to allow imports from src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from fastapi import FastAPI
from src.retrieval.retrieval import VectorRetriever
from src.orchestration.orchestration import RAGPipeline

app = FastAPI()

# Initialize components
# In a real app, you might use dependency injection or a startup event
try:
    retriever = VectorRetriever()
    retriever.build_index(["Langchain is a framework for building LLM applications.", \
        "LlamaIndex supports data indexing and retrieval."])
    
    # Mock OpenAI key for testing if not present, or handle gracefully
    if not os.getenv("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = "sk-test-key"
        
    pipeline = RAGPipeline(retriever)
except Exception as e:
    print(f"Warning: Failed to initialize pipeline: {e}")
    pipeline = None

@app.get("/ask")
def ask(query: str):
    return {"answer":pipeline.generate_answer(query)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

