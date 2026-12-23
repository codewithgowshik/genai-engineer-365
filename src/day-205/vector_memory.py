import chromadb
from sentence_transformers import SentenceTransformer
from uuid import uuid4


class VectorMemory:

    def __init__(self):
        # Load the embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        # Create persistent ChromaDB storage
        self.client = chromadb.PersistentClient(
            path="vector_memory_db"
        )

        # Create or access memory collection
        self.collection = self.client.get_or_create_collection(
            name="agent_memories",
            metadata={"hnsw:space": "cosine"}
        )

    def add_memory(self, text, role="user"):

        if not text or not text.strip():
            return False

        # Convert text into a vector
        embedding = self.model.encode(text).tolist()

        # Store memory in ChromaDB
        self.collection.add(
            ids=[str(uuid4())],
            documents=[text],
            embeddings=[embedding],
            metadatas=[{"role": role}]
        )

        print("Memory successfully stored.")
        return True

    def search_memory(self, query, limit=3):

        if not query or not query.strip():
            return []

        # Convert query into a vector
        query_embedding = self.model.encode(query).tolist()

        # Search for similar memories
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(limit, self.collection.count())
        )

        memories = []

        if results["documents"] and results["documents"][0]:

            for i, document in enumerate(results["documents"][0]):

                memories.append({
                    "text": document,
                    "role": results["metadatas"][0][i]["role"],
                    "distance": results["distances"][0][i]
                })

        return memories

    def show_all_memories(self):

        results = self.collection.get()

        for document, metadata in zip(
            results["documents"],
            results["metadatas"]
        ):
            print(f"{metadata['role']}: {document}")

    def clear_memory(self):

        self.client.delete_collection("agent_memories")

        self.collection = self.client.get_or_create_collection(
            name="agent_memories",
            metadata={"hnsw:space": "cosine"}
        )

        print("Vector memory cleared.")


if __name__ == "__main__":

    memory = VectorMemory()

    memory.add_memory(
        "I am learning Python to become a backend developer."
    )

    memory.add_memory(
        "I want to learn FastAPI and PostgreSQL.",
        role="user"
    )

    memory.add_memory(
        "Python is a programming language.",
        role="assistant"
    )

    print("\nSearching memories...\n")

    results = memory.search_memory(
        "What backend technologies am I learning?"
    )

    for result in results:
        print(result)