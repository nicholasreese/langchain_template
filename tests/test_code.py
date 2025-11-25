from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os   
load_dotenv()

# Create model instance
llm = ChatOpenAI(model_name="gpt-4o-mini", openai_api_key=os.getenv("OPENAI_API_KEY"))   

response = llm.invoke("Hello, how are you?")
print(response.content) 