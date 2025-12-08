# Simple Search Engine (FastAPI)

## API
We use the below endpoint:
- GET /messages

Data is fetched once and cached in memory for ultra-fast search.

## Features
- FastAPI backend
- In-memory caching
- Sub-100ms search
- Pagination
- Public deployment on Render

## Approach
### Option 1 (Chosen): In-memory cache + substring match
- Fastest implementation
- No DB required
- Response times ~10-20ms

### Option 2: SQLite FTS5
- Full-text search indexing
- Better for larger datasets

### Option 3: ElasticSearch / OpenSearch
- Best for massive data
- Overkill for this task

## How to Reduce Latency to 30ms (Bonus)
- Preload cache on startup
- Use async FastAPI & async httpx
- Switch to SQLite FTS or Whoosh index
- Run on a stronger server
- Avoid remote calls at runtime

## Deploy
Deployed on Render.
Start command:
`uvicorn app:app --host 0.0.0.0 --port 10000`
