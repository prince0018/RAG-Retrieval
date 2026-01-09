from fastapi import APIRouter, Query, HTTPException
from typing import List

from src.embeddings_utils import get_ada002_embedding
from src.es_client import get_es_client

router = APIRouter(
    prefix="/api/search",
    tags=["Semantic Search"]
)

@router.get("/semantic")
def semantic_search(
    index_name: str = Query(..., description="Elasticsearch index name"),
    query: str = Query(..., description="Search query text"),
    top_k: int = Query(5, ge=1, le=50)
):
    """
    Perform semantic (vector) search on a given Elasticsearch index.
    """
    es = get_es_client()

    try:
        query_embedding = get_ada002_embedding(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Embedding failed: {e}")

    es_query = {
        "size": top_k,
        "_source": ["content", "meta"],
        "query": {
            "script_score": {
                "query": {"match_all": {}},
                "script": {
                    "source": "cosineSimilarity(params.query_vector, 'embedding') + 1.0",
                    "params": {
                        "query_vector": query_embedding
                    }
                }
            }
        }
    }

    try:
        response = es.search(index=index_name, body=es_query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Elasticsearch search failed: {e}")

    hits = response.get("hits", {}).get("hits", [])

    results = []
    for hit in hits:
        results.append({
            "score": hit["_score"],
            "content": hit["_source"]["content"],
            "meta": hit["_source"].get("meta", {})
        })

    return {
        "index": index_name,
        "query": query,
        "top_k": top_k,
        "results": results
    }