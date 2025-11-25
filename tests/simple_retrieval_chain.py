#########################################
# Simple Retrieval Chain using Langchain
# FAISS (local vector store) 
# and HuggingFace embeddings
# 25-Nov-2025. - Debugged, works
#########################################

from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document
from dotenv import load_dotenv
import os

load_dotenv()

# Step 1: Define some example documents
docs = [
    Document(page_content="Langchain is a framework for building LLM applications."),
    Document(page_content="LlamaIndex supports data indexing and retrieval."),
    Document(page_content="Vector databases liek FAISS, Pinecone and Weaviate support semantic search." )
]

# Step 2: Build embeddings and create a vector store
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(docs, embeddings)

# Step 3: Turn the vectore store into a retriever
retriever = vectorstore.as_retriever()

# Step 4: Initialize an LLM
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))

# Step 5: Create a RetrievalQA chain
qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)

# Step 6: Ask a question
query = "What is LlamaIndex used for?"
response = qa_chain.run(query)

print("Question: ", query)
print("Answer: ", response)

