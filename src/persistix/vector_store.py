import faiss
import numpy as np


class VectorStore:
    def __init__(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension)
        self.memory_ids = []

    def add(self, memory_id: str, vector):
        vector = np.array([vector], dtype="float32")

        self.index.add(vector)
        self.memory_ids.append(memory_id)

    def search(self, vector, top_k: int = 5):
        vector = np.array([vector], dtype="float32")

        distances, indices = self.index.search(vector, top_k)

        results = []

        for distance, index in zip(distances[0], indices[0]):
            if index == -1:
                continue

            results.append(
                {
                    "memory_id": self.memory_ids[index],
                    "distance": float(distance),
                }
            )

        return results

    def save(self, index_path: str, ids_path: str):
        faiss.write_index(self.index, index_path)

        np.save(ids_path, np.array(self.memory_ids))

    def load(self, index_path: str, ids_path: str):
        self.index = faiss.read_index(index_path)

        self.memory_ids = np.load(
            ids_path,
            allow_pickle=True
        ).tolist()