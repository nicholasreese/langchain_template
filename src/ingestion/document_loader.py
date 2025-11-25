from llama_index.core import SimpleDirectoryReader

def load_documents(path="data/raw"):
    reader = SimpleDirectoryReader(path)
    documents = reader.load_data()
    return documents