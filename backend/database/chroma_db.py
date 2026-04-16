import chromadb 
from chromadb.utils import embedding_functions
import uuid

# 1. Use Chroma's default built-in model (SentenceTransformers all-MiniLM-L6-v2)
# This will download a very fast, free model to your CPU the first time you run it!
local_ef = embedding_functions.DefaultEmbeddingFunction()

# 2. Initialize ChromaDB securely in our folder
client = chromadb.PersistentClient(path="../chroma_data")

def get_or_create_collection(collection_name: str):
    """
    Creates a new database table (Collection) or gets an existing one.
    """
    # Notice we pass our local embedding function here!
    collection = client.get_or_create_collection(name=collection_name, embedding_function=local_ef)
    return collection

def insert_chunks(collection_name: str, chunks: list[str], namespace: str):
    """
    Takes our list of chunks, converts them to local embeddings, and saves them.
    """
    collection = get_or_create_collection(collection_name)

    # We need to give every chunk a unique ID
    # ids = [f"chunk_{i}" for i in range(len(chunks))]
    ids = [str(uuid.uuid4()) for _ in range(len(chunks))]
    
    # Create a nametag for every single chunk
    metadatas = [{"namespace": namespace} for _ in chunks]

    # Add them to the database
    collection.add(documents=chunks, ids=ids, metadatas=metadatas)
    print(f"✅ Mapped {len(chunks)} chunks to user '{namespace}'!")

def query_db(collection_name: str, query_text: str, namespace: str, n_results: int = 2):
    """
    Takes a user question, searches the database for the most relevant text chunks, 
    and returns them.
    """
    collection = get_or_create_collection(collection_name)

    results = collection.query(query_texts=[query_text], 
        # Chroma automatically embeds the question for us!
        n_results=n_results,
        where={"namespace":namespace}
    )
    
    # Chroma returns a complex dictionary. We just want a flat list of text strings.
    return results["documents"][0]

def delete_namespace(collection_name: str, namespace: str):
    """
    Wipes all chunks belonging to a specific namespace from the database.
    """
    collection = get_or_create_collection(collection_name)

    collection.delete(where={"namespace": namespace})
    print(f"🗑️ Cleaned up all data for user '{namespace}'!")