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

## HTTP Request

```bash
curl "http://127.0.0.1/request?host=https://example.com"
```

Response:

```json
{"url":"https://example.com/","status_code":200,"body":"..."}
```

TLS certificate verification is disabled for outbound requests from this endpoint.

## Test

```bash
python -m pytest
```
