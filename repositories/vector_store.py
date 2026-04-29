import chromadb


class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path="./source/chroma_data")
        self.collection = self.client.get_or_create_collection("pokedex")

    def add_collection(self, docs, ids):
        self.collection.add(documents=docs, ids=ids)

    def query(self, query_texts, n_result=5):
        return self.collection.query(query_texts=[query_texts], n_results=n_result)
