from qdrant_client import QdrantClient, models

client = QdrantClient(
    url="http://localhost:6333"
)

COLLECTION = "company_documents"

if not client.collection_exists(COLLECTION):
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )
