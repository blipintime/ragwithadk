from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

client = QdrantClient(url="http://localhost:6333")
COLLECTION = "company_documents"

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def generate_embedding(text: str):
    return embedding_model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

def split_into_chunks(text, chunk_size=500, overlap=75):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks

from pathlib import Path
import uuid

def ingest_document(
    filename,
    text,
    tenant_id
):
    chunks = split_into_chunks(text)

    points = []

    for index, chunk in enumerate(chunks):

        vector = generate_embedding(chunk)

        point_id = str(
            uuid.uuid5(
                uuid.NAMESPACE_URL,
                f"{tenant_id}:{filename}:{index}"
            )
        )

        points.append(
            models.PointStruct(
                id=point_id,
                vector=vector,
                payload={
                    "filename": filename,
                    "chunk_index": index,
                    "tenant_id": tenant_id,
                    "text": chunk
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION,
        points=points
    )

    return len(points)

if __name__ == "__main__":
    doc_path = Path(__file__).resolve().parent / "warehouse-api.txt"
    with doc_path.open() as f:
        document = f.read()

    count = ingest_document(
        filename="warehouse-api.txt",
        text=document,
        tenant_id="company-123"
    )

    print(f"Stored {count} chunks")
