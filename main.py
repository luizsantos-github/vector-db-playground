import uuid

from repositories.vector_store import VectorStore

client = VectorStore()

with open("./source/pokemon.txt", "r", encoding="utf-8") as f:
    pokemon : list[str] = f.read().splitlines()

client.add_collection(pokemon, [str(uuid.uuid4()) for _ in pokemon])
results = client.query("small feet")

for i, query_results in enumerate(results["documents"]):
    print(f"\nQuery {i}")
    print("\n".join(query_results))