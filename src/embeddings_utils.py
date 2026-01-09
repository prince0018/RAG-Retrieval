from openai import OpenAI
import os
from dotenv import load_dotenv
from functools import lru_cache

load_dotenv()  # load .env if present

@lru_cache()
def _get_client():
    api_key = os.getenv("OPENAI_EMBEDDINGS")
    if not api_key:
        raise RuntimeError(
            "OpenAI API key not found. Set OPENAI_API_KEY or OPENAI_EMBEDDINGS in the environment or .env"
        )
    # ensure standard env var is set for the library to pick up
    os.environ["OPENAI_API_KEY"] = api_key
    # construct client without passing api_key to avoid httpx/proxies incompat issues
    return OpenAI()

def get_ada002_embedding(text: str) -> list[float]:
    client = _get_client()
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input=text
    )
    return response.data[0].embedding