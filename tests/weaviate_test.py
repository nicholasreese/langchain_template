# Code to test Weaviate on my homelab server named docker
# import weaviate.WeaviateClient
from weaviate import connect_to_custom

def get_weaviate_client(host="docker", port=8080):
    return connect_to_custom(
        http_host=host,
        http_port=port,
        http_secure=False,
        grpc_host=host,
        grpc_port=50051, # Default GRPC port, might need adjustment
        grpc_secure=False
    )

# Check if the client is connected
def check_connection(client):
    try:
        if not client.is_connected():
             client.connect()
        
        response = client.is_ready()
        if response:
            print("Connected to Weaviate successfully!")
            return True
        else:
            print("Failed to connect to Weaviate.")
            return False
    except Exception as e:
        print(f"Error connecting to Weaviate: {e}")
        return False

def create_schema(client):
    # Create a new class
    class_obj = {
        "class": "Person",
        "properties": [
            {
                "name": "name",
                "dataType": ["string"]
            }
        ]
    }
    
    # Check if class exists first to avoid errors
    if not client.collections.exists("Person"):
        client.collections.create_from_dict(class_obj)
        print("Schema 'Person' created.")
    else:
        print("Schema 'Person' already exists.")

if __name__ == "__main__":
    client = get_weaviate_client()
    if check_connection(client):
        create_schema(client)
        client.close()