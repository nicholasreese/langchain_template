from openai import OpenAI
import os   

class RAGPipeline:
    def __init__(self, retriever, model_name="gpt-4o-mini"):  
        self.retriever = retriever
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model_name = model_name
        
    def generate_answer(self, query):
        context_docs = self.retriever.search(query, top_k=3)
        context = "\n".join([doc.page_content for doc in context_docs])
        prompt = f"Answer the following using the provided context:\n\nContext: \
            {context}\n\nQuestion: {query}\nAnswer: "

        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
        
        
        
        