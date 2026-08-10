from persistix.embeddings import EmbeddingModel
from persistix.vector_store import VectorStore


embedding_model = EmbeddingModel()

# Create a completely new VectorStore
vector_store = VectorStore(384)

# Load the previously saved data
vector_store.load(
    "vectors.index",
    "memory_ids.npy"
)

print("Vector store loaded!")

# Create a new query
query_vector = embedding_model.embed(
    "What programming language does the user prefer?"
)

# Search the restored index
results = vector_store.search(query_vector)

print("Search results:")
print(results)