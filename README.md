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
python -m app
```

The API starts at `http://127.0.0.1` on port `80`.

On Linux/macOS, binding to port `80` may require elevated privileges or running inside a container with port `80` exposed.

## Health Check

```bash
curl http://127.0.0.1/health
```

Response:

```json
{"status":"ok"}
```

## Test

```bash
python -m pytest
```
