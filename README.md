# FastAPI Boilerplate

Minimal Python 3 FastAPI web API with a health endpoint.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Run

```bash
python -m uvicorn app.main:app --reload
```

The API starts at `http://127.0.0.1:8000`.

## Health Check

```bash
curl http://127.0.0.1:8000/health
```

Response:

```json
{"status":"ok"}
```

## Test

```bash
python -m pytest
```
