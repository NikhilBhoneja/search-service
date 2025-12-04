from fastapi import FastAPI, Query
import httpx
from typing import List
from functools import lru_cache

app = FastAPI(title="Simple Search Engine")

# CORRECT BASE API (not swagger docs)
BASE_URL = "http://november7-730026606190.europe-west1.run.app/messages/"


# ---------- FETCH & CACHE DATA ----------
@lru_cache(maxsize=1)
def load_messages():
    """
    Fetch messages and cache once.
    Follow redirects (307 bug fix)
    """
    response = httpx.get(BASE_URL, follow_redirects=True, timeout=10.0)
    response.raise_for_status()
    print("raw response:", response)
    data = response.json()

    # If nested under "items", extract items
    if isinstance(data, dict) and "items" in data:
        return data["items"]

    return data


# ---------- SEARCH FUNCTION ----------
def search_messages(query: str):
    data = load_messages()
    query = query.lower()

    results = [
        msg for msg in data
        if query in msg.get("message", "").lower()
        or query in str(msg.get("id", "")).lower()
        or query in msg.get("user_name", "").lower()
    ]

    return results


# ---------- PAGINATION ----------
def paginate(items: List[dict], page: int, page_size: int):
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


# ---------- SEARCH ENDPOINT ----------
@app.get("/search")
def search(
    q: str = Query(..., description="Search query"),
    page: int = 1,
    page_size: int = 10
):
    results = search_messages(q)
    paginated = paginate(results, page, page_size)

    return {
        "query": q,
        "total_matches": len(results),
        "page": page,
        "page_size": page_size,
        "results": paginated
    }


@app.get("/")
def root():
    return {"status": "running", "message": "Search API is live!"}
