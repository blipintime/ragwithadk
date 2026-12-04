from qdrant_client import models
from my_agent.ingest import COLLECTION, client, generate_embedding


def retrieve_documents(
    question,
    tenant_id,
    limit=5
):
    query_vector = generate_embedding(question)

    results = client.query_points(
        collection_name=COLLECTION,
        query=query_vector,
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="tenant_id",
                    match=models.MatchValue(
                        value=tenant_id
                    )
                )
            ]
        ),
        limit=limit,
        with_payload=True
    )

    return [
        {
            "text": point.payload["text"],
            "filename": point.payload["filename"],
            "score": point.score
        }
        for point in results.points
    ]

if __name__ == "__main__":
    documents = retrieve_documents(
        question="What information is required to create a shipment?",
        tenant_id="company-123"
    )

    for doc in documents:
        print(doc["filename"])
        print(doc["text"])
        print(doc["score"])


