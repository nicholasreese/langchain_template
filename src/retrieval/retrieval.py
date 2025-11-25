import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class Document:
    def __init__(self, page_content, metadata=None):
        self.page_content = page_content
        self.metadata = metadata or {}

class VectorRetriever:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None 
        self.documents = []

    def build_index(self, documents):
        # Ensure documents are wrapped in Document objects if they are strings
        self.documents = []
        doc_texts = []
        for doc in documents:
            if isinstance(doc, str):
                self.documents.append(Document(page_content=doc))
                doc_texts.append(doc)
            elif hasattr(doc, 'text'): # LlamaIndex Document
                self.documents.append(Document(page_content=doc.text, metadata=doc.metadata))
                doc_texts.append(doc.text)
            elif hasattr(doc, 'page_content'): # LangChain Document
                self.documents.append(doc)
                doc_texts.append(doc.page_content)
            else:
                # Fallback
                self.documents.append(Document(page_content=str(doc)))
                doc_texts.append(str(doc))

        embeddings = self.model.encode(doc_texts)
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))

    def search(self, query, top_k=3):
        if not self.index:
            return []
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding), top_k)
        results = [self.documents[i] for i in indices[0] if i < len(self.documents)]
        return results

        
        