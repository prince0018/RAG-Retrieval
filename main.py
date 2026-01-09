from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.semanticSearch import router as semantic_search_router

app = FastAPI(
    title="Semantic Retrieval Service",
    description="Vector-based semantic search using Elasticsearch",
    version="1.0.0"
)

# -----------------------------
# CORS (adjust origins later)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Routers
# -----------------------------
app.include_router(semantic_search_router)

# -----------------------------
# Health check
# -----------------------------
@app.get("/health")
def health_check():
    return {"status": "ok"}